# Architecture

Browser -> Flask routes -> services -> SQLAlchemy models -> SQLite

## Folders
- `backend/app/`: the application
- `backend/migrations/`: database versions
- `backend/tests/`: automated tests
- `frontend/`: Jinja templates and static files

## Modules (Flask blueprints)
| Module | Responsibility |
|---|---|
| main | Home page and health check |
| auth | Register, log in, log out |
| learning | Topics and lessons |
| assessment | Quizzes and scoring |
| progress | Completed lessons |
| certificates | Eligibility and PDF |
| ml | Recommendations |

## Security
- Passwords hashed with bcrypt
- Session login and CSRF protection on forms
- Rate limits: login 5 per minute, registration 10 per hour
- Quiz scores calculated on the server
- Students can only open their own results and certificates
- Student code is never executed

## Recommendations
Currently simple rules based on the average quiz score (80+ advanced,
50+ intermediate, otherwise beginner). The ML model will replace them.