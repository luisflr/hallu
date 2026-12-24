# Feature Specification: Reseñas con opciones cerradas

**Feature Branch**: `006-resenas`
**Created**: 2026-12-23
**Status**: Draft

## User Scenarios & Testing

### User Story 1 - Reseñar un servicio contratado (Priority: P1)

Un cliente cuya contratación fue aceptada califica el servicio de instalación de vidrio templado.

**Why this priority**: las reseñas verificadas son la diferencia de Hallu frente a Google.

**Independent Test**: con una contratación aceptada, crear una reseña y verla publicada en el perfil, bajo ese servicio.

**Acceptance Scenarios**:

1. **Given** una contratación aceptada de un servicio, **When** el cliente abre "Reseñar", **Then** elige una calificación fija (Recomendado, Bueno, Regular o No conforme) y uno o más comentarios de una lista cerrada, sin texto libre.
2. **Given** la reseña enviada, **When** se publica, **Then** aparece al momento bajo ese servicio en el perfil, con las estrellas derivadas: Recomendado 5, Bueno 4, Regular 3, No conforme 1.
3. **Given** una reseña publicada, **When** el cliente intenta editarla, **Then** Hallu no lo permite.

---

### User Story 2 - La empresa responde (Priority: P1)

**Acceptance Scenarios**:

1. **Given** una reseña de su servicio, **When** el dueño elige una respuesta de una lista cerrada, **Then** se publica bajo la reseña y ya no puede responder otra vez ni cambiarla.
2. **Given** una reseña, **When** el dueño intenta borrarla u ocultarla, **Then** Hallu no lo permite; solo puede reportarla.

---

### User Story 3 - Recordatorio para reseñar (Priority: P2)

**Acceptance Scenarios**:

1. **Given** una contratación aceptada sin reseña, **When** pasan 7 días, **Then** el cliente recibe un correo para reseñar (supuesto).

### Edge Cases

- Una reseña por cliente, empresa y servicio: si el cliente contrata otra vez el mismo servicio y ya lo reseñó, no puede volver a reseñarlo ni a calificar a la empresa por ese servicio.
- Un cliente puede reseñar servicios distintos de la misma empresa, uno por cada servicio con contratación aceptada.
- Si la empresa deja de mostrar un servicio, sus reseñas siguen contando para el puntaje y se muestran en el perfil.
- Reportes de reseñas: van a la cola del admin (spec 009); solo el admin puede ocultar una reseña.

## Requirements

### Functional Requirements

- **FR-001**: El sistema DEBE permitir reseñar solo a un cliente con una contratación aceptada de ese servicio.
- **FR-002**: El sistema DEBE ofrecer 4 calificaciones fijas y derivar las estrellas (5, 4, 3 y 1).
- **FR-003**: Los comentarios DEBEN elegirse de una lista cerrada que administra el admin; no hay texto libre.
- **FR-004**: El sistema DEBE permitir una sola reseña por cliente, empresa y servicio, y no DEBE permitir editarla.
- **FR-005**: La empresa DEBE poder responder una sola vez con una opción de una lista cerrada, y reportar la reseña.
- **FR-006**: La empresa NO DEBE poder borrar ni ocultar reseñas.
- **FR-007**: El sistema DEBE recalcular las estrellas y el puntaje de la empresa al publicarse una reseña.
- **FR-008**: El sistema DEBE mostrar las reseñas agrupadas por servicio en el perfil y en el panel de la empresa.

### Key Entities

- **Review**: cliente, empresa, servicio de la empresa, contratación de origen, calificación, estrellas, estado (publicada, oculta por admin), fecha. Única por cliente, empresa y servicio.
- **ReviewComment**: opción de la lista cerrada (texto, activa, orden, categoría opcional).
- **ReviewReply**: reseña, opción de respuesta de la lista cerrada, fecha. Una por reseña.
- **ReplyOption**: texto, activa, orden.

## Success Criteria

### Measurable Outcomes

- **SC-001**: 0 reseñas sin contratación aceptada previa (prueba de reglas y auditoría).
- **SC-002**: Un cliente deja una reseña en menos de 30 segundos.

## Pendiente de contenido

- Lista inicial de comentarios (por ejemplo: "Puntual", "Cumplió lo acordado", "Buen precio", "Buena atención", "Trabajo limpio", "No cumplió el plazo", "Precio distinto al acordado") [NEEDS CLARIFICATION: lista final y si es la misma para todas las categorías].
- Lista inicial de respuestas de la empresa (por ejemplo: "Gracias por confiar en nosotros", "Lamentamos la experiencia, te contactaremos") [NEEDS CLARIFICATION: lista final].
