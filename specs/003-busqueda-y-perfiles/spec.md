# Feature Specification: Búsqueda y perfiles públicos

**Feature Branch**: `003-busqueda-y-perfiles`
**Created**: 2026-12-23
**Status**: Draft

## User Scenarios & Testing

### User Story 1 - Buscar por categoría y ciudad (Priority: P1)

Una persona en Arequipa busca un contador.

**Why this priority**: es la puerta de entrada de todo cliente.

**Independent Test**: con empresas sembradas, buscar "Contadores" en Arequipa y abrir un perfil.

**Acceptance Scenarios**:

1. **Given** la portada, **When** el visitante elige ciudad y categoría o escribe un texto ("vidrio templado"), **Then** ve la lista de empresas publicadas que coinciden.
2. **Given** resultados, **When** aplica filtros de distrito o calificación mínima, **Then** la lista se ajusta sin recargar toda la página.
3. **Given** empresas premium en esa categoría y ciudad, **When** ve los resultados, **Then** primero aparece un bloque de hasta 3 empresas con la insignia "Destacada", separado del resto.

---

### User Story 2 - Orden por reputación (Priority: P1)

**Acceptance Scenarios**:

1. **Given** dos empresas sin destacado, **When** una tiene más contrataciones aceptadas, mejores reseñas y mejor puntaje, **Then** aparece más arriba.
2. **Given** una empresa con una sola reseña de 5 estrellas y otra con 40 de 4,6, **When** se ordenan, **Then** la segunda queda arriba (promedio ponderado por cantidad).

---

### User Story 3 - Ver el perfil de una empresa (Priority: P1)

**Acceptance Scenarios**:

1. **Given** un perfil publicado, **When** cualquiera lo abre, **Then** ve nombre, categorías, zonas, horario, servicios con fotos y precio desde, estrellas, cantidad de contrataciones aceptadas y reseñas por servicio.
2. **Given** un usuario con sesión verificada, **When** abre el perfil, **Then** ve los botones de WhatsApp, llamada y correo (spec 004).

---

### User Story 4 - Llegar desde Google (Priority: P2)

**Acceptance Scenarios**:

1. **Given** un perfil publicado, **When** Google lo rastrea, **Then** encuentra una URL legible (`/arequipa/contadores/nombre-empresa/`), título y descripción propios y datos estructurados de negocio local.
2. **Given** las empresas publicadas, **When** se genera el `sitemap.xml`, **Then** incluye todos sus perfiles y las páginas de categoría por ciudad.

### Edge Cases

- Búsqueda sin resultados: se sugieren categorías cercanas y la búsqueda sin filtros.
- Empresa suspendida o rechazada: su URL responde "No disponible" y sale del sitemap.
- Menos de 3 premium en una categoría: el bloque de destacadas muestra las que haya, o no aparece.
- Rotación del bloque destacado cuando hay más de 3 premium: [NEEDS CLARIFICATION: rotación aleatoria por visita o por reputación].

## Requirements

### Functional Requirements

- **FR-001**: El sistema DEBE permitir buscar por ciudad, categoría y texto libre sobre nombre, servicios y descripción.
- **FR-002**: El sistema DEBE filtrar por distrito y calificación mínima.
- **FR-003**: El sistema DEBE mostrar un bloque de hasta 3 empresas premium "Destacadas", separado del orden por reputación.
- **FR-004**: El sistema DEBE ordenar el resto por un puntaje que combina contrataciones aceptadas, promedio ponderado de estrellas y perfil completo.
- **FR-005**: El sistema DEBE mostrar los perfiles públicos sin sesión, sin botones de contacto.
- **FR-006**: El sistema DEBE renderizar portada, búsqueda y perfiles en el servidor, con URLs legibles, metadatos propios y datos estructurados.
- **FR-007**: El sistema DEBE publicar un `sitemap.xml` y un `robots.txt`.

### Key Entities

- **City / District**: nombre, slug, ubigeo.
- **Category**: nombre, slug, icono, orden, activa.
- **CompanyScore**: empresa, contrataciones aceptadas, promedio ponderado, completitud, puntaje final, fecha de cálculo.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Un visitante llega de la portada a un perfil en 3 toques o menos.
- **SC-002**: La búsqueda responde en menos de 500 ms con 5 000 empresas publicadas.
- **SC-003**: El 100% de los perfiles publicados está en el sitemap.
