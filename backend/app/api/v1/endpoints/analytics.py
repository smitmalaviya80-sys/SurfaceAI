"""Analytics API endpoints placeholder (future phase).

Planned prefix: ``/api/v1/analytics``
Planned routes: ``GET /summary``, ``GET /defects/distribution``, ``GET /trends``.
Service owner: ``app.services`` (analytics service) + D5 PostgreSQL aggregations.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/analytics", tags=["Analytics"])
