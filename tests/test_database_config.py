from backend.config import Settings
from backend.database import MariaDB


def test_database_disabled_is_not_configured():
    settings = Settings(enable_database=False)
    assert settings.database_configured is False


def test_database_health_disabled_does_not_crash():
    database = MariaDB(Settings(enable_database=False))
    assert database.health()["status"] == "unavailable"
