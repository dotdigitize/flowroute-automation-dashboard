from typing import Any

from backend.config import Settings


def process_email(settings: Settings, task: dict[str, Any], target: str, subject: str) -> dict[str, Any]:
    if not (settings.enable_real_email and settings.smtp_host and settings.smtp_from):
        return {
            "action_type": "email",
            "status": "simulated",
            "target": target,
            "message": f"SMTP not configured; simulated email for task {task.get('id')}: {subject}",
        }
    return {
        "action_type": "email",
        "status": "queued",
        "target": target,
        "message": f"Email ready for SMTP delivery for task {task.get('id')}: {subject}",
    }


def process_webhook(settings: Settings, task: dict[str, Any], url: str) -> dict[str, Any]:
    if not settings.enable_real_webhooks:
        return {
            "action_type": "webhook",
            "status": "skipped",
            "target": url,
            "message": f"Webhook execution disabled; skipped task {task.get('id')}.",
        }
    return {
        "action_type": "webhook",
        "status": "ready",
        "target": url,
        "message": f"Webhook ready with timeout {settings.webhook_timeout_seconds}s.",
    }
