# QWShortLink

URL shortener monorepo: Django REST Framework backend (`backend/`) and React + Vite + TypeScript frontend (`frontend/`).

## Running

Use `docker-compose.dev.yml` for development. `docker-compose.yml` is production only, so don't use it locally.

```bash
docker compose -f docker-compose.dev.yml up --build
```

Source is mounted into the containers, so code changes hot reload. Containers: `qwshortlink-backend` (:8000), `qwshortlink-frontend` (:5173), `qwshortlink-celery`, `qwshortlink-celery-beat`, `qwshortlink-db`, `qwshortlink-redis`.

- Backend tests: `docker exec -t qwshortlink-backend pytest -v`
- Backend type check: `docker exec -t qwshortlink-backend mypy .`
- Django commands: `docker exec -it qwshortlink-backend python3 manage.py <cmd>`
- Frontend checks: `docker exec -t qwshortlink-frontend npm run lint` and `npm run build`

## Structure

- `backend/config/`: settings, URLs, Celery app
- `backend/users/`: `CustomUser`, auth views (dj-rest-auth, Google OAuth), Celery tasks
- `backend/links/`: `Link` model and `LinkViewSet`
- `backend/core/`: shared utilities (pagination)
- `backend/tests/`: pytest suite and fixtures (`conftest.py`)
- `frontend/src/`: `App.tsx` (routes), `api.ts` (axios instance), `components/` (all pages and widgets), `locale/` (`en.json`, `uk.json`)

All API routes are under `/api/`. JWT is stored in HttpOnly cookies. `/l/:shortCode` is a frontend route that redirects through `/api/links/<id>/redirect/`.

## Rules

- Don't edit code unrelated to the task.
- Inline single-use helpers unless they improve readability and reduce complexity.
- Follow PEP 8 for Python.
- Don't add comments unless the logic is really obscure.
- Test your changes in Docker.

## Translations

- Frontend: put all user-facing strings in `frontend/src/locale/en.json` and `uk.json`, never hardcode them.
- Backend: show all user-facing strings with gettext. To update translations, run `django-admin makemessages -l uk` and `django-admin compilemessages` in the backend container, and edit the `.po` files under `backend/locale/uk/` directly.
