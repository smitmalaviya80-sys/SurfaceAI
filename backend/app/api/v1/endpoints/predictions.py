"""AI defect prediction API endpoints placeholder (future phase).

Planned prefix: ``/api/v1/predictions``
Planned routes: ``POST /`` (run inference), ``GET /{inspection_id}``.
Integration: Calls D3 (Fenil - OpenCV preprocessing) then D4 (Parth - AI/ML model).
"""

from fastapi import APIRouter

router = APIRouter(prefix="/predictions", tags=["Predictions"])
