from functools import lru_cache

from pydantic import Field, PositiveFloat, PositiveInt
from pydantic_settings import BaseSettings, SettingsConfigDict


class RuntimeDatabaseSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    url: str = Field(
        default="postgresql://proviso_runtime:local-runtime@localhost:5432/proviso",
        validation_alias="DATABASE_RUNTIME_URL",
    )
    connect_timeout_seconds: PositiveFloat = Field(
        default=2.0,
        validation_alias="DATABASE_CONNECT_TIMEOUT_SECONDS",
    )


class MigrationDatabaseSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    url: str = Field(
        default="postgresql://proviso_admin:local-admin@localhost:5432/proviso",
        validation_alias="DATABASE_ADMIN_URL",
    )


class RedisSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    url: str = Field(default="redis://localhost:6379/0", validation_alias="REDIS_URL")
    connect_timeout_seconds: PositiveFloat = Field(
        default=2.0,
        validation_alias="REDIS_CONNECT_TIMEOUT_SECONDS",
    )


class ObjectStoreSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    endpoint: str = Field(default="localhost:9000", validation_alias="OBJECT_STORE_ENDPOINT")
    access_key: str = Field(default="proviso-local", validation_alias="OBJECT_STORE_ACCESS_KEY")
    secret_key: str = Field(
        default="local-object-store-only",
        validation_alias="OBJECT_STORE_SECRET_KEY",
    )
    bucket: str = Field(default="proviso-artifacts", validation_alias="OBJECT_STORE_BUCKET")
    secure: bool = Field(default=False, validation_alias="OBJECT_STORE_SECURE")
    immutable_required: bool = Field(
        default=True,
        validation_alias="OBJECT_STORE_IMMUTABLE_REQUIRED",
    )


class RuntimeSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    environment: str = Field(default="development", validation_alias="APP_ENV")
    log_level: str = Field(default="INFO", validation_alias="LOG_LEVEL")
    health_log_sample_every: PositiveInt = Field(
        default=100,
        validation_alias="HEALTH_LOG_SAMPLE_EVERY",
    )


@lru_cache
def get_runtime_settings() -> RuntimeSettings:
    return RuntimeSettings()


@lru_cache
def get_runtime_database_settings() -> RuntimeDatabaseSettings:
    return RuntimeDatabaseSettings()


@lru_cache
def get_migration_database_settings() -> MigrationDatabaseSettings:
    return MigrationDatabaseSettings()


@lru_cache
def get_redis_settings() -> RedisSettings:
    return RedisSettings()


@lru_cache
def get_object_store_settings() -> ObjectStoreSettings:
    return ObjectStoreSettings()
