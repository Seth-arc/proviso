from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class StrictContract(BaseModel):
    model_config = ConfigDict(extra="forbid")


class ErrorDetail(StrictContract):
    code: str
    message: str


class ErrorEnvelope(StrictContract):
    schema_version: Literal["1.0"] = "1.0"
    request_id: str
    error: ErrorDetail


class LiveHealthResponse(StrictContract):
    schema_version: Literal["1.0"] = "1.0"
    service: Literal["proviso-api"] = "proviso-api"
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    status: Literal["ok"] = "ok"
    request_id: str
