# Implementation Plan: Cuentas y acceso

**Branch**: `001-cuentas-y-acceso` | **Date**: 2026-12-24 | **Spec**: [spec.md](spec.md)

## Summary

Cuentas de usuario con correo y contraseña (verificación obligatoria), ingreso con Google, aceptación versionada de términos y permisos aplicados en la API. Se apoya en django-allauth en modo headless: el frontend de Next.js llama a sus endpoints y a la API propia de Hallu por el mismo origen, gracias al proxy de Next.js.

## Technical Context

**Language/Version**: Python 3.12 (Django 5.2 LTS, DRF 3.16+), TypeScript 5 (Next.js 16, React 19)
**Primary Dependencies**: django-allauth 65 (headless, socialaccount Google, usersessions), django-environ, psycopg 3, Tailwind CSS 4
**Storage**: PostgreSQL 16
**Testing**: pytest, pytest-django, factory_boy, pytest-cov; ESLint y `tsc` en la web
**Target Platform**: Docker (Linux); navegadores móviles
**Project Type**: web (monorepo `backend/` + `web/`)
**Performance Goals**: SC-001 (registro y vuelta al perfil en menos de 90 s)
**Constraints**: Ley 29733 (consentimiento versionado); sin claves en el repositorio
**Scale/Scope**: MVP Arequipa

## Constitution Check

| Principio | Cumple | Cómo |
| --- | --- | --- |
| Reglas en servicios | Sí | `apps/accounts/services.py` y `selectors.py`; vistas y formulario solo llaman ahí |
| Permisos en la API | Sí | `IsVerified`, `HasAcceptedCurrentTerms` en `apps/core/permissions.py` |
| Pruebas | Sí | 21 pruebas; cobertura 97% en `apps` (meta 80%) |
| Primero el celular, en español | Sí | Formularios de una columna, textos en español de Perú |
| Sin claves en el repo | Sí | `.env.example` con valores vacíos |

## Project Structure

```text
backend/
├── config/settings/ (base, local, test, production)
├── apps/core/        salud, CSRF, permisos comunes
├── apps/accounts/    User, TermsVersion, TermsAcceptance, formularios, servicios, API
└── templates/account/email/  correos en español
web/src/
├── app/ (registro, ingresar, verificar-correo/[key], cuenta, recuperar-clave, terminos, privacidad)
├── components/ (ui, site-header)
└── lib/api.ts       cliente de allauth headless y de /api/v1
```

**Structure Decision**: monorepo web, según la constitución.

## Decisiones

Ver [research.md](research.md). La principal: verificación de correo obligatoria antes de ingresar, que cumple FR-002 de forma más estricta que el escenario 1.3 del spec.
