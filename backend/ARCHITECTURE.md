# SurfaceAI Backend Architecture (Phase 2)

Modular, layered FastAPI architecture for **SurfaceAI** — AI-based steel surface defect detection and localization.

## 1. Request & Layer Flow

```mermaid
flowchart LR
    D1["D1: React Frontend (Uzair)"] -->|REST JSON / Multipart| API["API Layer (app/api/v1/endpoints)"]
    API --> Schema["Schema Layer (app/schemas)"]
    API --> Dep["Dependencies (app/dependencies)"]
    API --> Service["Service Layer (app/services)"]
    Service --> D3["D3: OpenCV (Fenil)"]
    Service --> D4["D4: AI/ML Model (Parth)"]
    Service --> Store["Storage (uploads / processed)"]
    Service --> DB["Database Layer (app/database + app/models)"]
    DB --> D5["D5: PostgreSQL (Bhavya)"]
    Core["Core / Config (app/core, app/config.py)"] -.-> API
    Core -.-> Service
    Core -.-> DB
```

## 2. Layer Responsibilities

| Layer | Directory | Responsibility |
| :--- | :--- | :--- |
| **API Layer** | `app/api/v1/endpoints/` | Receives HTTP requests, calls services, returns HTTP responses. No business or SQL logic. |
| **Schema Layer** | `app/schemas/` | Pydantic request/response models for input validation and OpenAPI docs. |
| **Service Layer** | `app/services/` | Core business logic and coordination between storage, D3, D4, and database. |
| **Model Layer** | `app/models/` | SQLAlchemy ORM models mapping Python classes to PostgreSQL tables. |
| **Database Layer** | `app/database/` | Engine setup, session lifecycle, and database connectivity (with D5). |
| **Dependency Layer** | `app/dependencies/` | Shared FastAPI `Depends()` helpers (settings, DB sessions, current user). |
| **Core Layer** | `app/core/` (+ `app/config.py`) | App-wide config, constants, logging, and security utilities. |

*(Phase 1's `app/config.py` and `GET /api/health` in `app/api/endpoints/health.py` stay intact for backward compatibility.)*

## 3. API Versioning & Planned `/api/v1/` Contract

All new endpoints will be mounted under **`/api/v1/`** so future versions (`/api/v2/`) can be introduced without breaking existing clients.

| Module | Planned Prefix | Expected Methods | Request / Response Summary | Handling Service |
| :--- | :--- | :--- | :--- | :--- |
| `auth.py` | `/api/v1/auth` | `POST`, `GET` | Register/login credentials → JWT tokens & user profile | Auth service + `database` |
| `inspections.py` | `/api/v1/inspections` | `POST`, `GET`, `DELETE` | Steel image upload / query filters → inspection metadata & status | Inspection service + `storage/uploads/` |
| `predictions.py` | `/api/v1/predictions` | `POST`, `GET` | Inspection/image ID → defect class, confidence, bounding boxes, overlay ref | Prediction service + D3 + D4 |
| `analytics.py` | `/api/v1/analytics` | `GET` | Date/defect filters → counts, defect distribution, time trends | Analytics service + `database` |
| `reports.py` | `/api/v1/reports` | `POST`, `GET` | Inspection ID → generated summary report metadata / downloadable file | Report service + `storage/processed/` |

*Health check preserved at `GET /api/health` (unversioned operational probe).*

## 4. Team Integration Plan (Future Phases)

| Role | Owner | Integration Boundary | Status |
| :--- | :--- | :--- | :--- |
| **D1 – Frontend** | Uzair | React calls FastAPI REST endpoints (`/api/v1/*`) via JSON and `multipart/form-data` image uploads; CORS configured in a later phase. | Planned |
| **D2 – Backend** | Smit | Receives validated HTTP requests, saves files to `storage/uploads/`, orchestrates D3/D4/D5, returns standardized JSON. | Phase 2 structure ready |
| **D3 – OpenCV** | Fenil | Service layer passes uploaded image path/bytes to a preprocessing interface (resize, denoise, contrast) and saves output to `storage/processed/`. | Not yet connected |
| **D4 – AI/ML** | Parth | Service layer passes preprocessed image to inference wrapper and receives defect labels, confidence scores, and localization boxes. | Not yet connected |
| **D5 – Database** | Bhavya | SQLAlchemy engine/sessions in `app/database/` and ORM entities in `app/models/` connect to PostgreSQL using env-based DB URL. | Not yet connected |

## 5. Storage Layout

- `storage/uploads/` — Raw uploaded steel surface images (gitignored except `.gitkeep`).
- `storage/processed/` — Annotated/preprocessed image outputs and generated reports (gitignored except `.gitkeep`).
