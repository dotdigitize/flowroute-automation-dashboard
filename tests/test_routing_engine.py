from backend.routing_engine import route_task
from backend.seed_data import sample_routing_rules


def test_high_priority_it_routes_to_support():
    queue = route_task(
        {"workflow_name": "IT Support Request", "priority": "high"},
        sample_routing_rules(),
        "General Queue",
    )
    assert queue == "IT Support"


def test_purchase_over_threshold_routes_to_management():
    queue = route_task(
        {"workflow_name": "Purchase Approval", "amount": 12400},
        sample_routing_rules(),
        "Finance Review",
    )
    assert queue == "Management Approval"
