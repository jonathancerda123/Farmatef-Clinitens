# Especificaciones SDD — CliniTENS

052 — [Ubicación del inventario en 3D](052-inventario-ubicacion/spec.md). Columna con ubicación y acceso contextual en nueva pestaña; mueble y compartimento seleccionados.

058 — [Búsqueda de inventario por código de barras](058-busqueda-inventario-codigo-barras/spec.md). Campo sin texto de ejemplo, validado en la demo integrada 8051 y Jonathan.

056 — [Identidad compartida Aula Salud](056-marca-aula-salud/spec.md). Marca y favicon genéricos, acceso compartido y validación local.

055 — [Tres accesos en Centro de Apoyo Diagnóstico](055-accesos-integrados-cad/spec.md). Verificado con casos ficticios; aceptación humana pendiente.

053 — [Incorporación de DOMPurify 3.5.1](053-dompurify-351/spec.md). Distribución versionada, verificación en laboratorio y actualización de A12.

052 — [Laboratorio académico Docker y PostgreSQL](052-laboratorio-docker-postgres/spec.md). Ejecutado en Ubuntu con Docker y PostgreSQL. Evidencia de stock, carga, conectividad y restauración en la [validación](052-laboratorio-docker-postgres/validation.md). Metas del piloto pendientes de acuerdo y ejecución.

051 — [Taller clínico, pauta y acceso de Ficha](051-taller-clinico-victoria/spec.md). Vista previa 8051 con copia ficticia y migración aditiva 0008.


050 — [Práctica clínica a partir de la revisión de Victoria](050-practica-clinica-victoria/spec.md). Laboratorio, Apoyo Diagnóstico y cierre de Ficha Clínica, verificados en la demo.


049 — [Impresión de Enfermería y cierre flexible de Urgencia](049-impresion-rae-cierre-dau/spec.md). Ambos recorridos disponibles en 8025.


048 — [Registro rápido de Enfermería](048-registro-rapido-enfermeria/spec.md). Cierre flexible y seguimiento docente con vista previa en 8048. Aceptación docente pendiente.


047 — [Paleta común de CliniTENS](047-paleta-clinitens/spec.md). Ficha y módulos clínicos alineados a los tokens compartidos. [Validación](047-paleta-clinitens/validation.md).


046 — [Presentación de movimientos](046-movimientos-presentacion/spec.md). Formularios alineados y adaptables, nueve regresiones correctas y revisión visual.

045 — [Barra de acciones del inventario](045-barra-inventario/spec.md). Acciones alineadas, registro principal y adaptación móvil revisados visualmente.

044 — [Métricas ficticias](044-metricas-ficticias/spec.md). Cargados 44 movimientos simulados de valita con respaldo, ensayo e idempotencia verificados.

043 — [Métricas de medicamentos](043-dashboard-medicamentos/spec.md). Dashboard de cantidades, ranking y medicamentos sin salidas, con alcance docente.

042 — [Logos por área](042-logos-identidad/spec.md). Cápsula integrada en FarmaTEF y boleta aprobada. CliniTENS e INACAP incorporados.

041 — [Comprobante tipo ticket](041-comprobante-ticket/spec.md). PDF de 80 mm, muestra revisada y once pruebas correctas.

040 — [Plano de farmacia en 2D y 3D](040-plano-isometrico/spec.md). Perspectiva isométrica con Anatomy bajo demanda y selección compartida con el plano.

039 — [Consulta de sala accesible](039-sala-consulta-accesible/spec.md). Correcciones explícitamente solicitadas 2026-12-09, implementadas: editor oculto al bloquear y frontal junto al plano arriba. 27 regresiones/build/navegador con fixture correctos; aceptación docente pendiente.

038 — [Inventario de demostración APS](038-inventario-demostracion-aps/spec.md). Reemplazo local autorizado explícitamente y aplicado el 2026-12-09: 363 presentaciones del PDF con precios, lotes/stock ficticios y ubicaciones en estantes deslizantes de valita; respaldo/ensayo verificados. Revisión visual tras login y aceptación docente pendientes. 037 fue activada localmente el 2026-12-09; el aviso siguiente de migración pendiente conserva el estado histórico.

037 — [Candado del plano, precios y movimientos](037-control-plano-precios-movimientos/spec.md). Implementación local autorizada el 2026-11-26; pruebas automáticas correctas, revisión visual pendiente por conexión local. Migración 0013 ensayada solo con datos ficticios; 0012/0013 pendientes en base habitual.

## Índice real

| Número | Alcance | Ruta | Estado | Código autorizado |
|---|---|---|---|---|
| 001 | Escaneo, línea base y adaptación documental | [001-linea-base-clinitens](001-linea-base-clinitens/spec.md) | Escaneo histórico 2026-10-07 | No |
| 002 | Correcciones OBS-001 a OBS-023 | [002-correcciones-observaciones](002-correcciones-observaciones/spec.md) | Implementada/verificada; revisión humana pendiente | Sí, 2026-10-08 |
| 003 | Rediseño integral y coherencia visual | [003-redisenio-integral](003-redisenio-integral/spec.md) | Implementada/verificada; revisión humana pendiente | Sí, 2026-10-08 |
| 004 | Actualización de dependencias y revisión preproducción | [004-actualizacion-dependencias](004-actualizacion-dependencias/spec.md) | Implementada/verificada; pendientes operativos documentados | Sí, 2026-10-08 |
| 005 | MVP FarmaTEF y preparación del Informe 2 | [005-farmatef-mvp-informe2](005-farmatef-mvp-informe2/spec.md) | Borrador de trabajo; alcance en desarrollo | Sí, solicitud explícita del equipo 2026-10-17; aceptación académica pendiente |
| 006 | Compatibilidad de modales con Tailwind 4, transversal | [006-modales-tailwind4](006-modales-tailwind4/spec.md) | Implementada localmente; pruebas/build/navegador con límites; zoom/movimiento reducido y aceptación pendientes | Sí, después de revisión: «ya revisé, puedes implementar», 2026-10-21 |
| 007 | Actualización de arsenal APS 2024–2026 | [007-arsenal-aps-2024-2026](007-arsenal-aps-2024-2026/spec.md) | Implementación y carga local autorizadas; revisión pendiente | Sí, confirmación de la usuaria |
| 008 | Recetas y dispensación simulada | [008-recetas-dispensacion](008-recetas-dispensacion/spec.md) | Implementación local | Sí, solicitud explícita de la usuaria |
| 009 | Historial y entrega parcial de recetas | [009-historial-entrega-parcial](009-historial-entrega-parcial/spec.md) | Implementación local | Sí, solicitud explícita de la usuaria |
| 010 | Práctica estudiantil de validación y dispensación | [010-practica-estudiantil-recetas](010-practica-estudiantil-recetas/spec.md) | Implementada localmente; checks básicos; navegador y aceptación pendientes | Sí, «me gusta, hazlo», 2026-11-04 |
| 011 | Eliminar recetas sin actividad desde el historial | [011-eliminar-recetas-sin-actividad](011-eliminar-recetas-sin-actividad/spec.md) | Implementación local; revisión navegador pendiente | Sí, petición explícita, 2026-11-04 |
| 012 | Docentes colaboradores para recetas FarmaTEF | [012-docentes-colaboradores-farmatef](012-docentes-colaboradores-farmatef/spec.md) | Implementado localmente; migración aplicada con respaldo; revisión funcional pendiente | Sí, «sí», 2026-11-04 |
| 013 | Etiquetado de lotes con impresión en milímetros | [013-etiquetado-farmatef](013-etiquetado-farmatef/spec.md) | Implementación local; revisión de impresión física pendiente | Sí, solicitud explícita, 2026-11-04 |
| 014 | Simuladores educativos DAU, laboratorio clínico y Kardex | [014-simuladores-clinicos](014-simuladores-clinicos/spec.md) | Implementación local; checks básicos correctos; validación funcional y revisión académica pendientes | Sí, petición explícita de módulos; datos y flujos solo ficticios |
| 015 | DAU con identificación simulada, signos, procedimientos, cierre e historial | [015-dau-flujo-visual](015-dau-flujo-visual/spec.md) | Implementado localmente; migración solo en memoria; aplicar en base local tras respaldo y revisar en navegador | Sí, petición explícita de ajustar DAU a las referencias visuales; solo datos ficticios |
| 016 | Preparación docente y recorridos diferenciados para DAU, laboratorio y Kardex | [016-modulos-clinicos-separados](016-modulos-clinicos-separados/spec.md) | Implementado localmente; checks, rutas y plantillas correctos; revisión de navegador/permisos pendiente | Sí, petición explícita de distinguir las tres funcionalidades, 2026-11-04 |
| 017 | Flujos DAU, laboratorio tubo a tubo y Centro de Apoyo Diagnóstico | [017-flujos-dau-laboratorio-cad](017-flujos-dau-laboratorio-cad/spec.md) | Implementada localmente; migración 0005 aplicada solo en memoria; navegador/impresión y aceptación pendientes | Sí, petición explícita de diferenciar DAU, laboratorio y sustituir Kardex por CAD, 2026-11-05 |
| 018 | Flujo de solicitud de laboratorio por pasos | [018-flujo-laboratorio-por-pasos](018-flujo-laboratorio-por-pasos/spec.md) | Implementación local; checks/rutas/plantillas correctos; 0006 aplicada a base local con respaldo; navegador y aceptación pendientes | Sí, petición explícita de adaptar laboratorio a referencias, 2026-11-05 |
| 019 | Siete apartados del área clínica y primera versión RAE | [019-apartados-area-clinica](019-apartados-area-clinica/spec.md) | Implementada en `jonathan`; 61 Django/4 JS, build, matriz de accesos y navegador con puente ficticio; 0007 solo en pruebas; aceptación pendiente | Sí, petición del 2026-11-09 y confirmación de RAE con paciente SIM, cuidados, observaciones, borrador/cierre e historial |

La 001 describe la petición documental y el comportamiento observado, sin aprobar retrospectivamente reglas de negocio. Hallazgos en [observaciones](../docs/OBSERVACIONES_PROYECTO.md) e [informe preproducción](../docs/VALIDACION_PREPRODUCCION.md). 005 conserva su alcance y autorización; 007–013 amplían FarmaTEF conforme a solicitudes posteriores. La spec 018 extiende el laboratorio de la 017 con un flujo de emisión e historial por estudiante.

## Organización

020: [Preparación clínica guiada por caso](020-preparacion-clinica-guiada/spec.md), implementada localmente por reporte de usabilidad del 2026-11-09; cinco regresiones nuevas, recorrido navegador y aceptación humana pendiente. Sin migraciones nuevas.

Cada alcance concreto contiene spec.md, plan.md, tasks.md y validation.md. Una spec puede afectar varias apps o ampliar una existente. Las plantillas de [_templates](_templates/spec.md) están adaptadas a CliniTENS, pero sus campos `<...>` deben completarse; no son requisitos aprobados.

Identificadores RF-NNN-XX y T-NNN-XX permanecen estables. Requisitos → archivos/tareas → evidencia se relacionan en [TRAZABILIDAD](../docs/TRAZABILIDAD.md). La spec 017 extiende el recorrido de la 016 y sustituye la presentación funcional de Kardex por CAD, preservando su historia almacenada. La 018 añade solicitudes de laboratorio inmutables y con historial propio.

Flujo: documento → revisión → autorización explícita de tareas de código → implementación → verificación → aceptación humana. Para una petición solo documental no se inicia implementación. Un checklist terminado no sustituye la aceptación del usuario ni permite desplegar.

021 — [Datos originales y acceso local](021-base-original-acceso-local/spec.md): restauración respaldada local y cuentas de prueba autorizadas el 2026-11-10; 0007 aplicada solo al destino de trabajo y al ensayo, fuente intacta. Validación en su paquete; no commit/push automático.

022 — [Inicio por áreas y buscador de medicamentos](022-inicio-selector-medicamentos/spec.md): implementado localmente en jonathan por solicitud del 2026-11-10 y elección de buscador integrado; 70 Django/build/navegador, aceptación pendiente. Sin migraciones/commit/push.

023 — [Práctica de farmacia con inventario docente](023-practica-farmacia/spec.md): búsqueda de receta y producto/lote, descuento del lote elegido, evaluación de falta de stock y etiqueta estudiantil. Verificación aislada completada, prueba de usuario pendiente.

024 — [Comprobante, escaneo y reintento de FarmaTEF](024-cierre-dispensacion-farmatef/spec.md): comprobante PDF, datos ficticios en etiqueta, búsqueda por código de barras y dos intentos. Validado con datos ficticios. Actualización de la base habitual y prueba de usuario pendientes.

025 — [Alertas, registro y etiquetas de FarmaTEF](025-retroalimentacion-farmatef/spec.md). Implementación local en `jonathan`. Cambios de plataforma verificados con datos ficticios. Laboratorio PostgreSQL y notebook preparados para ejecución con los insumos correspondientes.

Los paquetes 026–028 se numeraron independientemente en las dos ramas. Se conservan las rutas e identificadores originales de cada alcance.

026 — Paleta única anterior, revertida por solicitud de la usuaria. Su documentación y reversión permanecen en la historia de Git.

027 — [Identidad por área](027-identidad-por-area/spec.md). Base azul profundo, FarmaTEF jade y CliniTENS azul intenso. Implementación en `valentina`, versión visual aprobada por la usuaria para commit y push.

028 — [Portada de FarmaTEF](028-portada-farmatef/spec.md). Presentación compacta, alertas en la columna superior derecha y accesos completos a herramientas. Pruebas, build y revisión visual en Edge con datos ficticios correctos. Versión visual aprobada por la usuaria para commit y push.

026 — [Número de lote en mayúsculas](026-lotes-mayusculas/spec.md). Validación del alta y del duplicado por medicamento en FarmaTEF y Django admin. Verificado en memoria.

027 — [Arsenal APS en la demo FarmaTEF](027-arsenal-inventario-demo/spec.md). Carga local verificada con respaldo, conciliación y revisión del inventario.

028 — [Inventario y prácticas APS en la demo 8025](028-demo-aps-operativa/spec.md). Stock simulado, cinco recetas y cinco escenarios clínicos cargados y verificados con respaldo.

029 — [Tres avances de ficha simulada en la demo 8025](029-fichas-simuladas-progreso/spec.md). Fichas con 13/13, 6/13 y 3/13 secciones, verificadas en revisión y seguimiento con respaldo.

030 — [Diseño compartido para Registro de Atención de Urgencia](030-dau-diseno-compartido/spec.md). Entrada, registro e historial adaptados a la interfaz CliniTENS y verificados en Chrome.

031 — [Entrada de Urgencia con el patrón de Enfermería](031-dau-entrada-enfermeria/spec.md). Buscador centrado y tarjetas verificados en la demo 8025.

032 — [Ancho de los módulos clínicos docentes](032-ancho-modulos-clinicos-docentes/spec.md). DAU, Enfermería, Laboratorio y Apoyo Diagnóstico alineados con Estudiantes en la demo 8025.

033 — [Vitrina estudiantil de farmacia](033-vitrina-farmacia/spec.md). Consulta opcional del inventario autorizado, cuatro muebles en parejas, stock vigente y acceso tras dispensar. Implementación local autorizada el 2026-11-19; pruebas y revisión de navegador con datos ficticios correctas, aceptación final pendiente.

034 — [Áreas docentes](034-areas-docentes/spec.md). Farmacia, Enfermería y Ambos; edición administrativa, navegación y autorización en servidor. 17 regresiones nuevas correctas y revisión visual con datos ficticios. Migración de docentes anteriores a Ambos ensayada en memoria y aplicada a la base local con respaldo y autorización explícita; aceptación final pendiente.

035 — [Demo gratuita en Render](035-demo-render-gratuita/spec.md). Reanudada el 16/12; preparación actualizada a 817a5f0 en codex/pruebas-render. Diez regresiones Render, 156 Django correctas/una omitida, 17 JS y build Node 22 correctos. Guía en deploy/render; publicación Git y recursos Free pendientes, sin gasto ni datos originales transferidos.

036 — [Sala de farmacia y localización después de dispensar](036-sala-farmacia/spec.md). Reemplaza 033 con configuración docente y localizador estudiantil conectado al inventario. 128 Django (una omitida), nueve JS, build y navegador ficticio verificados. Migración 0011 aplicada a la base local con respaldo/autorización; configuración de sala y aceptación docente pendientes. 035-demo-render-gratuita conserva su identificador.

053 — [Edición de medicamentos](053-edicion-inventario/spec.md). Acción por fila e historial con valores anteriores y nuevos.

054 — [Recetas PDF](054-receta-pdf/spec.md). Receta de Clínica FarmaTEF con variantes documentales para la práctica.

055 — [Inventario común de farmacia y prácticas por código](055-inventario-compartido/spec.md). Catálogo compartido, acceso temporal con matrícula, movimientos y ediciones auditados. Migración 0016 ensayada en memoria y aplicada a 8021 con respaldo. 164 pruebas de las apps, una omitida. Validación detallada en [055](055-inventario-compartido/validation.md).

056 — [Presentación del laboratorio clínico](056-laboratorio-presentacion/spec.md). Selector de exámenes y orden PDF de CliniTENS comprobados mediante una práctica ficticia en Brave.

057 — [Códigos breves](057-codigos-breves/spec.md). Códigos de actividad, taller e inventario de ocho caracteres, con compatibilidad de códigos anteriores.

060 — [Acciones de eliminación](060-eliminaciones-gestion/spec.md). Retiro auditado de medicamentos, borradores, fichas sin evaluar, cuentas inactivas, códigos y casos sin actividad. Validación aislada de permisos y conservación del historial.

037 — [Diagramas de producción del Informe 2](037-diagramas-produccion-informe2/spec.md). Revisión documental de arquitectura y comunicaciones AWS. Editables y exportaciones revisados; confirmación docente pendiente.

Las dos especificaciones 037 se numeraron en paralelo. Se conservan sus identificadores y rutas: candado, precios y movimientos en FarmaTEF, y diagramas de producción del Informe 2. Los números 052–056 también se asignaron en paralelo en las dos ramas; se conservan las rutas y alcances de ambas.

054 — [Retorno uniforme al área clínica](054-retorno-area-clinica/spec.md). Implementado en las entradas solicitadas; validado con datos ficticios, aceptación del usuario pendiente.

062 — [Búsqueda y filtros de usuarios](062-filtros-usuarios/spec.md). Perfil, área docente y texto combinables; conservación de paginación/estado y diseño compartido. Implementación autorizada por solicitud; ver validación.

063 — [Retirar leyenda repetida del inventario](063-leyenda-inventario/spec.md).

064 — [Carreras, secciones y responsables](064-carreras-y-responsables/spec.md).

065 — [Colaboración de casos clínicos](065-colaboracion-casos/spec.md).

066 — [Accesos del área clínica sin duplicación](066-accesos-area-clinica/spec.md).

067 — [Permisos de alumnos por carrera](067-permisos-alumnos-carrera/spec.md).

068 — [Plano común de farmacia](068-plano-comun-farmacia/spec.md).

069 — [Inventario coherente en sala docente](069-inventario-sala-docente/spec.md).

070 — [Filtros de consulta en sala](070-filtros-consulta-sala/spec.md).
