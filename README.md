# RelayOps

**A modular backend API for SaaS user management and authentication.**

## Overview

RelayOps is a backend engineering portfolio project built with FastAPI and SQLAlchemy. It demonstrates modular API design, database persistence, input validation, password security, and automated testing.

## Current Features

- User registration REST endpoint.
- Email format validation.
- Duplicate email protection.
- Argon2 password hashing.
- Safe user response schemas.
- SQLite database integration.
- Automated tests with pytest.
- Interactive OpenAPI documentation.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend language |
| FastAPI | REST API framework |
| SQLAlchemy | Database ORM |
| SQLite | Development database |
| Pydantic | Data validation |
| Argon2 | Password hashing |
| pytest | Automated testing |

## Project Structure

```text
app/
  main.py
  core/
    config.py
    database.py
    security.py
  modules/
    users/
      models.py
      routes.py
      schemas.py
tests/
  test_security.py
  test_user_schemas.py
requirements.txt
.gitignore
README.md
```

## Local Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

## API Documentation

Open http://127.0.0.1:8000/docs

## Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | API health check |
| POST | /users/ | Register a user |

## Registration Example

```json
{
  "first_name": "Amir",
  "last_name": "Sayed",
  "email": "amir@example.com",
  "password": "StrongPass123!"
}
```

Successful registration returns HTTP 201. Duplicate email addresses return HTTP 409.

## Security

- Passwords are hashed with Argon2.
- Original passwords are not stored in the database.
- Password hashes are excluded from API responses.
- Email uniqueness is enforced by the database.

## Testing

Run the test suite:

```powershell
python -m pytest -v
```

Current verified baseline: 6 tests passed.

## Development Status

This project is under active development. Login, JWT authentication, workspaces, API keys, webhooks, database migrations, and production deployment are planned. They are not yet implemented.

## License

To be determined.
