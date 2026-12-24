# Feature Specification: Administración

**Feature Branch**: `009-administracion`
**Created**: 2026-12-23
**Status**: Draft

## User Scenarios & Testing

### User Story 1 - Aprobar registros de empresas (Priority: P1)

El admin (el dueño de Hallu, único usuario del backend) revisa las empresas en revisión.

**Why this priority**: solo las empresas aprobadas se ven y pueden ser premium.

**Independent Test**: como admin, aprobar una empresa y rechazar otra con motivo.

**Acceptance Scenarios**:

1. **Given** la cola de empresas en revisión, **When** el admin abre una, **Then** ve en una sola pantalla sus datos, el resultado del padrón de SUNAT, servicios y fotos, y puede aprobar o rechazar con motivo.
2. **Given** un cambio sensible pendiente, **When** el admin lo aprueba, **Then** reemplaza la versión publicada.
3. **Given** una empresa publicada, **When** el admin la suspende con motivo, **Then** sale de las búsquedas y su premium se pausa.

---

### User Story 2 - Moderar reportes (Priority: P1)

**Acceptance Scenarios**:

1. **Given** un reporte de reseña o de perfil, **When** el admin lo resuelve, **Then** elige sin acción, pedir corrección, ocultar o suspender, y quien reportó recibe un aviso.

---

### User Story 3 - Gestionar catálogos (Priority: P1)

**Acceptance Scenarios**:

1. **Given** el backend, **When** el admin crea o desactiva categorías, servicios por categoría, ciudades, distritos, comentarios de reseña y respuestas de empresa, **Then** los cambios se ven en el frontend sin desplegar código.

---

### User Story 4 - Ver suscripciones y cobros (Priority: P2)

**Acceptance Scenarios**:

1. **Given** el backend, **When** el admin abre Suscripciones, **Then** ve cada empresa con su estado, monto actual, próximos cobros, cobros rechazados y boletas.

---

### User Story 5 - Alertas (Priority: P3)

**Acceptance Scenarios**:

1. **Given** una empresa con muchas solicitudes rechazadas, o con un RUC que dejó de estar activo o habido, **When** el admin abre Alertas, **Then** la ve marcada para revisión.

### Edge Cases

- Ninguna acción del admin borra reseñas; solo las oculta, con motivo guardado.
- Toda acción del admin queda registrada con fecha y motivo.

## Requirements

### Functional Requirements

- **FR-001**: Solo el usuario admin DEBE acceder al backend de administración.
- **FR-002**: El admin DEBE poder aprobar, rechazar con motivo y suspender empresas, y aprobar cambios sensibles.
- **FR-003**: El admin DEBE poder resolver reportes de reseñas y perfiles.
- **FR-004**: El admin DEBE poder gestionar categorías, servicios por categoría, ciudades, distritos, comentarios de reseña y respuestas de empresa.
- **FR-005**: El admin DEBE ver suscripciones, cobros, cobros rechazados y boletas.
- **FR-006**: El sistema DEBE cargar cada día el padrón reducido del RUC de SUNAT y marcar las empresas cuyo RUC cambió de estado.
- **FR-007**: El sistema DEBE guardar un registro de auditoría de cada acción del admin.

### Key Entities

- **Report**: autor, objeto reportado (reseña o empresa), motivo, estado, resolución, fecha.
- **AdminAction**: admin, acción, objeto, motivo, fecha.
- **Catálogos**: Category, CatalogService, City, District, ReviewComment, ReplyOption.

## Success Criteria

### Measurable Outcomes

- **SC-001**: La carga diaria del padrón termina antes de las 6:00 (hora de Lima).
- **SC-002**: El 100% de las acciones del admin queda en el registro de auditoría.
