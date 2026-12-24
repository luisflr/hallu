# Feature Specification: Panel de empresa, KPIs y CRM

**Feature Branch**: `008-panel-de-empresa`
**Created**: 2026-12-23
**Status**: Draft

## User Scenarios & Testing

### User Story 1 - Gestionar la empresa (Priority: P1)

El dueño de un catering actualiza su información desde el celular.

**Why this priority**: las empresas gestionan su propia información en el frontend; solo el admin entra al backend.

**Independent Test**: como dueño, editar perfil, servicios y fotos, y ver contactos, solicitudes y reseñas por servicio.

**Acceptance Scenarios**:

1. **Given** el dueño de una empresa, **When** abre su panel, **Then** ve las secciones: Perfil, Servicios, Contactos, Solicitudes, Reseñas y Plan.
2. **Given** la sección Reseñas, **When** la abre, **Then** ve las reseñas agrupadas por servicio, con estrellas, comentarios y la opción de responder una vez o reportar.
3. **Given** un usuario que no es dueño de esa empresa, **When** intenta abrir su panel o su API, **Then** Hallu lo rechaza.

---

### User Story 2 - KPIs (premium) (Priority: P1)

**Acceptance Scenarios**:

1. **Given** una empresa premium, **When** abre KPIs, **Then** ve para un rango de fechas: contactos por canal y por día, solicitudes, contrataciones aceptadas, tasa de respuesta, estrellas promedio y posición promedio en búsquedas de su categoría.
2. **Given** una empresa gratuita, **When** abre KPIs, **Then** solo ve el total de contactos del mes y una invitación al premium.

---

### User Story 3 - CRM liviano (premium) (Priority: P1)

**Acceptance Scenarios**:

1. **Given** una empresa premium, **When** abre un contacto, **Then** puede cambiar su estado (nuevo, cotizado, contratado, perdido) y agregar notas privadas.
2. **Given** la lista de contactos, **When** filtra por estado, **Then** ve solo los de ese estado.

### Edge Cases

- Si la empresa vuelve a gratuita, sus estados y notas del CRM se conservan, pero quedan ocultos hasta que vuelva a premium.
- Las notas del CRM son privadas de la empresa; ni el cliente ni otras empresas las ven.
- Un dueño con varias empresas elige cuál administrar.

## Requirements

### Functional Requirements

- **FR-001**: El sistema DEBE ofrecer al dueño, en el frontend, la gestión de perfil, servicios del catálogo, fotos, contactos, solicitudes, reseñas por servicio y plan.
- **FR-002**: El sistema DEBE calcular los KPIs por día y mostrarlos solo a empresas premium.
- **FR-003**: El sistema DEBE permitir a empresas premium cambiar el estado CRM de cada contacto y guardar notas privadas.
- **FR-004**: El sistema DEBE calcular la posición promedio en búsquedas a partir de los resultados mostrados por día.
- **FR-005**: Solo el dueño DEBE acceder al panel y a la API de su empresa.

### Key Entities

- **DailyCompanyStats**: empresa, fecha, contactos por canal, apariciones en búsqueda, posición promedio, solicitudes, aceptadas, rechazadas, vencidas.
- **LeadNote**: contacto, autor, texto, fecha.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Los KPIs del día anterior están listos antes de las 6:00 (hora de Lima).
- **SC-002**: Un dueño cambia el estado de un contacto en 2 toques.
