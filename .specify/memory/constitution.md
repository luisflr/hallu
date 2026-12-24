# Project Constitution: Hallu

Versión 1.0 · 23 de diciembre de 2026

## Purpose

Hallu es un directorio web donde negocios y profesionales con RUC de Perú publican sus servicios por categorías, y los clientes los encuentran, los contactan gratis y los reseñan solo después de una contratación aceptada. Hallu no intermedia el trabajo ni el pago del servicio: solo cobra un plan premium mensual a las empresas.

## Core Principles

### 1. Code Quality

- Las reglas de negocio viven en el backend, en una capa de servicios (`services.py`) y de consultas (`selectors.py`) por app de Django. Vistas, serializers y el frontend no repiten reglas.
- Los permisos se validan en la API, por objeto. El frontend solo oculta vistas; ocultar no es proteger.
- Configuración por variables de entorno. Nunca claves, tokens ni datos personales en el repositorio.
- Estilo: `ruff` en Python, `eslint` y `prettier` en TypeScript. Tipos estrictos en TypeScript.
- Código, nombres de modelos y endpoints en inglés; textos de interfaz y specs en español.

### 2. Testing Standards

- Toda regla de negocio de un spec tiene una prueba antes de darse por terminada.
- Meta: 80% de cobertura en `services.py` y `selectors.py`. El resto sin meta fija.
- Pruebas de API por rol para cada endpoint que escribe (visitante, cliente, dueño, dueño premium, admin).
- Integraciones externas (Mercado Pago, padrón de SUNAT, facturación electrónica) se prueban con respuestas grabadas; los webhooks, con firmas de prueba y envíos duplicados.
- 3 o 4 pruebas de punta a punta (Playwright) de los flujos críticos.
- CI en verde es requisito para unir un pull request.

### 3. User Experience

- Primero el celular: cada pantalla se diseña y prueba en un Android de gama media con datos móviles.
- Toda la interfaz en español de Perú; montos en soles (S/).
- Las páginas públicas (portada, búsqueda, perfiles, reseñas) se renderizan en el servidor para que Google las indexe.
- Accesibilidad básica: contraste suficiente, etiquetas en formularios, navegación con teclado.

### 4. Performance Requirements

- Páginas públicas: Largest Contentful Paint menor a 2,5 s en 4G (objetivo).
- Búsqueda: respuesta de la API menor a 500 ms con 5 000 empresas publicadas (objetivo).
- Imágenes redimensionadas y servidas en formato web moderno.

## Technical Decisions

### Architecture

- Monorepo: `backend/` (Django + Django REST Framework) y `web/` (Next.js con App Router y TypeScript). Más adelante `mobile/` (Flutter).
- Backend: una app de Django por dominio (`accounts`, `catalog`, `companies`, `leads`, `hiring`, `reviews`, `billing`, `moderation`, `analytics`).
- Base de datos: PostgreSQL. Búsqueda de texto con la búsqueda de texto completo de PostgreSQL.
- Autenticación: un solo modelo de usuario; correo con verificación y Google. Sesión en la web por cookie segura emitida por el backend.
- Administración: Django Admin con acciones propias. Solo el dueño de Hallu tiene acceso.
- Tres entornos con la misma imagen Docker: local, staging y producción.

### Dependencies

- Pagos: Mercado Pago (suscripciones con tarjeta).
- Datos de RUC: padrón reducido del RUC de SUNAT, cargado a la base cada día.
- Comprobantes: boleta electrónica por un proveedor con API (por elegir).
- Imágenes: Cloudflare R2. Correo transaccional: Brevo. Errores: Sentry.

## Development Workflow

- GitHub Flow: una rama por spec o tarea, pull request a `main`, CI en verde para unir.
- Commits convencionales (`feat:`, `fix:`, `chore:`, `test:`, `docs:`).
- Flujo SDD: spec → plan → tareas → implementación. Un spec cambia antes que el código si cambia una regla.
- Definición de terminado por tarea: pruebas, CI en verde, desplegado en staging y probado en el celular.

## Constraints

- Hallu no contrata ni cobra el servicio entre cliente y empresa, ni cobra comisión por trabajo.
- Datos personales según la Ley 29733: consentimiento con versión y fecha, y nada de datos personales en logs.
- Solo se publican empresas con RUC 10 o 20 activo y habido, y aprobadas por el admin.
- MVP solo en Arequipa, con cuatro categorías iniciales: abogados, contadores, vidrierías y catering. El código no asume una ciudad ni una categoría fija.
