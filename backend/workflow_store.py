from typing import Any

from backend.database import DatabaseUnavailable, MariaDB
from backend.models import AutomationRule, IntakeForm, RoutingRule, Task, TaskCreate, WorkflowTemplate
from backend.routing_engine import route_task
from backend.seed_data import sample_forms, sample_routing_rules, sample_tasks, sample_workflows


class WorkflowStore:
    def __init__(self, database: MariaDB | None = None):
        self.database = database or MariaDB()
        self.local_tasks = sample_tasks()
        self.local_rules = sample_routing_rules()
        self.local_automation_rules: list[dict[str, Any]] = [
            {"id": 1, "name": "Log intake confirmation", "event_type": "task_created", "action_type": "email", "target": "requester", "enabled": True},
            {"id": 2, "name": "Notify operations webhook", "event_type": "task_status_changed", "action_type": "webhook", "target": "https://example.invalid/flowroute", "enabled": False},
        ]

    @property
    def is_database_enabled(self) -> bool:
        return self.database.settings.database_configured

    def workflows(self) -> list[dict[str, Any]]:
        if not self.is_database_enabled:
            return sample_workflows()
        return self.database.fetch_all("SELECT id, name, description, default_queue, active FROM workflow_templates ORDER BY name")

    def create_workflow(self, workflow: WorkflowTemplate) -> dict[str, Any]:
        if not self.is_database_enabled:
            return {"mode": "local_read_only", "message": "Enable MariaDB to create workflows.", "workflow": workflow.model_dump()}
        new_id = self.database.execute(
            "INSERT INTO workflow_templates (name, description, default_queue, active) VALUES (%s, %s, %s, %s)",
            (workflow.name, workflow.description, workflow.default_queue, workflow.active),
        )
        return {**workflow.model_dump(), "id": new_id}

    def forms(self) -> list[dict[str, Any]]:
        if not self.is_database_enabled:
            return sample_forms()
        return self.database.fetch_all("SELECT id, workflow_template_id, name, fields_json AS fields FROM intake_forms ORDER BY name")

    def form(self, form_id: int) -> dict[str, Any] | None:
        return next((form for form in self.forms() if int(form["id"]) == form_id), None)

    def create_form(self, form: IntakeForm) -> dict[str, Any]:
        if not self.is_database_enabled:
            return {"mode": "local_read_only", "message": "Enable MariaDB to create forms.", "form": form.model_dump()}
        raise DatabaseUnavailable("Form creation SQL can be enabled after schema deployment.")

    def tasks(self) -> list[dict[str, Any]]:
        if not self.is_database_enabled:
            return self.local_tasks
        return self.database.fetch_all("SELECT * FROM tasks ORDER BY created_at DESC")

    def task(self, task_id: int) -> dict[str, Any] | None:
        return next((task for task in self.tasks() if int(task["id"]) == task_id), None)

    def create_task(self, task: TaskCreate) -> dict[str, Any]:
        if not self.is_database_enabled:
            workflow = next((item for item in sample_workflows() if item["id"] == task.workflow_template_id), sample_workflows()[0])
            context = {"priority": task.priority, "workflow_name": workflow["name"], **task.form_data}
            queue = route_task(context, self.local_rules, workflow["default_queue"])
            new_task = Task(
                id=max(item["id"] for item in self.local_tasks) + 1,
                workflow_template_id=task.workflow_template_id,
                title=task.title,
                requester_name=task.requester_name,
                requester_email=task.requester_email,
                priority=task.priority,
                queue=queue,
                form_data=task.form_data,
                events=[{"event_type": "created", "message": "Local development task created in memory."}],
            ).model_dump()
            self.local_tasks.append(new_task)
            return new_task
        raise DatabaseUnavailable("Task creation SQL can be enabled after schema deployment.")

    def update_status(self, task_id: int, status: str, note: str = "") -> dict[str, Any] | None:
        task = self.task(task_id)
        if task and not self.is_database_enabled:
            task["status"] = status
            task.setdefault("events", []).append({"event_type": "status_changed", "message": note or f"Status changed to {status}"})
        return task

    def assign(self, task_id: int, assignee: str, queue: str | None = None) -> dict[str, Any] | None:
        task = self.task(task_id)
        if task and not self.is_database_enabled:
            task["assignee"] = assignee
            if queue:
                task["queue"] = queue
            task.setdefault("events", []).append({"event_type": "assigned", "message": f"Assigned to {assignee}"})
        return task

    def add_reminder(self, task_id: int, reminder: dict[str, Any]) -> dict[str, Any] | None:
        task = self.task(task_id)
        if task and not self.is_database_enabled:
            task.setdefault("reminders", []).append({**reminder, "sent": False})
        return task

    def routing_rules(self) -> list[dict[str, Any]]:
        return self.local_rules if not self.is_database_enabled else self.database.fetch_all("SELECT * FROM routing_rules ORDER BY priority, name")

    def create_routing_rule(self, rule: RoutingRule) -> dict[str, Any]:
        if not self.is_database_enabled:
            item = {**rule.model_dump(), "id": max(item["id"] for item in self.local_rules) + 1}
            self.local_rules.append(item)
            return item
        raise DatabaseUnavailable("Routing rule creation SQL can be enabled after schema deployment.")

    def automation_rules(self) -> list[dict[str, Any]]:
        return self.local_automation_rules

    def create_automation_rule(self, rule: AutomationRule) -> dict[str, Any]:
        item = {**rule.model_dump(), "id": max(item["id"] for item in self.local_automation_rules) + 1}
        self.local_automation_rules.append(item)
        return item

    def automation_logs(self) -> list[dict[str, Any]]:
        return [log for task in self.local_tasks for log in task.get("automation_logs", [])]
