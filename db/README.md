# FlowRoute Demo SQL Database

These SQL files define a complete MariaDB demo workflow database named `flowroute_demo`.

- `schema.sql` creates tables, keys, JSON fields, timestamps, and foreign keys.
- `seed_demo.sql` loads sample workflow data for five operational workflows.
- `reset_demo_database.sql` is a convenience script for a later live MariaDB demo.

The test suite does not require MariaDB, the `mysql` CLI, or a reachable `DB_HOST`.
