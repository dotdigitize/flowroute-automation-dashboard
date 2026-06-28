# Security

No authentication is required for local development. Before exposing FlowRoute publicly, add authentication, authorization, HTTPS, audit logging, rate limits, and network access controls.

Security design notes:

- Raw SQL endpoints are not exposed.
- SQL statements must use parameterized queries.
- User-submitted scripts are not executed.
- Real emails are not sent unless SMTP settings and `ENABLE_REAL_EMAIL=true` are configured.
- External webhook URLs are not called unless `ENABLE_REAL_WEBHOOKS=true` is configured.
- Secrets belong in `.env` or a deployment secret manager and must not be committed.
