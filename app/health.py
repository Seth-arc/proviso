import asyncio
from collections.abc import Mapping
from typing import Literal, Protocol

import asyncpg
from minio import Minio
from pydantic import Field
from redis.asyncio import Redis

from app.config import (
    ObjectStoreSettings,
    RedisSettings,
    RuntimeDatabaseSettings,
    get_object_store_settings,
    get_redis_settings,
    get_runtime_database_settings,
)
from app.contracts import StrictContract

DependencyName = Literal["database", "redis", "object_store"]


class DependencyState(StrictContract):
    status: Literal["up", "down"]
    reason: Literal["connection_failed", "immutability_required"] | None = None


class ReadinessResponse(StrictContract):
    schema_version: Literal["1.0"] = "1.0"
    service: Literal["proviso-api"] = "proviso-api"
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    status: Literal["ok", "degraded"]
    request_id: str
    dependencies: dict[DependencyName, DependencyState]


class DependencyChecker(Protocol):
    async def check(self) -> Mapping[str, DependencyState]: ...


class ServiceDependencyChecker:
    def __init__(
        self,
        database: RuntimeDatabaseSettings,
        redis: RedisSettings,
        object_store: ObjectStoreSettings,
    ) -> None:
        self._database = database
        self._redis = redis
        self._object_store = object_store

    async def _check_database(self) -> DependencyState:
        try:
            connection = await asyncpg.connect(
                self._database.url,
                timeout=float(self._database.connect_timeout_seconds),
            )
            try:
                await connection.execute("SELECT 1")
            finally:
                await connection.close()
        except (OSError, TimeoutError, asyncpg.PostgresError):
            return DependencyState(status="down", reason="connection_failed")
        return DependencyState(status="up")

    async def _check_redis(self) -> DependencyState:
        client: Redis = Redis.from_url(
            self._redis.url,
            socket_connect_timeout=float(self._redis.connect_timeout_seconds),
            decode_responses=True,
        )
        try:
            await client.ping()
        except (OSError, TimeoutError):
            return DependencyState(status="down", reason="connection_failed")
        finally:
            await client.aclose()
        return DependencyState(status="up")

    async def _check_object_store(self) -> DependencyState:
        if not self._object_store.immutable_required:
            return DependencyState(status="down", reason="immutability_required")
        client = Minio(
            self._object_store.endpoint,
            access_key=self._object_store.access_key,
            secret_key=self._object_store.secret_key,
            secure=self._object_store.secure,
        )
        try:
            exists = await asyncio.to_thread(client.bucket_exists, self._object_store.bucket)
        except (OSError, TimeoutError):
            return DependencyState(status="down", reason="connection_failed")
        return DependencyState(status="up" if exists else "down", reason=None if exists else "connection_failed")

    async def check(self) -> Mapping[str, DependencyState]:
        database, redis, object_store = await asyncio.gather(
            self._check_database(), self._check_redis(), self._check_object_store()
        )
        return {"database": database, "redis": redis, "object_store": object_store}


def create_dependency_checker() -> DependencyChecker:
    return ServiceDependencyChecker(
        get_runtime_database_settings(), get_redis_settings(), get_object_store_settings()
    )
