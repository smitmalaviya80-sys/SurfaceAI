"""Authentication API endpoints placeholder (future phase).

Planned prefix: ``/api/v1/auth``
Planned routes: ``POST /register``, ``POST /login``, ``POST /refresh``, ``GET /me``.
Service owner: ``app.services`` (auth service) + ``app.database`` (D5 PostgreSQL).
"""

from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["Authentication"])
