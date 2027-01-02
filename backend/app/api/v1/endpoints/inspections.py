"""Inspection management API endpoints placeholder (future phase).

Planned prefix: ``/api/v1/inspections``
Planned routes: ``POST /`` (upload image), ``GET /`` (list), ``GET /{id}``, ``DELETE /{id}``.
Service owner: ``app.services`` (inspection service) + ``storage/uploads/`` + D5 PostgreSQL.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/inspections", tags=["Inspections"])
