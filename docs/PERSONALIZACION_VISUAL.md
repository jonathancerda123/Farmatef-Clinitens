# Personalización visual — CliniTENS

2026-10-08. Identidad de [spec 003](../specs/003-redisenio-integral/spec.md), actualizada técnicamente en [004](../specs/004-actualizacion-dependencias/spec.md) a **Tailwind 4.3.3**. El rediseño conserva los contratos de la spec 002. La fuente usa @import y @source explícitos; config JS cargado por @config mantiene colores/plugins.

## Identidad y fuentes

La [identidad 027](../specs/027-identidad-por-area/spec.md) usa azul profundo como base compartida, verde jade en FarmaTEF y azul intenso en CliniTENS. La navegación y el acceso usan la base compartida. Las tarjetas de inicio, acciones, iconos y selecciones identifican cada área. Los fondos son claros y el texto principal oscuro.

La fuente de identidad es [tokens.css](../static/css/tokens.css): valores RGB separados por espacios, consumidos como `rgb(var(--color-primary))`. Los títulos usan Trebuchet MS y el cuerpo Segoe UI, con alternativas locales. No hay fuentes o fotografías remotas.

| Token | Valor | Uso |
|---|---|---|
| color-canvas | #F5F7FB | Fondo de trabajo |
| color-surface | #FFFFFF | Formularios y datos |
| color-ink | #212E42 | Texto principal |
| color-muted | #536379 | Instrucciones y texto secundario |
| color-navigation | #243B64 | Barra lateral y acceso, compartido |
| color-primary | #243B64 | Acción principal fuera de las áreas |
| color-primary-hover | #192B4B | Acción al pasar el puntero |
| color-primary-soft | #EBF1FA | Fondo de apoyo compartido |
| color-navigation-focus | #A9CBFF | Foco sobre navegación oscura |

El body recibe `data-area="farmatef"` o `data-area="clinitens"` según la ruta resuelta en la plantilla base. Los mismos atributos se usan en las dos tarjetas del inicio. Los tokens de cada ámbito cambian la escala `brand` completa y el foco, mientras `color-navigation` conserva la base compartida.

| Área | Acción principal | Hover | Fondo suave |
|---|---|---|---|
| FarmaTEF | #008568 | #006952 | #F5FFFA |
| CliniTENS | #2563C5 | #1B4FA0 | #EDF4FF |

La ficha, el panel docente y los simuladores pertenecen a CliniTENS. Inicio, cuentas y acceso usan los tokens base. El texto blanco se usa en fondos oscuros y botones con contraste comprobado.

Conservar rojo para errores, advertencias importantes, emergencias y acciones destructivas, acompañado de texto. Los avisos preventivos pueden usar ámbar y las confirmaciones mantienen verde. Las tonalidades `brand-50` a `brand-950` de [tailwind.config.js](../theme/static_src/tailwind.config.js) consumen los tokens centrales por área. Radio, fuentes y ancho de barra lateral se definen en tokens.

## Archivos y componentes

| Archivo | Responsabilidad |
|---|---|
| templates/components/Layout/base.html | Recursos, idioma, viewport, favicon y scripts comunes |
| templates/components/Layout/app_shell.html | Marca, navegación, encabezado, perfil, contenido y mensajes |
| base_extendido.html / base_pages.html | Compatibilidad de páginas y formularios existentes |
| pages/clinitens/docente/base_docente.html | Navegación docente; bloque docente_content |
| pages/clinitens/ficha/base_estudiante.html | Contexto estudiantil; bloque ficha_content |
| account/Layout/base_simple.html | Acceso y recuperación sin sesión |
| account/Layout/base_account.html | Gestión de acceso dentro del espacio común |
| templates/components/design/ | Marca, iconos, enlaces activos, campos y errores generales |
| theme/static_src/src/styles.css | Componentes, adaptación, controles y movimiento reducido |
| static/css/styles.css / mensajes.css | Compatibilidad existente y avisos acotados |
| static/js/design-system.js | Menús nativos/Escape, asociaciones de campos y tablas dinámicas |

Las páginas generales mantienen `content_main`; formularios `content_pages`; docente `docente_content`; ficha `ficha_content`. Definir `page_title` para el único H1 del encabezado y H2/H3 para subsecciones. Mantener `head_title` descriptivo. La revisión de ficha conserva su base dinámica.

Usar `btn-primary`, `btn-secondary`, `btn-danger`, `form-sheet`, `ui-field`, `error-summary`, `field-errors`, `metric-strip`, `evaluation-summary` y `section-navigation` cuando correspondan. Un formulario puede incluir `components/design/field.html` con un BoundField y `form_errors.html` para errores generales. No agregar un contenedor decorativo por cada dato.

Usar `btn-primary` en los controles «Volver a…» y «Volver al…» para que hereden el acento del área actual.

La portada de FarmaTEF usa presentación acotada, alertas en filas y accesos `farmatef-tool` con toda la superficie enlazada. Su altura responde al contenido. Mantener la tipografía, tokens, radios y foco compartidos, con dos columnas de herramientas en escritorio (cuadrícula 2×2 para las cuatro herramientas docentes) y una en móvil. Los títulos, descripciones e iconos tienen mayor tamaño y las tarjetas una altura mínima de 9rem. [Especificación 028](../specs/028-portada-farmatef/spec.md).

## Contratos de interacción

La consulta de sala (039) coloca plano y frontal ampliado en dos columnas superiores; el contenido del compartimento queda bajo el frontal. El SVG ocupa el ancho disponible hasta 680px sin el anterior límite de altura de 360px y tiene superficie propia. Hasta 800px se apilan con plano compacto. Al desbloquear, la corrección posterior solicitada recupera plano a izquierda y configuración a derecha, con frontal en la siguiente fila; al bloquear se oculta el editor y el frontal vuelve junto al plano. La consulta estudiantil mantiene su selector antes del plano. Versionar el CSS específico al cambiar disposición para evitar caché antigua. Contratos de permisos/CAS permanecen en servidor.

La zona Entrada (SAL-08 de 036) usa el acento del área con borde discontinuo y rótulo legible en el plano; el texto se mantiene dentro del borde visible incluso al girarla junto a una pared. Se configura desde «Añadir mobiliario o entrada». Su selección ofrece propiedades espaciales al docente y referencia al alumno; no presenta altura/filas/columnas ni frontal 3D.

La sala de farmacia (036) reemplaza los gráficos de envases de 033. `static/css/sala-farmacia.css`, `static/js/sala-farmacia.js` y `sala-modelo.js` se cargan solo en esa vista. El fondo, texto, superficies, jade y foco proceden de tokens compartidos; los tonos estructurales del mueble distinguen fondo y módulos frontales. Anatomy se distribuye localmente en `static/vendor/anatomy/` con su licencia. Los módulos usan extensión `.js`: Windows servía `.mjs` como texto plano e impedía su carga. Sin Three.js, WebGL ni red externa.

Conservar plano 2D con frente marcado, configuración docente plegable, vista frontal de un único mueble activo y selección directa del compartimento; medicamentos como lista, sin envases. Cero muestra «Sin stock» manteniendo ubicación; ausencia de asignación muestra «Ubicación pendiente». Los tiradores admiten clic/arrastre/flechas, movimiento reducido y animación finita; el fondo oculto retira enlaces además de `inert`/`aria-hidden`. La tabla inferior ofrece consulta sin JS. No añadir botones numerados bajo el mueble, ni reserva/descuento de existencias en el localizador.

Conservar URLs, `name`, `method`, CSRF, archivos multipart, campos ocultos, versiones, filtros y paginación. No cambiar consultas ni validaciones para resolver una diferencia visual. Usar `request.user` al comprobar navegación dentro de listas de usuarios. La autorización real permanece en servidor.

Asociar labels con controles en el HTML. El script común completa asociaciones de campos clínicos dinámicos y errores identificados; no reemplaza validación. En tablas usar `th scope="col"` y un contenedor desplazable con nombre y `tabindex="0"`. Añadir texto accesible a botones de icono y estados seleccionados.

El menú usa `details/summary`: abierto en escritorio desde 1024 px, compacto por debajo, Escape cierra y devuelve el foco al control. El perfil usa el mismo patrón; desactivar cuenta mantiene confirmación mediante `dialog` nativo. No añadir roles de menú sin implementar todo su patrón.

La ficha mantiene sus 13 secciones, guardado explícito, envío completo/No aplica y bloqueo por estado. La rúbrica distingue puntaje calculado, borrador y publicación. CKEditor usa la traducción española ya instalada. No incorporar dependencias para efectos visuales.

## Construcción y comprobación

Editar la fuente CSS y ejecutar `npm.cmd run build` en `theme/static_src/`, con npm ci previo cuando cambie el lock. El resultado es `theme/static/css/dist/styles.css`; no editar ese archivo a mano. Los tokens se sirven por separado y también deben estar disponibles en los estáticos. CLI separado @tailwindcss/cli; fuentes HTML/Python/JS explícitas, excluyendo entornos/datos. El build comprueba utilidades y conserva el CSS anterior si falla o no puede leer las fuentes. OBS-024 quedó resuelta en lock del tema; [inventario](INVENTARIO_DEPENDENCIAS.md) distingue el aviso del editor incorporado.

Tailwind 4 requiere Chrome 111+, Safari 16.4+ o Firefox 128+. En clases de nuevas páginas usar shrink-0, colores con opacidad mediante slash y outline-hidden cuando corresponda a la compatibilidad anterior; no recuperar las utilidades eliminadas de v3. El SVG del perfil mantiene giro de 180°/180 ms y respeta movimiento reducido.

Verificar 1280–1440 px, 768 px y 390 px: formularios fluidos, navegación operable y desplazamiento limitado a tablas/secciones, sin scroll horizontal del documento. Revisar teclado, Escape, foco, errores con valores preservados y contraste después de cualquier cambio de paleta. Respetar `prefers-reduced-motion` y el zoom del navegador.

Usar `core.test_settings` y fixtures aisladas según [entorno](ENTORNO_Y_VERIFICACION.md); no cargar `.env`, la base ni medios recibidos. Registrar evidencia y límites en la validación de la spec pertinente. La evidencia de 003 está en [validation.md](../specs/003-redisenio-integral/validation.md).

## Compatibilidad y recuperación

003 no añade modelos, migraciones, endpoints ni paquetes. Para revertir, revisar y restaurar únicamente los cambios de presentación de 003 respecto a f6e60fc y recompilar; conservar cambios posteriores y las correcciones funcionales de 002. No requiere restaurar SQLite/media. Un despliegue futuro requiere autorización y su proceso de estáticos habitual.

## Logos por área — 042

Los originales PNG aportados se distribuyen localmente como static/img/clinitens-mark.png y farmatef-mark.png. Se preservan colores, proporciones y transparencia. El símbolo rojo genérico se trazó a SVG en static/img/inacap-mark.svg desde la imagen aportada, con color aproximado. Marca y favicon siguen el mismo ámbito data-area que los tokens. Páginas generales y acceso usan INACAP; área clínica usa CliniTENS; farmacia usa FarmaTEF. Los PDF de ficha clínica y dispensación incorporan su logo correspondiente.
