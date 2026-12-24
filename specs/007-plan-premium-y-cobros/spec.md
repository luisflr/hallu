# Feature Specification: Plan premium y cobros

**Feature Branch**: `007-plan-premium-y-cobros`
**Created**: 2026-12-23
**Status**: Draft

## User Scenarios & Testing

### User Story 1 - Suscribirse al premium (Priority: P1)

El dueño de un estudio contable publicado quiere aparecer como "Destacada".

**Why this priority**: es el único ingreso de Hallu.

**Independent Test**: con una empresa publicada y una tarjeta de prueba de Mercado Pago, suscribirse y ver encendidas las funciones premium.

**Acceptance Scenarios**:

1. **Given** una empresa publicada, **When** el dueño entra a "Mejorar mi plan", **Then** ve la comparación gratis vs premium y el precio que le toca.
2. **Given** la comparación, **When** paga con tarjeta en Mercado Pago, **Then** Hallu crea la suscripción mensual y, al recibir el aviso de cobro aprobado, activa el premium.
3. **Given** una empresa no publicada (borrador, en revisión, rechazada o suspendida), **When** intenta suscribirse, **Then** Hallu no lo permite.

---

### User Story 2 - Precio por antigüedad (Priority: P1)

**Acceptance Scenarios**:

1. **Given** una empresa que se suscribe, **When** paga sus 3 primeros meses, **Then** cada cobro es de S/ 29.
2. **Given** una suscripción que cumple 3 meses, **When** llega el cuarto cobro, **Then** es de S/ 39 hasta cumplir 12 meses.
3. **Given** una suscripción que cumple 12 meses, **When** llega el siguiente cobro, **Then** es de S/ 49.

---

### User Story 3 - Cobro rechazado (Priority: P1)

**Acceptance Scenarios**:

1. **Given** un cobro mensual rechazado, **When** Mercado Pago avisa, **Then** la suscripción pasa a "pago pendiente", el premium sigue activo y la empresa recibe un aviso para actualizar su tarjeta.
2. **Given** "pago pendiente", **When** un reintento de Mercado Pago cobra, **Then** vuelve a "activa".
3. **Given** "pago pendiente", **When** Mercado Pago pausa o cancela la suscripción, o pasan 7 días sin cobro, **Then** la empresa vuelve a gratuita: se apagan destacado, insignia, KPIs y CRM, y se ocultan los servicios y fotos que pasan el límite gratuito, sin borrarlos.

---

### User Story 4 - Cancelar (Priority: P2)

**Acceptance Scenarios**:

1. **Given** una suscripción activa, **When** el dueño cancela, **Then** Hallu cancela la suscripción en Mercado Pago y el premium sigue hasta el fin del mes pagado, sin devolución parcial.

---

### User Story 5 - Boleta por cobro (Priority: P2)

**Acceptance Scenarios**:

1. **Given** un cobro aprobado, **When** Hallu lo registra, **Then** emite una boleta electrónica y la empresa puede descargarla desde su panel.

### Edge Cases

- Avisos (webhooks) duplicados o fuera de orden: se procesan una sola vez y se valida su firma.
- La antigüedad se cuenta desde el primer cobro aprobado de la suscripción. Si la empresa cancela y vuelve, [NEEDS CLARIFICATION: ¿reinicia en S/ 29 o sigue con su antigüedad?].
- Suspensión por el admin: la suscripción se pausa en Mercado Pago y no se cobra.
- Solo tarjeta: no hay Yape ni transferencia.

## Requirements

### Functional Requirements

- **FR-001**: Solo las empresas publicadas DEBEN poder suscribirse.
- **FR-002**: El sistema DEBE cobrar mensual con tarjeta mediante suscripciones de Mercado Pago.
- **FR-003**: El sistema DEBE aplicar S/ 29 los meses 1 a 3, S/ 39 los meses 4 a 12 y S/ 49 desde el mes 13, cambiando el monto de la suscripción en Mercado Pago al cumplir 3 y 12 meses. [NEEDS CLARIFICATION: confirmar en la API de Mercado Pago cómo se cambia el monto de una suscripción activa].
- **FR-004**: El sistema DEBE activar el premium solo con un cobro aprobado confirmado por Mercado Pago.
- **FR-005**: El sistema DEBE manejar los estados: activa, pago pendiente, cancelada al fin del periodo, vencida y pausada por admin.
- **FR-006**: El sistema DEBE devolver la empresa a gratuita si Mercado Pago pausa o cancela la suscripción, o tras 7 días sin cobro en "pago pendiente".
- **FR-007**: El sistema DEBE emitir una boleta electrónica por cada cobro aprobado mediante un proveedor con API. [NEEDS CLARIFICATION: proveedor].
- **FR-008**: El premium del MVP DEBE incluir: destacado en búsqueda, insignia "Destacada", 5 servicios con 2 fotos cada uno, KPIs y CRM.
- **FR-009**: El sistema DEBE registrar cada aviso de Mercado Pago para auditoría.

### Key Entities

- **Plan**: nombre, precios por tramo de antigüedad, límites (servicios, fotos por servicio), funciones.
- **Subscription**: empresa, plan, estado, id en Mercado Pago, fecha del primer cobro, fin del periodo actual, monto actual, cancelar al fin del periodo.
- **Payment**: suscripción, monto, moneda PEN, estado, id en Mercado Pago, fecha, boleta.
- **Receipt**: pago, serie y número, archivo, estado de envío.
- **WebhookEvent**: proveedor, id del evento, tipo, firma válida, procesado, fecha.

## Success Criteria

### Measurable Outcomes

- **SC-001**: El premium se activa en menos de 1 minuto después del cobro aprobado.
- **SC-002**: 0 cobros procesados dos veces ante avisos duplicados.
- **SC-003**: El 100% de los cobros aprobados tiene su boleta en el panel.
