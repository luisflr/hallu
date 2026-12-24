# Research: Cuentas y acceso

## 1. allauth headless en lugar de endpoints propios

- **Decisión**: usar `allauth.headless` (cliente `browser` para la web, `app` para Flutter más adelante).
- **Por qué**: registro, verificación, recuperación de contraseña, Google y sesiones ya están probados; nos quedan solo los campos propios (nombre, celular, términos).
- **Alternativas**: dj-rest-auth + simplejwt (más piezas y JWT en el navegador), endpoints propios (más código y más riesgo).

## 2. Sesión por cookie y mismo origen

- **Decisión**: la web usa cookie de sesión de Django y CSRF. Next.js reenvía `/api`, `/_allauth` y `/accounts` al backend (`rewrites` en `next.config.ts`).
- **Por qué**: sin CORS ni tokens en `localStorage`; las cookies son `HttpOnly` y `SameSite=Lax`.
- **Detalle**: Django usa barra final; por eso `skipTrailingSlashRedirect` y reglas con y sin barra.
- **Google**: el retorno `/accounts/google/login/callback/` pasa por el proxy; `USE_X_FORWARDED_HOST` hace que la URI de retorno use el dominio de la web.

## 3. Verificación obligatoria

- **Decisión**: `ACCOUNT_EMAIL_VERIFICATION = "mandatory"`. Sin verificar no se puede ingresar.
- **Efecto en el spec**: el escenario 1.3 ("cuenta sin verificar intenta contactar") no ocurre: la persona verifica antes de entrar. FR-002 se cumple igual.

## 4. Términos versionados

- **Decisión**: `TermsVersion` con fecha de vigencia y `TermsAcceptance` por usuario. La versión vigente es la última con `effective_at <= ahora`. Una migración carga la versión 1.0.
- **Google**: quien entra con Google acepta términos en `/cuenta`; los endpoints que escriben exigen `HasAcceptedCurrentTerms`.

## 5. Enumeración de cuentas

- **Decisión**: `ACCOUNT_PREVENT_ENUMERATION = True`: registrar un correo existente responde igual que uno nuevo.

## Pendiente

- Probar el ingreso con Google con credenciales reales (requiere crear el cliente OAuth).
- FR-010: allauth expone `/_allauth/browser/v1/auth/sessions`; falta la pantalla en la web.
