from functools import lru_cache
from os import getenv

from dotenv import load_dotenv
from pydantic import BaseModel, Field


def _as_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


class Settings(BaseModel):
    app_name: str = Field(default="FlowRoute Automation Dashboard")
    db_host: str = "127.0.0.1"
    db_port: int = 3306
    db_name: str = "flowroute_demo"
    db_user: str = "flowroute_user"
    db_password: str = "change_this_password"
    enable_database: bool = False
    smtp_host: str = ""
    smtp_port: int | None = None
    smtp_username: str = ""
    smtp_password: str = ""
    smtp_from: str = ""
    enable_real_email: bool = False
    enable_real_webhooks: bool = False
    webhook_timeout_seconds: int = 10

    @property
    def database_configured(self) -> bool:
        return self.enable_database and bool(self.db_host and self.db_name and self.db_user)


@lru_cache
def get_settings() -> Settings:
    load_dotenv()
    smtp_port = getenv("SMTP_PORT", "").strip()
    return Settings(
        app_name=getenv("APP_NAME", "FlowRoute Automation Dashboard"),
        db_host=getenv("DB_HOST", "127.0.0.1"),
        db_port=int(getenv("DB_PORT", "3306")),
        db_name=getenv("DB_NAME", "flowroute_demo"),
        db_user=getenv("DB_USER", "flowroute_user"),
        db_password=getenv("DB_PASSWORD", "change_this_password"),
        enable_database=_as_bool(getenv("ENABLE_DATABASE"), False),
        smtp_host=getenv("SMTP_HOST", ""),
        smtp_port=int(smtp_port) if smtp_port else None,
        smtp_username=getenv("SMTP_USERNAME", ""),
        smtp_password=getenv("SMTP_PASSWORD", ""),
        smtp_from=getenv("SMTP_FROM", ""),
        enable_real_email=_as_bool(getenv("ENABLE_REAL_EMAIL"), False),
        enable_real_webhooks=_as_bool(getenv("ENABLE_REAL_WEBHOOKS"), False),
        webhook_timeout_seconds=int(getenv("WEBHOOK_TIMEOUT_SECONDS", "10")),
    )
