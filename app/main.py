import logging
import re
from collections.abc import Awaitable, Callable
from contextvars import ContextVar
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, Response

from app import __version__
from app.config import get_runtime_settings
from app.contracts import ErrorDetail, ErrorEnvelope, LiveHealthResponse
from app.health import DependencyName, DependencyState, ReadinessResponse, create_dependency_checker
from app.logging import configure_logging

REQUEST_ID_PATTERN = re.compile(r"^[A-Za-z0-9._:-]{1,64}$")
request_id_context: ContextVar[str] = ContextVar("request_id", default="unavailable")
logger = logging.getLogger("proviso.health")

settings = get_runtime_settings()
configure_logging(settings.log_level)

app = FastAPI(
    title="Proviso API",
    version=__version__,
    description="Foundation health surface only; no trade-assessment capability is enabled.",
)
app.state.dependency_checker = create_dependency_checker()


@app.middleware("http")
async def request_id_middleware(
    request: Request,
    call_next: Callable[[Request], Awaitable[Response]],
) -> Response:
    supplied = request.headers.get("X-Request-ID", "")
    request_id = supplied if REQUEST_ID_PATTERN.fullmatch(supplied) else str(uuid4())
    request.state.request_id = request_id
    token = request_id_context.set(request_id)
    try:
        response = await call_next(request)
    finally:
        request_id_context.reset(token)
    response.headers["X-Request-ID"] = request_id
    return response


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, _: Exception) -> JSONResponse:
    request_id = getattr(request.state, "request_id", str(uuid4()))
    logger.exception("unhandled_request_failure", extra={"request_id": request_id})
    envelope = ErrorEnvelope(
        request_id=request_id,
        error=ErrorDetail(code="internal_error", message="The request could not be completed."),
    )
    return JSONResponse(status_code=500, content=envelope.model_dump())


@app.get("/health/live", response_model=LiveHealthResponse, tags=["health"])
async def live(request: Request) -> LiveHealthResponse:
    return LiveHealthResponse(version=__version__, request_id=request.state.request_id)


@app.get(
    "/health/ready",
    response_model=ReadinessResponse,
    responses={503: {"model": ReadinessResponse}},
    tags=["health"],
)
async def ready(request: Request) -> ReadinessResponse | JSONResponse:
    raw_dependencies = await app.state.dependency_checker.check()
    dependencies: dict[DependencyName, DependencyState] = {
        "database": raw_dependencies.get(
            "database", DependencyState(status="down", reason="connection_failed")
        ),
        "redis": raw_dependencies.get(
            "redis", DependencyState(status="down", reason="connection_failed")
        ),
        "object_store": raw_dependencies.get(
            "object_store", DependencyState(status="down", reason="connection_failed")
        ),
    }
    status = "ok" if all(state.status == "up" for state in dependencies.values()) else "degraded"
    response = ReadinessResponse(
        version=__version__,
        status=status,
        request_id=request.state.request_id,
        dependencies=dependencies,
    )
    if status == "degraded":
        logger.warning(
            "readiness_degraded",
            extra={"request_id": request.state.request_id, "health_status": status},
        )
        return JSONResponse(status_code=503, content=response.model_dump())
    return response
