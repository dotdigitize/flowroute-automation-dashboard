# FlowRoute Automation Dashboard

FlowRoute Automation Dashboard is a MariaDB-ready workflow automation system for converting repeated business processes into tracked workflows with intake forms, routing rules, reminders, status changes, automation logs, webhook events, email events, and operational reporting.

## Overview

FlowRoute helps teams replace scattered requests in email, spreadsheets, text messages, and memory with structured workflow operations.

## Why FlowRoute Exists

Repeated business work needs intake, routing, ownership, due dates, reminders, activity history, and reporting. FlowRoute provides those building blocks without requiring paid external APIs.

## Core Features

- Workflow templates and intake forms
- Queue routing rules
- Task status, assignment, events, and reminders
- Safe email and webhook automation logs
- Operational reports for queue counts and status aging

## Architecture

FastAPI serves the API and React/Vite/Tailwind provides the operations dashboard. The data layer is MariaDB-ready and serves sample workflow data when local database mode is disabled.

## MariaDB Database

The real application design uses MariaDB as its database engine.

## Demo SQL Database

SQL files in `db/` create the `flowroute_demo` database and sample workflow data.

## Workflow Model

Workflow templates define the process, intake forms collect structured data, tasks track work, and events preserve operational history.

## Task Intake and Routing

Routing rules evaluate workflow fields such as priority, campaign type, purchase amount, or workflow name and place tasks into the correct queue.

## Reminders

Reminders are stored per task and can be queried through `/api/reminders/due`.

## Email and Webhook Automation

Email and webhook automation is safe by default. If SMTP is not configured, FlowRoute logs a simulated email event. If real webhooks are disabled, FlowRoute logs a skipped webhook event.

## Operational Reporting

Reports include overview metrics, queue performance, and status aging.

## Local Development Without a Database

Set `ENABLE_DATABASE=false`. The health endpoint works without MariaDB and database-backed reads return sample workflow data.

## MariaDB Setup for Deployment

Use `db/schema.sql` and `db/seed_demo.sql` with a MariaDB server when you are ready for a live demo deployment.

## Backend Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
uvicorn backend.server:app --reload
```

## Frontend Setup

```bash
npm install
npm run build
npm run dev
```

## Loading the Demo Database Later

Create a MariaDB user such as `flowroute_user`, grant access to `flowroute_demo`, then run the SQL files in `db/`.

## Running Tests

```bash
python -m pytest
npm run build
```

Tests do not require MariaDB, the `mysql` CLI, or a reachable `DB_HOST`.

## API Overview

The API includes health, workflows, forms, tasks, status updates, assignments, reminders, routing rules, automation rules, automation logs, and reports.

## Security Notes

Do not expose a local development deployment publicly. Add authentication, authorization, HTTPS, and production access controls first.

## Privacy Notes

Data is stored in the configured MariaDB database when deployed. SMTP and webhook configuration may send data outside the local server.

## Project Structure

- `backend/` FastAPI backend
- `frontend/` React dashboard
- `db/` MariaDB schema and sample workflow data
- `tests/` unit and API health tests

## License

Apache License 2.0. Copyright 2026 Jose Perez.

## Attribution

Created by Jose Perez.
