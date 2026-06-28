from datetime import UTC, datetime
from typing import Any


def parse_time(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def due_reminders(reminders: list[dict[str, Any]], now: datetime | None = None) -> list[dict[str, Any]]:
    current = now or datetime.now(UTC)
    due = []
    for reminder in reminders:
        if reminder.get("sent"):
            continue
        remind_at = parse_time(str(reminder["remind_at"]))
        if remind_at <= current:
            due.append(reminder)
    return due
