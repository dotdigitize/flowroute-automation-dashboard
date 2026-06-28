from typing import Any, Literal

from pydantic import BaseModel, Field


TaskStatus = Literal["new", "triaged", "in_progress", "blocked", "completed"]


class WorkflowTemplate(BaseModel):
    id: int | None = None
    name: str
    description: str = ""
    default_queue: str
    active: bool = True


class IntakeForm(BaseModel):
    id: int | None = None
    workflow_template_id: int
    name: str
    fields: list[dict[str, Any]] = Field(default_factory=list)


class TaskCreate(BaseModel):
    workflow_template_id: int
    title: str
    requester_name: str
    requester_email: str | None = None
    priority: str = "normal"
    form_data: dict[str, Any] = Field(default_factory=dict)


class Task(BaseModel):
    id: int
    workflow_template_id: int
    title: str
    requester_name: str
    requester_email: str | None = None
    priority: str
    status: TaskStatus = "new"
    queue: str
    assignee: str | None = None
    due_at: str | None = None
    form_data: dict[str, Any] = Field(default_factory=dict)
    events: list[dict[str, Any]] = Field(default_factory=list)
    reminders: list[dict[str, Any]] = Field(default_factory=list)
    automation_logs: list[dict[str, Any]] = Field(default_factory=list)


class StatusUpdate(BaseModel):
    status: TaskStatus
    note: str = ""


class AssignmentUpdate(BaseModel):
    assignee: str
    queue: str | None = None


class ReminderCreate(BaseModel):
    remind_at: str
    message: str


class RoutingRule(BaseModel):
    id: int | None = None
    name: str
    workflow_name: str | None = None
    field_name: str
    operator: Literal["equals", "contains", "greater_than"]
    value: str
    target_queue: str
    enabled: bool = True


class AutomationRule(BaseModel):
    id: int | None = None
    name: str
    event_type: str
    action_type: Literal["email", "webhook"]
    target: str
    enabled: bool = True
