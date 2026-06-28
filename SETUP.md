# Setup

## 1. Build and Test Without MariaDB

These commands must work without creating a database, running MariaDB, installing the `mysql` CLI, or connecting to `DB_HOST`.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
npm install
npm run build
```

Keep `ENABLE_DATABASE=false` for local development without MariaDB.

## 2. Optional MariaDB Setup for Later Live Demo Deployment

Install MariaDB on your deployment host, create a database user named `flowroute_user`, and grant it access to `flowroute_demo`.

Example outline:

```sql
CREATE USER 'flowroute_user'@'%' IDENTIFIED BY 'change_this_password';
GRANT ALL PRIVILEGES ON flowroute_demo.* TO 'flowroute_user'@'%';
FLUSH PRIVILEGES;
```

Then load:

```bash
mysql -u flowroute_user -p < db/schema.sql
mysql -u flowroute_user -p flowroute_demo < db/seed_demo.sql
```

Update `.env` with `ENABLE_DATABASE=true` only when the MariaDB host is reachable.
