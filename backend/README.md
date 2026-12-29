# SurfaceAI Backend

Backend API service for **SurfaceAI**, an AI-powered steel surface defect detection system.

This repository currently contains **Phase 1: Backend Environment & Project Setup** — a clean FastAPI starter project with environment-based configuration, a health check endpoint, Swagger documentation, and automated tests.

## Team Responsibilities
- **Smit:** Backend Development (this `backend/` service)
- **Parth:** AI/ML Model Development
- **Uzair:** Frontend Development
- **Fenil:** OpenCV and Image Processing
- **Bhavya:** Database Development

## Required Software
- **Python 3.12+** (with `pip` included)
- **Git** (for version control when ready)
- **Windows Command Prompt (CMD)** or PowerShell

Verify your installation:
```cmd
python --version
pip --version
```

## Project Structure
```text
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app initialization and metadata
│   ├── config.py            # Environment-variable configuration (Settings)
│   └── api/
│       ├── __init__.py
│       └── endpoints/
│           ├── __init__.py
│           └── health.py    # GET /api/health endpoint
├── tests/
│   ├── __init__.py
│   └── test_phase1.py       # Automated tests (TC01-TC10)
├── .env.example             # Safe placeholder configuration template
├── .gitignore               # Files excluded from Git
├── requirements.txt         # Project Python dependencies
└── README.md                # This guide
```

## 1. Create the Virtual Environment
Open Windows Command Prompt (CMD) and navigate to the `backend` folder:
```cmd
cd backend
python -m venv venv
```

A virtual environment (`venv`) keeps SurfaceAI's Python packages separate from other projects on your computer.

## 2. Activate the Virtual Environment
In Windows Command Prompt (CMD):
```cmd
venv\Scripts\activate.bat
```

When activated, your prompt will start with `(venv)`.

To deactivate later:
```cmd
deactivate
```

## 3. Install Dependencies
With `(venv)` active, install all required packages:
```cmd
python -m pip install -r requirements.txt
```

## 4. Environment Configuration (Optional)
The backend works immediately with safe default settings. To customize values locally, copy `.env.example` to `.env`:
```cmd
copy .env.example .env
```

Never commit `.env` or any real secrets (passwords, API keys, tokens) to Git. `.gitignore` already excludes `.env`.

## 5. Start the Backend Server
With `(venv)` active inside `backend\`:
```cmd
uvicorn app.main:app --reload
```

- `--reload` restarts the server automatically whenever you save a code change (for local development).
- The server runs by default at `http://127.0.0.1:8000`.

## 6. Check the Health Endpoint & Swagger Documentation
Once the server is running, open your browser:

- **Health Check:** [http://127.0.0.1:8000/api/health](http://127.0.0.1:8000/api/health)  
  Expected JSON response:
  ```json
  {
    "status": "healthy",
    "application": "SurfaceAI Backend",
    "version": "1.0.0"
  }
  ```
- **Swagger UI (Interactive API Docs):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **OpenAPI JSON Schema:** [http://127.0.0.1:8000/openapi.json](http://127.0.0.1:8000/openapi.json)

## 7. Run Automated Tests
With `(venv)` active inside `backend\`:
```cmd
pytest -v
```

This runs all Phase 1 tests (`TC01` through `TC10`) verifying imports, app startup, the health endpoint, 404 handling, API docs, configuration loading, and installed dependencies.
