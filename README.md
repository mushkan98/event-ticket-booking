# Event Ticket Booking System

A full-stack TDD kata for the Incubyte assessment: a Django REST API
(PostgreSQL, JWT authentication) and a React single-page app.

> Status: work in progress. Phase 0 (project foundation) is complete.
> Next: Phase 1 (accounts and authentication).

## Tech stack
- **Backend:** Python, Django, Django REST Framework, Simple JWT
- **Database:** PostgreSQL (Docker Compose for local development)
- **Frontend:** React, Vite, JavaScript, Tailwind CSS, React Router, Axios
- **Testing:** pytest, pytest-django, pytest-cov, Vitest, React Testing Library
- **Quality:** Ruff

## Project structure
- `backend/`: Django project (`config/` settings, `apps/accounts`, `apps/events`, `apps/bookings`)
- `frontend/`: React app (added in a later phase)
- `docs/`: architecture notes and test reports
- `prompts/`: AI chat history, grouped by development phase

## Getting started (backend)

Prerequisites: Git, Python 3.12 or newer, and Docker Desktop (running).
Commands below are for Windows Command Prompt. On macOS or Linux use `cp` instead
of `copy`, and `source .venv/bin/activate` instead of `.venv\Scripts\activate`.

1. Clone the repository:
   ```
   git clone https://github.com/mushkan98/event-ticket-booking.git
   cd event-ticket-booking
   ```
2. Create your private settings file from the template:
   ```
   copy .env.example .env
   ```
   Open `.env` and replace both `change-me` values (`DJANGO_SECRET_KEY` and
   `DB_PASSWORD`) with random strings. You can generate one with:
   ```
   py -c "import secrets; print(secrets.token_urlsafe(50))"
   ```
   The `.env` file is git-ignored and must never be committed.
3. Start PostgreSQL:
   ```
   docker compose up -d
   docker compose ps
   ```
   The `db` service should show as `healthy`.
4. Create the Python environment and install dependencies:
   ```
   cd backend
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements\dev.txt
   ```
5. Verify the setup:
   ```
   python manage.py check
   ```

Database migrations are added in Phase 1, together with the custom User model.

## Running tests
The PostgreSQL container must be running. pytest creates and removes its own
temporary `test_` database, so your development database is not touched.
```
cd backend
.venv\Scripts\activate
pytest -v
```
Code style checks:
```
ruff check .
ruff format .
```

## API reference
_To be completed._

## Test report
_To be completed._

## Screenshots
_To be completed._

## My AI Usage
_Draft notes, to be completed before submission._
- **Tools used:** Claude (Anthropic chat interface)
- **How it was used:** planning, architecture and project scaffolding so far
- **Reflection:** _to be written_

The full, unedited AI conversation history is in the `prompts/` folder.

## Deployment
_Optional, to be completed._