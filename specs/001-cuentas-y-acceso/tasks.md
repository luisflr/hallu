# Tasks: Cuentas y acceso

## Fase 1: Base (sprint 0)

- [x] T001 Monorepo `backend/` + `web/`, `.gitignore`, `.env.example`
- [x] T002 Settings por entorno (base, local, test, production) con django-environ
- [x] T003 Docker Compose: PostgreSQL, Mailpit, Django y Next.js
- [x] T004 CI en GitHub Actions: ruff, migraciones al día, pytest con cobertura mínima 80%, lint, tipos y build de la web
- [x] T005 Endpoints de salud y CSRF

## Fase 2: Historias P1

- [x] T006 [US1] Modelo `User` por correo y su manager
- [x] T007 [US1] `TermsVersion`, `TermsAcceptance` y versión inicial 1.0
- [x] T008 [US1] Formulario de registro con nombre, celular y términos; servicios y selectores
- [x] T009 [US1] Verificación obligatoria de correo y correos en español
- [x] T010 [US2] Proveedor Google y adaptador que completa el nombre
- [ ] T011 [US2] Probar el ingreso con Google con un cliente OAuth real
- [x] T012 [US3] Proxy de Next.js y páginas públicas sin sesión
- [x] T013 Permisos `IsVerified` y `HasAcceptedCurrentTerms`
- [x] T014 API `me`, términos vigentes y aceptación
- [x] T015 Web: registro, ingreso, verificar correo, cuenta y aceptación de términos

## Fase 3: Historias P2

- [x] T016 [US5] Recuperar contraseña (API y pantallas)
- [ ] T017 [US4] Pregunta "¿Buscas servicios o tienes un negocio?" (depende del spec 002)
- [ ] T018 FR-010 Pantalla para cerrar sesión en todos los dispositivos
- [ ] T019 Volver al perfil de origen después de registrarse (US3, escenario 2; depende del spec 003)
- [ ] T020 Prueba de punta a punta con Playwright del registro completo
