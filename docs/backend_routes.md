# Backend routes

All pages except register, login and health need a logged-in user.
Every POST form needs the CSRF token.

| Method | URL | What it does |
|---|---|---|
| GET, POST | /auth/register | Create an account |
| GET, POST | /auth/login | Log in |
| POST | /auth/logout | Log out |
| GET | /lessons/ | All topics and lessons |
| GET | /lessons/<id> | One lesson |
| GET | /quizzes/list | All quizzes (JSON) |
| GET, POST | /quizzes/<id> | Take a quiz |
| GET | /quizzes/result/<id> | Quiz result |
| GET | /progress/ | Progress per topic |
| POST | /progress/lessons/<id>/complete | Mark a lesson done |
| POST | /certificates/topics/<id> | Claim a certificate |
| GET | /certificates/<id> | Certificate PDF |
| GET | /api/recommendations | Level and next lesson (JSON) |
| GET | /api/health | Server check (JSON) |