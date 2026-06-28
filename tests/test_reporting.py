from backend.reporting import overview, queue_performance, status_aging
from backend.seed_data import sample_tasks


def test_overview_counts_open_tasks():
    report = overview(sample_tasks(), [{"status": "simulated"}])
    assert report["open_tasks"] == 4
    assert report["automation_events"] == 1


def test_queue_and_status_reports_return_rows():
    tasks = sample_tasks()
    assert queue_performance(tasks)
    assert status_aging(tasks)
