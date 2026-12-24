# Contratos: Cuentas y acceso

Todas las rutas se llaman desde la web por el mismo origen. Las escrituras envían el encabezado `X-CSRFToken`.

## API de Hallu (`/api/v1/`)

| Método y ruta | Permiso | Respuesta |
| --- | --- | --- |
| `GET /api/v1/health/` | público | `{"status": "ok"}` |
| `GET /api/v1/csrf/` | público | 204 y cookie `csrftoken` |
| `GET /api/v1/terms/current/` | público | `{version, terms_url, privacy_url, effective_at}` o 404 |
| `GET /api/v1/me/` | sesión | `{id, email, name, phone, email_verified, terms_accepted}` |
| `PATCH /api/v1/me/` | sesión | `{name?, phone?}` → el mismo objeto |
| `POST /api/v1/me/terms/accept/` | sesión | `{version}`; 400 si no es la vigente |

## allauth headless (`/_allauth/browser/v1/`)

| Método y ruta | Cuerpo | Resultado esperado |
| --- | --- | --- |
| `POST auth/signup` | `{email, password, name, phone?, accept_terms}` | 401 con flujo `verify_email` pendiente; 400 con errores |
| `POST auth/email/verify` | `{key}` | 200 con sesión iniciada |
| `POST auth/login` | `{email, password}` | 200; 401 si falta verificar |
| `GET auth/session` / `DELETE auth/session` | | estado de sesión / cerrar sesión |
| `POST auth/password/request` | `{email}` | 200 (misma respuesta exista o no) |
| `POST auth/password/reset` | `{key, password}` | 200 o 401 |
| `POST auth/provider/redirect` | formulario: `provider=google, process=login, callback_url, csrfmiddlewaretoken` | redirección a Google |
| `GET`/`DELETE auth/sessions` | | sesiones abiertas (FR-010) |
