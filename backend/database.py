from collections.abc import Iterable
from typing import Any

import mysql.connector
from mysql.connector import Error

from backend.config import Settings, get_settings


class DatabaseUnavailable(RuntimeError):
    """Raised when a database-backed operation is requested without MariaDB."""


class MariaDB:
    def __init__(self, settings: Settings | None = None):
        self.settings = settings or get_settings()

    def connect(self):
        if not self.settings.database_configured:
            raise DatabaseUnavailable("MariaDB is not enabled or configured.")
        return mysql.connector.connect(
            host=self.settings.db_host,
            port=self.settings.db_port,
            database=self.settings.db_name,
            user=self.settings.db_user,
            password=self.settings.db_password,
        )

    def health(self) -> dict[str, str]:
        if not self.settings.enable_database:
            return {"status": "unavailable", "detail": "database disabled by ENABLE_DATABASE=false"}
        try:
            with self.connect() as connection:
                connection.ping(reconnect=False, attempts=1, delay=0)
            return {"status": "configured", "detail": "MariaDB connection succeeded"}
        except (DatabaseUnavailable, Error) as exc:
            return {"status": "unavailable", "detail": str(exc)}

    def fetch_all(self, query: str, params: Iterable[Any] = ()) -> list[dict[str, Any]]:
        with self.connect() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, tuple(params))
            rows = cursor.fetchall()
            cursor.close()
            return list(rows)

    def execute(self, query: str, params: Iterable[Any] = ()) -> int:
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, tuple(params))
            connection.commit()
            last_id = int(cursor.lastrowid or 0)
            cursor.close()
            return last_id
