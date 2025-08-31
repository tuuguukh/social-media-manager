# social-media-manager

Zero→Prod starter for a Social Media Management app.

## Stack
- **Backend:** Django 5 + DRF, Celery, Redis, Postgres
- **Frontend:** Next.js 14 (React 18)
- **Dev:** Docker Compose
- **CI:** GitHub Actions (builds + container publish to GHCR)

## Quick Start (Local, Docker)

```bash
cp .env.example .env
docker compose up --build
# In another terminal:
docker compose exec backend python manage.py createsuperuser
```

Open:
- Backend: http://localhost:8000/admin/
- Frontend: http://localhost:3000

## GitHub (push this to your repo)

```bash
git init
git remote add origin https://github.com/tuuguukh/social-media-manager.git
git add .
git commit -m "feat: initial zero-to-prod starter"
git branch -M main
git push -u origin main
```

## CI

- **CI** runs on every push to `main` (backend env-less tests placeholder + frontend build).
- **Container publish** workflow builds Docker images for backend & frontend to **GitHub Container Registry (GHCR)** when you push a tag (e.g., `v0.1.0`).

To publish images:
```bash
git tag v0.1.0
git push origin v0.1.0
```

Images will appear as:
- `ghcr.io/<owner>/social-media-manager-backend:<tag>`
- `ghcr.io/<owner>/social-media-manager-frontend:<tag>`

## Next — Facebook/Instagram Integration
- Use `core/tasks.py` to call the **Meta Graph API**.
- Store page + IG business account tokens in `OAuthToken`.
- Add OAuth endpoints in `core/views.py` (`/api/auth/facebook/login`, `/api/auth/facebook/callback`).

> Security: rotate & encrypt tokens at rest; use short-lived tokens with refresh where possible.

## Local without Docker
- Start Postgres + Redis.
- Backend:
  ```bash
  cd backend
  python -m venv venv && source venv/bin/activate  # Windows: venv\Scripts\activate
  pip install -r requirements.txt
  python manage.py migrate
  python manage.py runserver
  celery -A proj worker -l info
  celery -A proj beat -l info
  ```
- Frontend:
  ```bash
  cd frontend
  npm install --legacy-peer-deps
  npm run dev
  ```
