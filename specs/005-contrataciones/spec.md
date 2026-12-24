# Feature Specification: Solicitudes de contratación

**Feature Branch**: `005-contrataciones`
**Created**: 2026-12-23
**Status**: Draft

## User Scenarios & Testing

### User Story 1 - Solicitar una contratación (Priority: P1)

Un cliente acordó por WhatsApp un trabajo con una vidriería y quiere registrarlo para poder reseñar.

**Why this priority**: una contratación aceptada es el único camino a una reseña y el indicador principal de reputación.

**Independent Test**: desde "Mis contactos", solicitar un servicio, aceptarlo como empresa y comprobar que se habilita la reseña.

**Acceptance Scenarios**:

1. **Given** un cliente con un Lead de una empresa, **When** solicita la contratación de uno de sus servicios, **Then** se crea una solicitud en estado "solicitado" y la empresa recibe un aviso.
2. **Given** una solicitud en estado "solicitado", **When** la empresa la acepta, **Then** pasa a "aceptado", el cliente recibe un aviso y puede reseñar ese servicio (spec 006).
3. **Given** una solicitud en estado "solicitado", **When** la empresa la rechaza, **Then** pasa a "rechazado" y el cliente recibe un aviso.
4. **Given** una solicitud sin respuesta, **When** pasan 3 días, **Then** pasa a "vencido" y el cliente puede volver a solicitar.

---

### User Story 2 - La empresa gestiona solicitudes (Priority: P1)

**Acceptance Scenarios**:

1. **Given** una empresa con solicitudes pendientes, **When** abre su panel, **Then** las ve con cliente, servicio, fecha y tiempo restante, y puede aceptar o rechazar cada una.

---

### User Story 3 - Reputación por contrataciones (Priority: P2)

**Acceptance Scenarios**:

1. **Given** una solicitud aceptada, **When** se recalcula el puntaje de la empresa, **Then** cuenta como una contratación aceptada para el orden del listado y los KPIs.

### Edge Cases

- Un cliente solo puede tener una solicitud pendiente por empresa y servicio a la vez.
- Un cliente puede solicitar otra vez un servicio ya aceptado (un trabajo nuevo). Cuenta como contratación aceptada, pero no habilita una segunda reseña de ese servicio (spec 006).
- Empresa suspendida: sus solicitudes pendientes vencen y no se aceptan nuevas.
- Empresa que rechaza muchas solicitudes: el admin la ve en una alerta de revisión. [NEEDS CLARIFICATION: umbral, por ejemplo más del 50% en 30 días con al menos 10 solicitudes].

## Requirements

### Functional Requirements

- **FR-001**: El sistema DEBE permitir solicitar una contratación solo a un cliente con un Lead previo de esa empresa.
- **FR-002**: La solicitud DEBE indicar uno de los servicios visibles de la empresa.
- **FR-003**: El sistema DEBE manejar los estados: solicitado, aceptado, rechazado y vencido.
- **FR-004**: Solo el dueño de la empresa DEBE poder aceptar o rechazar.
- **FR-005**: Una solicitud sin respuesta DEBE vencer a los 3 días, con un proceso programado.
- **FR-006**: El sistema DEBE avisar por correo al crear, aceptar, rechazar y vencer una solicitud.
- **FR-007**: Las contrataciones aceptadas DEBEN sumar al puntaje de la empresa y a sus KPIs.

### Key Entities

- **HireRequest**: cliente, empresa, servicio de la empresa, Lead de origen, estado, fecha de solicitud, fecha de respuesta, fecha de vencimiento.

## Success Criteria

### Measurable Outcomes

- **SC-001**: El 100% de las solicitudes sin respuesta pasa a "vencido" dentro de la hora siguiente a cumplir 3 días.
- **SC-002**: Un cliente solicita una contratación en 2 toques desde "Mis contactos".
