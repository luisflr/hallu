# Feature Specification: Registro y aprobación de empresas

**Feature Branch**: `002-registro-de-empresas`
**Created**: 2026-12-23
**Status**: Draft

## User Scenarios & Testing

### User Story 1 - Registrar un negocio con RUC (Priority: P1)

El dueño de una vidriería registra su negocio para aparecer en Hallu.

**Why this priority**: sin empresas publicadas no hay directorio.

**Independent Test**: registrar una empresa con un RUC activo y habido y llevarla hasta "en revisión".

**Acceptance Scenarios**:

1. **Given** un usuario verificado, **When** ingresa un RUC 10 o 20 activo y habido, **Then** Hallu completa la razón social y la dirección fiscal desde su copia del padrón de SUNAT.
2. **Given** un RUC que no está activo y habido, o que no existe en el padrón, **When** intenta seguir, **Then** Hallu no lo deja y explica el motivo.
3. **Given** un RUC ya registrado por otra cuenta, **When** intenta usarlo, **Then** Hallu no lo deja y le ofrece reportarlo al admin.
4. **Given** los datos básicos completos, **When** llena contacto, perfil y servicios y toca "Enviar a revisión", **Then** la empresa pasa a "en revisión" y recibe un correo de confirmación.

---

### User Story 2 - Elegir servicios del catálogo (Priority: P1)

**Acceptance Scenarios**:

1. **Given** una empresa de la categoría Vidrierías, **When** agrega servicios, **Then** solo puede elegirlos de la lista de servicios de sus categorías definida por el admin.
2. **Given** una empresa gratuita con 3 servicios, **When** intenta agregar un cuarto, **Then** Hallu se lo impide y le muestra el plan premium.
3. **Given** un servicio de una empresa gratuita, **When** sube una segunda foto a ese servicio, **Then** Hallu se lo impide (límite de 1 foto por servicio).

---

### User Story 3 - Aprobación del admin (Priority: P1)

**Acceptance Scenarios**:

1. **Given** una empresa en revisión, **When** el admin la aprueba, **Then** pasa a "publicada", aparece en las búsquedas y recibe un correo.
2. **Given** una empresa en revisión, **When** el admin la rechaza con un motivo, **Then** pasa a "rechazada", recibe el motivo por correo y puede corregir y reenviar.
3. **Given** una empresa publicada, **When** el admin la suspende, **Then** deja de aparecer, su perfil muestra "No disponible" y, si era premium, su plan se pausa.

---

### User Story 4 - Editar el perfil publicado (Priority: P2)

**Acceptance Scenarios**:

1. **Given** una empresa publicada, **When** cambia fotos, horario, descripción o servicios, **Then** el cambio se publica al momento.
2. **Given** una empresa publicada, **When** cambia RUC, nombre comercial, WhatsApp o categoría principal, **Then** el cambio queda en revisión y se sigue mostrando la versión aprobada hasta que el admin lo apruebe.

### Edge Cases

- Una cuenta puede registrar más de una empresa (cada una con su RUC).
- El padrón no tiene un RUC recién creado: Hallu avisa que el padrón se actualiza a diario y permite reintentar al día siguiente.
- Una empresa publicada cuyo RUC deja de estar activo o habido en el padrón: el sistema la marca para revisión del admin, sin ocultarla automáticamente.
- Al bajar de premium a gratuita con más de 3 servicios o más de 1 foto por servicio: se ocultan los que pasan el límite, sin borrarlos (spec 007).

## Requirements

### Functional Requirements

- **FR-001**: El sistema DEBE aceptar RUC 10 (persona natural con negocio) y RUC 20 (empresa).
- **FR-002**: El sistema DEBE validar el RUC contra una copia local del padrón reducido del RUC de SUNAT, actualizada cada día, y exigir estado activo y condición habido.
- **FR-003**: El sistema DEBE pedir: nombre comercial, categoría principal (y otras opcionales), ciudad, distritos donde atiende, WhatsApp, teléfono, correo, horario, logo y descripción.
- **FR-004**: El sistema DEBE permitir elegir servicios solo del catálogo por categoría, cada uno con precio referencial "desde S/" opcional.
- **FR-005**: El sistema DEBE limitar a 3 servicios con 1 foto cada uno en el plan gratuito, y a 5 servicios con 2 fotos cada uno en premium.
- **FR-006**: El sistema DEBE manejar los estados: borrador, en revisión, publicada, rechazada y suspendida.
- **FR-007**: Solo las empresas publicadas DEBEN aparecer en búsquedas y perfiles públicos.
- **FR-008**: Solo el dueño DEBE poder administrar su empresa en el MVP.
- **FR-009**: El sistema DEBE avisar por correo cada cambio de estado.
- **FR-010**: Los cambios sensibles (RUC, nombre comercial, WhatsApp, categoría principal) DEBEN volver a revisión sin ocultar la versión aprobada.

### Key Entities

- **Company**: dueño, RUC, razón social, nombre comercial, slug, categoría principal, otras categorías, ciudad, distritos, WhatsApp, teléfono, correo, horario, logo, descripción, estado, motivo de rechazo, fecha de aprobación.
- **CompanyService**: empresa, servicio del catálogo, precio desde, orden, visible.
- **ServicePhoto**: servicio de la empresa, imagen, orden.
- **PendingChange**: empresa, campos cambiados, estado de revisión.
- **RucRecord**: copia del padrón (RUC, razón social, estado, condición, ubigeo, dirección, fecha de carga).

## Success Criteria

### Measurable Outcomes

- **SC-001**: Un negocio completa su registro y lo envía a revisión en menos de 10 minutos desde el celular.
- **SC-002**: 0 empresas publicadas con RUC no activo o no habido al momento de su aprobación.
- **SC-003**: El admin revisa una empresa en menos de 2 minutos con todos los datos en una sola pantalla.
