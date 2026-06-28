from collections import Counter, defaultdict
from datetime import UTC, datetime
from typing import Any


def overview(tasks: list[dict[str, Any]], automation_logs: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    now = datetime.now(UTC)
    completed_this_week = 0
    total_age_days = 0.0
    for task in tasks:
        created = _parse(task.get("created_at"))
        if created:
            total_age_days += max((now - created).total_seconds() / 86400, 0)
        if task.get("status") == "completed":
            completed_this_week += 1
    open_tasks = [task for task in tasks if task.get("status") != "completed"]
    overdue = [task for task in open_tasks if _parse(task.get("due_at")) and _parse(task.get("due_at")) < now]
    return {
        "open_tasks": len(open_tasks),
        "overdue_tasks": len(overdue),
        "completed_this_week": completed_this_week,
        "automation_events": len(automation_logs or []),
        "average_task_age": round(total_age_days / len(tasks), 1) if tasks else 0,
    }


def queue_performance(tasks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    queues = defaultdict(list)
    for task in tasks:
        queues[task.get("queue", "Unassigned")].append(task)
    return [
        {"queue": queue, "task_count": len(items), "completed": sum(1 for item in items if item.get("status") == "completed")}
        for queue, items in sorted(queues.items())
    ]


def status_aging(tasks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    counts = Counter(task.get("status", "unknown") for task in tasks)
    return [{"status": status, "count": count} for status, count in sorted(counts.items())]


def _parse(value: Any) -> datetime | None:
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)
    except ValueError:
        return None
