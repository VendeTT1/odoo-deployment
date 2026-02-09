Odoo Docker Multi-Instance Setup

This repository provides a clean, reproducible setup for running isolated Odoo instances using Docker and PostgreSQL, with a controlled initialization process.

The goal is to:

Start a fresh Odoo instance

Create a database with predefined modules

Secure the default admin account

Create a client user

Avoid manual database manipulation whenever possible

Stack

Odoo: 18

PostgreSQL: 15

Docker / Docker Compose

Python (XML-RPC) for provisioning

Project Structure
.
├── docker-compose.yml
├── odoo.conf
├── scripts/
│   └── provisioning.py
└── README.md

Prerequisites

Docker

Docker Compose

Python 3.10+

Ports used must be free (example: 8070)

1. Start the Containers

From the project root:

docker compose up -d


This starts:

PostgreSQL container

Odoo application container

Wait 30–60 seconds for Odoo to be ready.

2. Initialize the Database (One Time Only)

Run this command once per database:

docker compose run --rm client5-app odoo \
  -c /etc/odoo/odoo.conf \
  -d client5_db \
  -i base,sale,purchase,inventory,point_of_sale \
  --without-demo=all \
  --stop-after-init


Expected behavior:

Database is created

Modules are installed

Command exits automatically (this is normal)

⚠️ Do not re-run this on an existing database

3. Access Odoo

Open your browser:

http://localhost:8070


At this stage:

Database exists

Default admin user exists

Admin password is still the default

4. Run Provisioning Script

Run the provisioning script once on a fresh database:

python scripts/provisioning.py


This script performs:

Change default admin password

Create client user

Assign correct permissions/groups

⚠️ Re-running this script on the same DB is not supported unless explicitly designed to be idempotent.

5. Login

You can now log in using:

The new admin password

Or the client user credentials created by the script

6. Stop or Reset
Stop containers (keep data)
docker compose down

Full reset (delete database and start fresh)
docker compose down -v
docker compose up -d

Rules & Assumptions

One Odoo instance = one PostgreSQL database

Default admin is secured, not removed

Clients never receive full system admin access

If something breaks during bootstrap → reset, don’t patch

Manual DB edits are discouraged

Notes

Container exit after DB initialization is expected

XML-RPC access depends on correct credentials and permissions

PostgreSQL access is restricted via odoo.conf