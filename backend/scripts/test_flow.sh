#!/usr/bin/env sh
set -e

echo "Register tenant and owner..."
curl -s -X POST http://localhost:8000/api/v1/auth/register   -H "Content-Type: application/json"   -d '{
    "tenant_name":"OpenICT Beekeeping",
    "tenant_slug":"openict-bees",
    "email":"admin@example.com",
    "password":"secret123",
    "full_name":"Admin User"
  }'
