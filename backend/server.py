from fastapi import FastAPI, HTTPException, Response

from backend.automation_engine import process_email, process_webhook
from backend.config import get_settings
from backend.database import MariaDB
from backend.models import (
    AssignmentUpdate,
    AutomationRule,
    IntakeForm,
    ReminderCreate,
    RoutingRule,
    StatusUpdate,
    TaskCreate,
    WorkflowTemplate,
)
from backend.reminder_engine import due_reminders
from backend.reporting import overview, queue_performance, status_aging
from backend.workflow_store import WorkflowStore

settings = get_settings()
app = FastAPI(title=settings.app_name)
store = WorkflowStore(MariaDB(settings))


@app.get("/health")
def health() -> dict:
    return {"app": settings.app_name, "status": "ok", "database": store.database.health()}


@app.get("/api/workflows")
def get_workflows() -> list[dict]:
    return store.workflows()


@app.post("/api/workflows", status_code=201)
def post_workflow(workflow: WorkflowTemplate, response: Response) -> dict:
    result = store.create_workflow(workflow)
    if result.get("mode") == "local_read_only":
        response.status_code = 503
    return result


@app.get("/api/forms")
def get_forms() -> list[dict]:
    return store.forms()


@app.post("/api/forms", status_code=201)
def post_form(form: IntakeForm, response: Response) -> dict:
    result = store.create_form(form)
    if result.get("mode") == "local_read_only":
        response.status_code = 503
    return result


@app.get("/api/forms/{form_id}")
def get_form(form_id: int) -> dict:
    form = store.form(form_id)
    if not form:
        raise HTTPException(status_code=404, detail="Form not found")
    return form


@app.post("/api/tasks", status_code=201)
def post_task(task: TaskCreate) -> dict:
    return store.create_task(task)


@app.get("/api/tasks")
def get_tasks() -> list[dict]:
    return store.tasks()


@app.get("/api/tasks/{task_id}")
def get_task(task_id: int) -> dict:
    task = store.task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.patch("/api/tasks/{task_id}/status")
def patch_status(task_id: int, update: StatusUpdate) -> dict:
    task = store.update_status(task_id, update.status, update.note)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.setdefault("automation_logs", []).append(process_email(settings, task, task.get("requester_email") or "requester", "Task status updated"))
    return task


@app.patch("/api/tasks/{task_id}/assign")
def patch_assign(task_id: int, update: AssignmentUpdate) -> dict:
    task = store.assign(task_id, update.assignee, update.queue)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.post("/api/tasks/{task_id}/reminders", status_code=201)
def post_reminder(task_id: int, reminder: ReminderCreate) -> dict:
    task = store.add_reminder(task_id, reminder.model_dump())
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.get("/api/reminders/due")
def get_due_reminders() -> list[dict]:
    reminders = []
    for task in store.tasks():
        for reminder in due_reminders(task.get("reminders", [])):
            reminders.append({"task_id": task["id"], **reminder})
    return reminders


@app.post("/api/routing-rules", status_code=201)
def post_routing_rule(rule: RoutingRule) -> dict:
    return store.create_routing_rule(rule)


@app.get("/api/routing-rules")
def get_routing_rules() -> list[dict]:
    return store.routing_rules()


@app.post("/api/automation-rules", status_code=201)
def post_automation_rule(rule: AutomationRule) -> dict:
    result = store.create_automation_rule(rule)
    if rule.action_type == "webhook":
        result["last_check"] = process_webhook(settings, {"id": "rule-test"}, rule.target)
    return result


@app.get("/api/automation-rules")
def get_automation_rules() -> list[dict]:
    return store.automation_rules()


@app.get("/api/automation-logs")
def get_automation_logs() -> list[dict]:
    return store.automation_logs()


@app.get("/api/reports/overview")
def get_report_overview() -> dict:
    return overview(store.tasks(), store.automation_logs())


@app.get("/api/reports/queue-performance")
def get_queue_performance() -> list[dict]:
    return queue_performance(store.tasks())


@app.get("/api/reports/status-aging")
def get_status_aging() -> list[dict]:
    return status_aging(store.tasks())
