# Feature Specification: Cuentas y acceso

**Feature Branch**: `001-cuentas-y-acceso`
**Created**: 2026-12-23
**Status**: Draft
**Fuente**: documento "Hallu: procesos de la plataforma" (decisiones del 19 y 23 de diciembre de 2026)

## User Scenarios & Testing

### User Story 1 - Crear cuenta con correo (Priority: P1)

Un cliente quiere contactar a una empresa y Hallu le pide una cuenta. Se registra con su correo y lo verifica.

**Why this priority**: sin cuenta no hay contacto, ni contratación, ni reseña.

**Independent Test**: registrar un usuario nuevo, recibir el correo, abrir el enlace y entrar.

**Acceptance Scenarios**:

1. **Given** un visitante sin cuenta, **When** completa nombre, correo, contraseña y acepta términos y privacidad, **Then** se crea la cuenta sin verificar y recibe un correo con enlace de verificación.
2. **Given** una cuenta sin verificar, **When** abre el enlace vigente, **Then** la cuenta queda verificada y con sesión iniciada.
3. **Given** una cuenta sin verificar, **When** intenta ingresar, **Then** Hallu le pide confirmar su correo con el enlace enviado (verificación obligatoria; ver research.md).

---

### User Story 2 - Entrar con Google (Priority: P1)

**Why this priority**: es la forma más rápida en el celular y reduce el abandono al pedir cuenta.

**Independent Test**: entrar con una cuenta de Google nueva y con una ya registrada por correo.

**Acceptance Scenarios**:

1. **Given** un visitante, **When** elige "Continuar con Google" por primera vez, **Then** se crea una cuenta verificada y se le pide aceptar términos y privacidad.
2. **Given** una cuenta creada con correo, **When** entra con Google con el mismo correo, **Then** entra a la misma cuenta, sin duplicarla.

---

### User Story 3 - Ver Hallu sin cuenta (Priority: P1)

**Why this priority**: Google solo indexa lo que se ve sin sesión.

**Independent Test**: navegar portada, búsqueda, perfil y reseñas sin sesión.

**Acceptance Scenarios**:

1. **Given** un visitante sin sesión, **When** abre un perfil de empresa, **Then** ve servicios, fotos y reseñas, pero no ve los botones de contacto; en su lugar ve "Inicia sesión para contactar".
2. **Given** un visitante que tocó "Inicia sesión para contactar", **When** termina de registrarse o entrar, **Then** vuelve a ese mismo perfil, con los botones visibles.

---

### User Story 4 - Elegir para qué usa Hallu (Priority: P2)

**Acceptance Scenarios**:

1. **Given** un usuario que entra por primera vez, **When** se le pregunta "¿Buscas servicios o tienes un negocio?" y elige negocio, **Then** pasa al registro de empresa (spec 002).
2. **Given** un usuario que eligió buscar servicios, **When** más adelante quiere registrar un negocio, **Then** puede hacerlo desde su menú con la misma cuenta.

---

### User Story 5 - Recuperar contraseña (Priority: P2)

**Acceptance Scenarios**:

1. **Given** un usuario con contraseña, **When** pide recuperarla, **Then** recibe un enlace de un solo uso con vencimiento.

### Edge Cases

- Correo ya registrado: el registro avisa sin revelar si la cuenta existe a quien no es su dueño (mensaje genérico) y ofrece recuperar contraseña.
- Enlace de verificación vencido: se ofrece reenviar.
- Nueva versión de términos: al entrar, el usuario debe aceptarla antes de seguir.
- Un usuario puede ser cliente y dueño de una o más empresas con la misma cuenta.

## Requirements

### Functional Requirements

- **FR-001**: El sistema DEBE permitir registro con nombre, correo, contraseña y celular opcional.
- **FR-002**: El sistema DEBE verificar el correo con un enlace de un solo uso antes de permitir contactar, solicitar contrataciones o reseñar.
- **FR-003**: El sistema DEBE permitir entrar con Google; esas cuentas quedan verificadas.
- **FR-004**: El sistema DEBE guardar la versión y la fecha de aceptación de términos y de la política de privacidad (Ley 29733).
- **FR-005**: El sistema DEBE mostrar sin sesión: portada, búsqueda, perfiles publicados y reseñas.
- **FR-006**: El sistema NO DEBE mostrar botones de contacto sin sesión iniciada y verificada.
- **FR-007**: El sistema DEBE manejar una sola cuenta por persona; los permisos salen de su relación con empresas (miembro, plan) y no de un tipo de cuenta.
- **FR-008**: El sistema DEBE aplicar los permisos en la API: usuario, dueño de empresa, dueño de empresa premium y admin.
- **FR-009**: El sistema DEBE permitir recuperar la contraseña por correo.
- **FR-010**: El sistema DEBE permitir cerrar sesión en todos los dispositivos.

### Key Entities

- **User**: nombre, correo único, celular opcional, correo verificado, versión y fecha de términos aceptados.
- **TermsVersion**: versión, texto, fecha de vigencia.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Un cliente crea su cuenta y vuelve al perfil que quería contactar en menos de 90 segundos.
- **SC-002**: 100% de los endpoints que escriben rechazan a usuarios sin el permiso correspondiente (pruebas por rol).
- **SC-003**: Los perfiles publicados aparecen en el `sitemap.xml` y se ven completos sin sesión.
