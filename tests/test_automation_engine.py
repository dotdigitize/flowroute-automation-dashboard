from backend.automation_engine import process_email, process_webhook
from backend.config import Settings


def test_email_simulates_when_smtp_is_not_configured():
    result = process_email(Settings(enable_real_email=False), {"id": 7}, "ops@example.com", "Test")
    assert result["status"] == "simulated"


def test_webhook_skips_when_disabled():
    result = process_webhook(Settings(enable_real_webhooks=False), {"id": 7}, "https://example.invalid")
    assert result["status"] == "skipped"
