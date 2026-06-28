# Architecture

FlowRoute uses a FastAPI backend, a MariaDB-ready repository layer, and a React dashboard built with Vite, TypeScript, and Tailwind CSS 3.

The backend keeps business logic in small modules:

- `routing_engine.py` evaluates routing rules.
- `reminder_engine.py` finds due reminders.
- `automation_engine.py` applies safe email and webhook behavior.
- `reporting.py` computes operational metrics.
- `workflow_store.py` selects sample workflow data or MariaDB-backed behavior.

The health endpoint never requires a live database. Database-dependent writes return clear local development responses when `ENABLE_DATABASE=false`.
