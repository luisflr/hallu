# Hallu

Directorio de negocios y profesionales con RUC en Perú: los clientes los encuentran, los contactan gratis y los reseñan solo después de una contratación aceptada. Las empresas pueden pagar un plan premium.

## Estructura

| Carpeta | Contenido |
| --- | --- |
| `backend/` | Django 5.2 + Django REST Framework, PostgreSQL, django-allauth |
| `web/` | Next.js 16 (App Router, TypeScript, Tailwind) |
| `specs/` | Specs en formato Spec Kit (`spec.md`, `plan.md`, `tasks.md`) |
| `.specify/memory/constitution.md` | Principios del proyecto |

## Levantar el entorno local

Requiere Docker.

```bash
cp .env.example .env
docker compose up --build
```

- Web: http://localhost:3000
- API: http://localhost:8000/api/v1/health/
- Admin de Django: http://localhost:8000/admin/ (crea tu usuario con `docker compose exec backend python manage.py createsuperuser`)
- Correos de prueba (Mailpit): http://localhost:8025

## Pruebas y calidad

```bash
docker compose exec backend pytest --cov=apps
docker compose exec backend ruff check .
cd web && npm run lint && npx tsc --noEmit
```

Sin Docker, el backend necesita un PostgreSQL local y `DATABASE_URL` en `backend/.env`:

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest
```

El CI (`.github/workflows/ci.yml`) corre lo mismo en cada pull request.

## Ingresar con Google

Crea un ID de cliente OAuth (tipo Aplicación web) en Google Cloud Console con la URI de redirección `http://localhost:3000/accounts/google/login/callback/` y llena `GOOGLE_CLIENT_ID` y `GOOGLE_CLIENT_SECRET` en `.env`.

## Flujo de trabajo

GitHub Flow con commits convencionales. Por cada spec: `/speckit.plan`, `/speckit.tasks`, `/speckit.implement`. Estado del spec 001: `specs/001-cuentas-y-acceso/tasks.md`.
