from datetime import UTC, datetime, timedelta

from backend.reminder_engine import due_reminders


def test_due_reminders_excludes_future_and_sent_items():
    now = datetime(2026, 6, 28, tzinfo=UTC)
    reminders = [
        {"remind_at": (now - timedelta(minutes=1)).isoformat(), "sent": False},
        {"remind_at": (now + timedelta(minutes=1)).isoformat(), "sent": False},
        {"remind_at": (now - timedelta(minutes=1)).isoformat(), "sent": True},
    ]
    assert len(due_reminders(reminders, now)) == 1
