# OpenHive Production Repo

Production-ready OpenHive backend scaffold with:
- FastAPI
- PostgreSQL
- SQLAlchemy 2.x
- Alembic migrations
- JWT authentication
- Multi-tenant data model
- Hive management
- Device registration
- Device-token ingestion
- React frontend starter
- Docker Compose

## Quick start

1. Copy environment file:

```bash
cp .env.example .env
```

2. Start the stack:

```bash
docker-compose up --build
```

3. Open:
- API docs: http://localhost:8000/docs
- Frontend: http://localhost:3000

## Default flow

### Register
`POST /api/v1/auth/register`

```json
{
  "tenant_name": "OpenICT Beekeeping",
  "tenant_slug": "openict-bees",
  "email": "admin@example.com",
  "password": "secret123"
}
```

### Create a hive
Use the returned bearer token.

### Register a device
`POST /api/v1/devices`

### Ingest readings
Use the returned `device_token` in header:

`X-Device-Token: <token>`

## Main endpoints
- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `GET /api/v1/auth/me`
- `GET /api/v1/hives`
- `POST /api/v1/hives`
- `GET /api/v1/devices`
- `POST /api/v1/devices`
- `POST /api/v1/ingest`
- `GET /api/v1/readings`
- `GET /api/v1/health`

## Notes
This is a solid production scaffold. The next logical additions are:
- refresh tokens
- alert rules and notifications
- audit logs
- RBAC expansion
- billing
- weather integration
