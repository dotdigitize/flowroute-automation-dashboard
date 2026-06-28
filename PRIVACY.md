# Privacy

FlowRoute stores workflow, task, form, reminder, automation, email event, webhook event, and report data in the configured MariaDB database when deployed.

No cloud APIs are required. If users configure SMTP or webhooks, data may leave the local server depending on their settings.

Operators are responsible for securing backups, database users, database permissions, server access, and production deployments.
