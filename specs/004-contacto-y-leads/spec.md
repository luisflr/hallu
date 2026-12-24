# Feature Specification: Contacto y registro de contactos (Leads)

**Feature Branch**: `004-contacto-y-leads`
**Created**: 2026-12-23
**Status**: Draft

## User Scenarios & Testing

### User Story 1 - Contactar por WhatsApp (Priority: P1)

Un cliente con cuenta toca "Escribir por WhatsApp" en el perfil de una vidriería.

**Why this priority**: el contacto es el valor que Hallu entrega a las empresas y la base de contrataciones y KPIs.

**Independent Test**: con sesión verificada, tocar WhatsApp y comprobar que se guarda el Lead y se abre WhatsApp con el mensaje armado.

**Acceptance Scenarios**:

1. **Given** un cliente con sesión verificada en un perfil publicado, **When** toca WhatsApp, **Then** Hallu guarda un Lead (empresa, canal, servicio si lo eligió, página de origen, cliente, fecha) y abre WhatsApp con "Hola, los encontré en Hallu. Quisiera cotizar …".
2. **Given** el mismo cliente, **When** toca llamar o correo, **Then** Hallu guarda un Lead con ese canal y abre el teléfono o el correo.

---

### User Story 2 - Ver "Mis contactos" (Priority: P1)

**Acceptance Scenarios**:

1. **Given** un cliente que contactó empresas, **When** abre "Mis contactos", **Then** ve cada empresa contactada, con fecha y canal, y desde ahí puede solicitar una contratación (spec 005).

---

### User Story 3 - La empresa ve sus contactos (Priority: P1)

**Acceptance Scenarios**:

1. **Given** una empresa gratuita, **When** abre su panel, **Then** ve la lista de contactos con cliente, canal y fecha, y el total del mes.
2. **Given** una empresa premium, **When** abre su panel, **Then** además ve los KPIs y el CRM (spec 008).

### Edge Cases

- Varios toques seguidos del mismo cliente a la misma empresa y canal: cuentan como un solo Lead si ocurren dentro de 24 horas (supuesto).
- Hallu sabe que el cliente tocó el botón, no si de verdad escribió o llamó.
- Una empresa no puede contactarse a sí misma ni crear Leads de su propio dueño.

## Requirements

### Functional Requirements

- **FR-001**: El sistema DEBE mostrar los botones WhatsApp, llamada y correo solo a usuarios con sesión y correo verificado.
- **FR-002**: Cada botón DEBE pasar por un endpoint de Hallu que registra el Lead y luego redirige al canal.
- **FR-003**: El sistema DEBE armar el mensaje de WhatsApp con el nombre de Hallu y el servicio elegido, si lo hay.
- **FR-004**: El sistema DEBE agrupar toques repetidos del mismo cliente, empresa y canal en 24 horas.
- **FR-005**: El sistema DEBE mostrar al cliente su lista "Mis contactos" y a la empresa la lista de sus Leads.
- **FR-006**: El sistema DEBE excluir los toques del propio dueño de la empresa.

### Key Entities

- **Lead**: empresa, cliente, servicio (opcional), canal (whatsapp, llamada, correo), origen (perfil, búsqueda, destacado), estado CRM (nuevo, cotizado, contratado, perdido; spec 008), notas, fecha.

## Success Criteria

### Measurable Outcomes

- **SC-001**: El 100% de los toques de contacto con sesión queda registrado como Lead.
- **SC-002**: El paso por Hallu antes de abrir WhatsApp tarda menos de 300 ms.
