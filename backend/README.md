# SurfaceAI Backend

Backend API service for **SurfaceAI**, an AI-powered steel surface defect detection and localization system.

- **Phase 1:** Backend Environment & Project Setup (completed)
- **Phase 2:** Modular Backend Architecture (completed — see [ARCHITECTURE.md](./ARCHITECTURE.md))

## Team Responsibilities
- **D1 – Uzair:** Frontend Development (React)
- **D2 – Smit:** Backend Development (FastAPI)
- **D3 – Fenil:** OpenCV and Image Processing
- **D4 – Parth:** AI/ML Model Development
- **D5 – Bhavya:** Database Development (PostgreSQL / SQLAlchemy)

## Tech Stack
- **Current:** Python `3.12`, FastAPI, Uvicorn, Pydantic, `pydantic-settings`, `python-dotenv`, `pytest`, `httpx`
- **Planned:** PostgreSQL, SQLAlchemy, OpenCV integration (D3), AI/ML inference integration (D4)

## Folder Structure
```text
backend/
├── app/
│   ├── api/
│   │   ├── endpoints/health.py          # Phase 1: GET /api/health
│   │   └── v1/endpoints/                # Phase 2: /api/v1/ router placeholders
│   │       ├── auth.py
│   │       ├── inspections.py
│   │       ├── predictions.py
│   │       ├── analytics.py
│   │       └── reports.py
│   ├── core/                            # Shared app settings/config boundary
│   ├── models/                          # Future SQLAlchemy ORM models
│   ├── schemas/                         # Future Pydantic request/response schemas
│   ├── services/                        # Business logic & D3/D4 orchestration
│   ├── database/                        # Future PostgreSQL engine & sessions
│   ├── dependencies/                    # Reusable FastAPI Depends() providers
│   ├── config.py                        # Phase 1 env-based Settings loader
│   └── main.py                          # FastAPI application entry point
├── storage/
│   ├── uploads/                         # Uploaded steel surface images
│   └── processed/                       # Processed images & outputs
├── tests/
│   ├── test_phase1.py                   # Phase 1 setup tests (TC01–TC10)
│   └── test_phase2_architecture.py      # Phase 2 structure & import tests
├── ARCHITECTURE.md                      # Detailed architecture & team integration plan
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

CI workflow lives at the repository root: `.github/workflows/backend-ci.yml`.

## Quick Start (Windows CMD)
```cmd
cd backend
python -m venv venv
venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

Optional local configuration:
```cmd
copy .env.example .env
```

## Run the Server
```cmd
uvicorn app.main:app --reload
```

- **Health Check:** [http://127.0.0.1:8000/api/health](http://127.0.0.1:8000/api/health)
- **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **OpenAPI JSON:** [http://127.0.0.1:8000/openapi.json](http://127.0.0.1:8000/openapi.json)

## Run Tests
```cmd
pytest -v
```
