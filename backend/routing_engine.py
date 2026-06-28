from typing import Any

from backend.models import RoutingRule


def route_task(task_context: dict[str, Any], rules: list[RoutingRule | dict[str, Any]], default_queue: str) -> str:
    for raw_rule in rules:
        rule = raw_rule if isinstance(raw_rule, RoutingRule) else RoutingRule(**raw_rule)
        if not rule.enabled:
            continue
        if rule.workflow_name and task_context.get("workflow_name") != rule.workflow_name:
            continue
        if _matches(task_context.get(rule.field_name), rule.operator, rule.value):
            return rule.target_queue
    return default_queue


def _matches(actual: Any, operator: str, expected: str) -> bool:
    if operator == "equals":
        return str(actual).lower() == expected.lower()
    if operator == "contains":
        return expected.lower() in str(actual).lower()
    if operator == "greater_than":
        try:
            return float(actual) > float(expected)
        except (TypeError, ValueError):
            return False
    return False
