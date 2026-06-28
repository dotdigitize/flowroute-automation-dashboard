# Contributing

Contributions should keep FlowRoute MariaDB-ready, safe by default, and testable without a running database.

Before submitting changes:

```bash
python -m pytest
npm run build
```

Do not add alternate embedded database dependencies, raw SQL endpoints, paid external APIs, or tests that require a live MariaDB server.
