# Finance Data Processing and Access Control Backend

This is a FastAPI-based backend for finance data processing with role-based access control (RBAC).

## Architecture

- **Framework**: FastAPI
- **Database**: MongoDB with Motor (async) and Beanie for ODM
- **Authentication**: JWT-based (mock implementation)
- **Validation**: Pydantic v2
- **RBAC**: Three roles - Viewer (read-only), Analyst (read + analytics), Admin (full CRUD + user management)

## Project Structure

```
app/
├── main.py          # FastAPI app setup
├── models/
│   ├── user.py      # User model
│   └── financial_record.py  # Financial record model
├── api/
│   ├── records.py   # Records endpoints
│   ├── dashboard.py # Dashboard endpoints
│   └── health.py    # Health check
├── services/
│   ├── record_service.py  # Business logic for records
│   └── user_service.py    # Business logic for users
└── core/
    └── auth.py      # Authentication and RBAC logic
```

## RBAC Enforcement

Permissions are enforced using FastAPI dependencies:

- `require_viewer`: Allows Viewer, Analyst, Admin
- `require_analyst`: Allows Analyst, Admin
- `require_admin`: Allows only Admin

JWT tokens are expected in the Authorization header. The token payload should contain `user_id` and `role`.

## Running the App

### Using Docker (Recommended)

1. Ensure Docker is installed and running
2. Start MongoDB: `docker run -d -p 27017:27017 mongo`
3. Run: `uvicorn app.main:app --reload`

### Using Local MongoDB (Windows)

1. Install MongoDB: `winget install MongoDB.Server`
2. Create data directories: `mkdir C:\data\db; mkdir C:\data\log`
3. Start MongoDB: `Start-Process -FilePath "C:\Program Files\MongoDB\Server\8.2\bin\mongod.exe" -ArgumentList "--dbpath C:\data\db --logpath C:\data\log\mongodb.log" -NoNewWindow`
4. Run: `uvicorn app.main:app --reload`

## APIs

- `POST /records`: Create record (Admin only)
- `GET /records`: Get records with filters (All roles)
- `PATCH /records/{id}`: Update record (Admin only)
- `DELETE /records/{id}`: Delete record (Admin only)
- `GET /dashboard/summary`: Get summary (Analyst/Admin only)
- `GET /health`: Health check

## Seeding Data

Run `python seed_data.py` to populate the database with sample users and records.