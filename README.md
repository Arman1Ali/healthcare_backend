# Healthcare Backend API

Django REST Framework backend to manage patients, doctors and patient-doctor mappings, with JWT authentication and PostgreSQL.

## Tech stack
Django, Django REST Framework, PostgreSQL (Docker), SimpleJWT, drf-spectacular (Swagger)

## Setup
```bash
git clone <your-repo-url>
cd <repo-folder>
python -m venv venv
venv\Scripts\activate          # Windows  (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
cp .env.example .env           # then edit the values
docker compose up -d           # starts PostgreSQL on port 5434
python manage.py migrate
python manage.py runserver
```
- Swagger docs: http://localhost:8000/api/docs/
- Health check: http://localhost:8000/health/

## Authentication
Register, then log in to get an `access` token. Send it as `Authorization: Bearer <token>`.

## Endpoints
| Method | URL | Description |
|---|---|---|
| POST | /api/auth/register/ | Register (name, email, password) |
| POST | /api/auth/login/ | Login, returns JWT tokens |
| POST | /api/patients/ | Add a patient |
| GET | /api/patients/ | List your patients |
| GET/PUT/DELETE | /api/patients/<id>/ | Get, update, delete a patient |
| POST | /api/doctors/ | Add a doctor |
| GET | /api/doctors/ | List all doctors |
| GET/PUT/DELETE | /api/doctors/<id>/ | Get, update, delete a doctor (edit and delete only by creator) |
| POST | /api/mappings/ | Assign a doctor to a patient |
| GET | /api/mappings/ | List mappings of your patients |
| GET | /api/mappings/<patient_id>/ | Doctors assigned to a patient |
| DELETE | /api/mappings/<id>/ | Remove a mapping |

## Design notes
- Patients are private to the user who created them; other users get 404.
- `GET /api/mappings/<patient_id>/` and `DELETE /api/mappings/<id>/` share a URL shape, so the number means patient id for GET and mapping id for DELETE.
- A doctor can't be assigned to the same patient twice (400).
- All errors return `{"error": "...", "details": {...}}`.
- Settings and secrets come from environment variables.