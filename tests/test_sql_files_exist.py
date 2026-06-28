from pathlib import Path


def test_required_sql_files_exist_and_reference_mariadb_tables():
    root = Path(__file__).resolve().parents[1]
    required = ["db/schema.sql", "db/seed_demo.sql", "db/reset_demo_database.sql", "db/README.md"]
    for relative in required:
        assert (root / relative).exists()
    schema = (root / "db/schema.sql").read_text()
    for table in [
        "workflow_templates",
        "intake_forms",
        "form_fields",
        "tasks",
        "task_events",
        "routing_rules",
        "reminders",
        "automation_rules",
        "automation_logs",
        "webhook_events",
        "email_events",
        "report_snapshots",
    ]:
        assert table in schema
    assert "AUTO_INCREMENT" in schema
    assert "ENGINE=InnoDB" in schema
