from datetime import UTC, datetime, timedelta


def sample_workflows() -> list[dict]:
    return [
        {"id": 1, "name": "IT Support Request", "description": "Technology help desk intake.", "default_queue": "IT Support", "active": True},
        {"id": 2, "name": "Marketing Campaign Request", "description": "Campaign operations intake.", "default_queue": "Marketing Operations", "active": True},
        {"id": 3, "name": "Client Onboarding", "description": "New client launch workflow.", "default_queue": "Client Success", "active": True},
        {"id": 4, "name": "Purchase Approval", "description": "Spend request review.", "default_queue": "Finance Review", "active": True},
        {"id": 5, "name": "Content Production Request", "description": "Editorial production workflow.", "default_queue": "Production Queue", "active": True},
    ]


def sample_forms() -> list[dict]:
    return [
        {"id": 1, "workflow_template_id": 1, "name": "IT Support Intake", "fields": [{"name": "issue_type", "type": "select"}, {"name": "urgency", "type": "select"}]},
        {"id": 2, "workflow_template_id": 2, "name": "Campaign Request", "fields": [{"name": "campaign_type", "type": "select"}, {"name": "launch_date", "type": "date"}]},
        {"id": 3, "workflow_template_id": 3, "name": "Client Launch Intake", "fields": [{"name": "client_name", "type": "text"}, {"name": "go_live_date", "type": "date"}]},
        {"id": 4, "workflow_template_id": 4, "name": "Purchase Request", "fields": [{"name": "amount", "type": "number"}, {"name": "vendor", "type": "text"}]},
        {"id": 5, "workflow_template_id": 5, "name": "Content Request", "fields": [{"name": "asset_type", "type": "select"}, {"name": "channel", "type": "text"}]},
    ]


def sample_routing_rules() -> list[dict]:
    return [
        {"id": 1, "name": "High priority IT issue", "workflow_name": "IT Support Request", "field_name": "priority", "operator": "equals", "value": "high", "target_queue": "IT Support", "enabled": True},
        {"id": 2, "name": "Email campaign marketing request", "workflow_name": "Marketing Campaign Request", "field_name": "campaign_type", "operator": "contains", "value": "email", "target_queue": "Marketing Operations", "enabled": True},
        {"id": 3, "name": "Client onboarding", "workflow_name": "Client Onboarding", "field_name": "workflow_name", "operator": "equals", "value": "Client Onboarding", "target_queue": "Client Success", "enabled": True},
        {"id": 4, "name": "Purchase over threshold", "workflow_name": "Purchase Approval", "field_name": "amount", "operator": "greater_than", "value": "5000", "target_queue": "Management Approval", "enabled": True},
        {"id": 5, "name": "Content production", "workflow_name": "Content Production Request", "field_name": "workflow_name", "operator": "equals", "value": "Content Production Request", "target_queue": "Production Queue", "enabled": True},
    ]


def sample_tasks() -> list[dict]:
    now = datetime.now(UTC)
    return [
        _task(101, 1, "VPN outage for sales team", "Ari Morgan", "high", "in_progress", "IT Support", now - timedelta(days=2), {"issue_type": "network", "urgency": "high"}),
        _task(102, 2, "Q3 renewal email campaign", "Mina Patel", "normal", "triaged", "Marketing Operations", now - timedelta(days=4), {"campaign_type": "email campaign", "launch_date": "2026-07-12"}),
        _task(103, 3, "Onboard Acme Logistics", "Theo Reed", "high", "new", "Client Success", now - timedelta(hours=8), {"client_name": "Acme Logistics", "go_live_date": "2026-07-20"}),
        _task(104, 4, "Approve analytics platform renewal", "Lena Ortiz", "normal", "blocked", "Management Approval", now - timedelta(days=6), {"amount": 12400, "vendor": "Northstar Analytics"}),
        _task(105, 5, "Create product launch one-pager", "Noah Kim", "normal", "completed", "Production Queue", now - timedelta(days=3), {"asset_type": "one-pager", "channel": "sales enablement"}),
    ]


def _task(task_id: int, workflow_id: int, title: str, requester: str, priority: str, status: str, queue: str, created_at: datetime, form_data: dict) -> dict:
    return {
        "id": task_id,
        "workflow_template_id": workflow_id,
        "title": title,
        "requester_name": requester,
        "requester_email": f"{requester.split()[0].lower()}@example.com",
        "priority": priority,
        "status": status,
        "queue": queue,
        "assignee": None if status == "new" else "Operations Lead",
        "due_at": (created_at + timedelta(days=5)).isoformat(),
        "created_at": created_at.isoformat(),
        "form_data": form_data,
        "events": [{"event_type": "created", "message": "Task created from intake form", "created_at": created_at.isoformat()}],
        "reminders": [{"message": "Review due date", "remind_at": (created_at + timedelta(days=3)).isoformat(), "sent": False}],
        "automation_logs": [{"action_type": "email", "status": "simulated", "message": "SMTP not configured; email event logged."}],
    }
