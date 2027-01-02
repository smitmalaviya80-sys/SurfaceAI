"""Report generation API endpoints placeholder (future phase).

Planned prefix: ``/api/v1/reports``
Planned routes: ``POST /generate/{inspection_id}``, ``GET /{report_id}``, ``GET /{report_id}/download``.
Service owner: ``app.services`` (report service) + ``storage/processed/``.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/reports", tags=["Reports"])
