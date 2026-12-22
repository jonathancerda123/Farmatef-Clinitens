# Trazabilidad de requisitos, tareas y pruebas

RF-058-01/02 → búsqueda por código de barras en el filtro de inventario y campo sin texto de ejemplo. Regresiones y Chrome 8051 correctos. [Validación](../specs/058-busqueda-inventario-codigo-barras/validation.md).

RF-056-01/02 → marca y favicon genéricos, texto y título de acceso compartidos. Comprobaciones HTTP y revisión de Inicio en 8051 correctas; cotejo del original y revisión visual restante pendientes. [Validación](../specs/056-marca-aula-salud/validation.md).

RF-055-01/02 → tres accesos en las tarjetas CAD, búsqueda diagnóstica y navegación/permiso existentes conservados. [Validación](../specs/055-accesos-integrados-cad/validation.md).

RF-054-01/02 → componente compartido de retorno en las entradas de Ficha, DAU y RAE; navegación por perfil y permisos existentes preservados. [Validación](../specs/054-retorno-area-clinica/validation.md).

RF-051-01/02/03/04 → acceso temporal por caso, normalización SIM, pauta de Laboratorio y cierre de caso/editor en Ficha Clínica. [Pruebas y alcance](../specs/051-taller-clinico-victoria/validation.md).


RF-050-01/02/03/04/05 → entrada clínica por paciente SIM con matrícula, selección y emisión de laboratorio, consulta diagnóstica y guardado de ficha condicionado a código activo. [Validación](../specs/050-practica-clinica-victoria/validation.md).


RF-049-01/02 → vista imprimible RAE con permisos de consulta y DAU que acepta un cierre parcial con contenido, bloqueando escrituras después de finalizar. [Verificación de permisos y navegador](../specs/049-impresion-rae-cierre-dau/validation.md).


RF-048-01/02/03 → búsqueda SIM y cierre flexible RAE, listado paginado docente y detalle de solo lectura con propiedad del curso. [Validación y permisos](../specs/048-registro-rapido-enfermeria/validation.md).


RF-047-01/02/03 → plantilla compartida de Ficha, Apoyo diagnóstico, estilos de simulación y control de escala con tokens existentes. [Pruebas en Chrome y regresión automática](../specs/047-paleta-clinitens/validation.md).


## Consulta de sala accesible — 039

Corrección posterior RF-039-01/02: consulta con frontal ampliado, contenido debajo y editor oculto; edición recupera plano/editor lado a lado y frontal en fila siguiente. CSS específico versionado 039-2. Validación posterior: 27 regresiones/build correctos; navegador fixture a 1440/1920/390, SVG 680×620.86px en escritorio amplio y controles laterales confirmados. Preferencia posterior sustituye ubicación siempre inferior del editor descrita inicialmente.

RF-039-01 → hidden del editor desde plantilla según candado, reaparición al desbloquear probada en navegador. RF-039-02 → frontal dentro de sala-layout, configuración después y consulta móvil compacta en sala-farmacia.css. RF-039-03 → servicios/permisos sin cambios; 27 regresiones sala/control inventario correctas, consulta estudiantil confirmada. RF-039-04 → navegador con fixture, Enter selecciona mueble/compartimento; 1440/768/390 revisados sin desborde horizontal. [Evidencia](../specs/039-sala-consulta-accesible/validation.md). Revisión docente y accesibilidad completa pendientes.

## Inventario APS de demostración — 038

RF-038-01 → JSON existente cotejado con las 363 filas completas del PDF entregado. RF-038-02/03 → work/catalogo038_actualizar.py reutiliza registrar_alta/asignar_ubicacion con validación de modelos; 363 precios/lotes SIM/ubicaciones comprobados. RF-038-04/05 → estado legado exacto, ausencia de historia, eliminación acotada/transacción, respaldo privado verificado y ensayo con resultado idéntico al real. [Validación](../specs/038-inventario-demostracion-aps/validation.md). Actualización local autorizada explícitamente el 2026-12-09. Rutas probadas en copia; navegador pendiente de login para revisión visual, aceptación docente pendiente.

## Propuesta FarmaTEF — 037

Activación local autorizada el 2026-12-09: 0012 ya aplicada; respaldo/ensayo/0013 verificados por `work/control037_migracion_local.py`. RF-037-01/02: configuración de sala abre en navegador autenticado sin error de columna; no se alternó candado ni modificó stock. Evidencia y límites en validación 037; aceptación funcional docente pendiente.

RF-037-01/02 → candado persistente y CAS de sala; RF-037-03/04 → precio y filtro por clasificación; RF-037-05/06/07 → movimientos, altas, ajustes, consumos y protección admin. Implementados en models/models_sala/sala/views_sala, forms/inventario/views_movimientos, movimientos/services/admin y templates; regresiones en tests_control_inventario. [Plan de archivos/pruebas](../specs/037-control-plano-precios-movimientos/plan.md), [validación pendiente](../specs/037-control-plano-precios-movimientos/validation.md). Código autorizado el 2026-11-26. Pruebas automáticas correctas; navegador y aceptación pendientes. Migración 0013 solo en fixtures.

## Portada de FarmaTEF — 028

RF-028-01/02 → plantilla de portada y componentes visuales compartidos. RF-028-03 → bloque único de alertas en la presentación, conservando filtros y conteos de 025. RF-028-04 → renderizado según perfil y enlaces estudiantiles existentes. [Validación](../specs/028-portada-farmatef/validation.md).

La revisión de densidad compacta presentación, alertas y herramientas, añade iconos semánticos al componente compartido y convierte cada acceso en un enlace completo. Se revisó visualmente en Edge con datos ficticios a varios anchos.

## Identidad por área — 027

RF-027-01 → tokens compartidos, navegación y marca. RF-027-02 → atributo de área en plantilla base y tarjetas del inicio, escala Tailwind y estilos clínicos. RF-027-03 → estilos semánticos de alertas. RNF-027-01 → contraste calculado, rutas y revisión visual de pantallas ficticias. [Validación](../specs/027-identidad-por-area/validation.md).

La trazabilidad relaciona cada requisito del producto con las tareas, el diseño o código que lo implementa y la evidencia disponible. «Implementado» indica que existe código; «verificado» indica que hay evidencia de comprobación; «aceptado» requiere revisión de las personas responsables del producto. No se debe inferir aceptación a partir de la existencia del código.

## Matriz

| Requisito | Tarea(s) | Diseño o código real | Prueba automatizada | Otra evidencia | Estado | Limitaciones |
|---|---|---|---|---|---|---|
| RF-031-01 a RF-031-03 — entrada DAU equivalente a Enfermería | T-031-01 a T-031-03 | Plantilla DAU y componentes compartidos de CliniTENS | Comparación Chrome a 1440, 768 y 390 px y recorrido funcional | [Validación 031](../specs/031-dau-entrada-enfermeria/validation.md) | Verificado en la demo 8025 | Casos ficticios |
| RF-030-01 a RF-030-03 — diseño compartido del DAU | T-030-01 a T-030-03 | Plantillas DAU, controles compartidos y CSS acotado | `DAUPresentationTests` y recorrido en Chrome | [Validación 030](../specs/030-dau-diseno-compartido/validation.md) | Implementado y verificado localmente | Aceptación de usuario pendiente |
| RF-029-01 a RF-029-03 — tres avances de ficha simulada | T-029-01 a T-029-03 | Validación FCE, revisión docente y Seguimiento en vivo existentes | 59 solicitudes por entorno, integridad SQLite y repetición sin escrituras | [Validación 029](../specs/029-fichas-simuladas-progreso/validation.md) | Cargado y verificado en la demo 8025 | Tres fichas de la misma cuenta ficticia |
| RF-028-01 a RF-028-03 — stock, recetas y escenarios APS | T-028-01 a T-028-03 | Inventario y lotes FarmaTEF, recetas, ficha y simulaciones existentes | Ensayo de 73 solicitudes, 54 en copia de la demo e integridad SQLite | [Validación 028](../specs/028-demo-aps-operativa/validation.md) | Cargado y verificado en la demo 8025 | Datos y saldos ficticios |
| RF-027-01 a RF-027-03 — arsenal APS y conciliación en la demo | T-027-01 a T-027-03 | Modelos, catálogo APS y vista de inventario existentes | Cotejo PDF/JSON, ensayo y comprobación transaccional; URL directa y Chrome | [Validación 027](../specs/027-arsenal-inventario-demo/validation.md) | Cargado y verificado en la demo 8025 | Stock y lotes nuevos pendientes de registro |
| RF-026-01 y RF-026-02 — mayúsculas y duplicados de lotes | T-026-01 y T-026-02 | `FarmaTEFApp/forms.py` y `FarmaTEFApp/admin.py` | `NumeroLoteTests` | [Validación 026](../specs/026-lotes-mayusculas/validation.md) | Verificado en SQLite aislado | Lotes históricos conservados |
| RF-002-01 — excluir base y medios del índice | T-002-07 | `.gitignore` y migraciones de las apps | Verificación de índice/esquema ficticio registrada en validación 002 | Archivos locales conservados; historia previa no purgada | Verificado en 002 | No implica limpieza de la historia Git |
| RF-002-02 — pruebas aisladas de datos reales | T-002-01, T-002-08 | `core/test_settings.py`, helpers y pruebas de cuatro apps | 47 pruebas Django registradas en la línea base | Configuración separada de `.env` y base real | Verificado en línea base | No equivale a cobertura total |
| RF-002-03 — permisos por rol y propiedad | T-002-02 | Permisos centrales, mixins, vistas, formularios y admin | Regresiones de permisos registradas en validación 002 | Revisión de accesos y URLs directas | Verificado en 002 | Sin certificación de operación productiva |
| RF-002-04 — validación de ficha y versiones | T-002-03 | `CliniTensFichaApp/validation.py`, modelos, vistas y editor | Regresiones de esquema, completitud y versiones registradas en 002 | Reglas de validación documentadas | Verificado en 002 | Requiere validación con usuarios del producto |
| RF-002-05 — publicación consistente de rúbrica | T-002-03 | Evaluación, rúbrica y modelos de ficha | Pruebas de publicación/borrador registradas en 002 | Reglas de publicación documentadas | Verificado en 002 | Aceptación funcional pendiente |
| RF-002-06 — archivos y resultados protegidos | T-002-04 | Validadores, sanitización HTML, medios privados y vistas de resultados | Casos de archivo/HTML/acceso registrados en 002 | Límites y acceso documentados | Verificado en 002 | SMTP y operación externa no verificados |
| RF-002-07 — importación y credenciales seguras | T-002-05 | Importación, credenciales, middleware y señales de usuario | Casos de rollback, tokens y expiración registrados en 002 | Reglas de identidad y contraseña documentadas | Verificado en 002 | Integraciones externas no verificadas |
| RF-002-08 — actividad y métricas | T-002-06 | Perfil, middleware, vistas y lista de usuarios | Regresiones de consultas/actividad registradas en 002 | Reglas de consulta y filtros documentadas | Verificado en 002 | No es prueba de carga |
| RF-002-09 — compilación y recursos frontend | T-002-06 | Configuración/build de Tailwind y recursos locales | Build y `build.test` registrados en 004 | Conservación de CSS ante fallo y revisión visual documentadas | Verificado en 004 | No valida todos los navegadores/dispositivos |
| RF-002-10 — sesión, contenido y medios | T-002-04, T-002-06 | URLs/settings, medios y `mensajes.js` | Casos de logout, medios y avisos registrados en 002 | Detalle en validación 002 | Verificado en 002 | SMTP y operación productiva pendientes |
| RF-002-11 — documentación y recuperación | T-002-08 | `docs/`, `AGENTS.md`, README, manual, prompts y specs | No aplica como prueba funcional | Documentación de estado, límites y recuperación | Documentado | Revisión y aceptación del producto pendientes |
| RF-003-01 — estructura visual compartida | T-003-01, T-003-02 | Layout, `app_shell`, bases y componentes | No aplica como prueba aislada | Revisión de portadas y navegación registrada en 003 | Implementado y revisado | Aceptación de usuarios pendiente |
| RF-003-02 — portadas y navegación por tarea | T-003-03 | Plantillas de inicio, CliniTENS y FarmaTEF | No aplica como prueba aislada | Capturas con datos ficticios registradas en 003 | Implementado y revisado | Funciones aún no implementadas se muestran como pendientes |
| RF-003-03 — formularios y errores | T-003-04 | Plantillas docente/usuarios/perfil y componentes de formulario | Regresiones de formularios registradas en 003 | Revisión de errores y valores preservados | Implementado y revisado | No cubre todos los navegadores |
| RF-003-04 — flujo de ficha y rúbrica | T-003-05 | Editor de ficha, casos/resultados y rúbrica | Regresiones y pruebas de línea base registradas en 003 | Revisión del flujo en navegador | Implementado y revisado | Aceptación de usuarios pendiente |
| RF-003-05, RF-003-06 — adaptación visual | T-003-06 | `styles.css`, `mensajes.css`, `design-system.js` | Controles automatizados según validación 003 | Revisión en anchos 1280/1440, 768 y 390 px | Implementado y revisado | No equivale a certificación exhaustiva de accesibilidad |
| RF-003-07 — sistema visual y guía | T-003-07 | Tokens, Tailwind y `PERSONALIZACION_VISUAL.md` | Build registrado en 003/004 | Guía visual documentada | Implementado y verificado | Aceptación de usuarios pendiente |
| RF-004-01 — inventario de dependencias | T-004-01 | Manifiestos Python/Node e inventario | Comandos de inventario/auditoría registrados en 004 | Dependencias directas, transitivas y bundles identificados | Verificado en 004 | Auditorías no cubren todos los riesgos operativos |
| RF-004-02 — Tailwind 4 y build reproducible | T-004-02 | CSS, configuración, CLI, clases y `build.test` | Build y cuatro pruebas JS registrados en 004 | Conservación de CSS ante error y revisión visual documentadas | Verificado en 004 | Alcance limitado al entorno registrado |
| RF-004-03 — Django y autenticación | T-004-03 | Settings normal/de prueba, apps y migraciones | 47 pruebas Django y controles registrados en 004 | Migraciones probadas con datos ficticios | Verificado en 004 | No se aplicó a la base recibida |
| RF-004-04 — auditoría de dependencias | T-004-04 | Inventario y artefactos de evidencia | pip/npm audit según validación 004 | Bundle CKEditor informado por separado | Verificado con límites | Resultados no cubren runtimes ni bundles excluidos |
| RF-004-05 — preparación operativa | T-004-05 | Informe preproducción, entorno y recuperación | No aplica como prueba funcional | Riesgos y condiciones operativas documentados | Documentado | Sin despliegue ni aceptación operativa |
| RF-005-01 — definición de alcance y documentación | T-005-01, T-005-08, T-005-09 | [Borrador de solución](borradores/PREINFORME_EVS2_FARMATEF_CLINITENS_2026.md), spec y plantilla de trabajo | No aplica todavía | Requisitos y procesos descritos en documentos | En elaboración | El borrador contiene estructura de una plantilla anterior; revisar antes de compartir externamente |
| RF-005-02 — paquete de documentación del producto | T-005-02, T-005-07, T-005-09 | Documento de arquitectura, procesos, datos, operación y anexos por completar | No aplica todavía | KPI/SLA y estándares figuran como propuestas | En elaboración | Las métricas deben acordarse y medirse; falta revisión de responsables |
| RF-005-03 — recorrido funcional de inventario y dispensación | T-005-04, T-005-05 | `FarmaTEFApp/` y recorrido de inventario docente | No se ejecutaron pruebas para 005 | Objetivo: demostración funcional revisable por usuarios del negocio | Parcialmente implementado, sin validar | Receta, dispensación y recorrido de usuario final pendientes |
| RF-005-04 — dispensación atómica | T-005-05 | Diseño por completar según reglas operativas | No ejecutada | Criterio definido en spec 005: validación y actualización de stock en una operación | Pendiente | Reglas de receta, cantidad y sustitución por acordar |
| RF-005-05 — inventario, lotes y alertas | T-005-03, T-005-04 | Modelos `Medicamento` y `LoteInventario`, formulario/listado docente | No se ejecutaron pruebas para 005 | Alertas diseñadas a partir de datos almacenados | Implementado, sin validar | Migración manual `0001_initial` requiere cotejo automático |
| RF-005-06 — contenido asistido y aprobación | T-005-06 | Flujo externo aún no integrado | No aplica todavía | La spec exige revisión y aprobación antes de publicar contenido generado | Pendiente | Proveedor, costo, privacidad y condiciones por definir |
| RF-005-07 — arquitectura, calidad e indicadores | T-005-02, T-005-07 | Borrador de solución y artefactos de spec 005; figuras AWS revisadas en [037](../specs/037-diagramas-produccion-informe2/validation.md) | XML y PNG de arquitectura y comunicaciones verificados | BPMN/UML/KPI/SLA y estándares propuestos | Figuras listas para revisión docente | AWS es una propuesta; indicadores aún no medidos |
| RF-005-08 — autorización en servidor | T-005-03, T-005-04 | Permisos centrales y vistas/formularios FarmaTEF | No se ejecutaron pruebas para 005 | Criterios de URL directa y propiedad descritos en spec | Implementado en código, sin validar | Falta ejecutar pruebas con usuarios ficticios y validar acceso denegado |
| RF-010-01/02 — asignación a curso y acceso inscrito | T-010-01/02 | `Receta.curso`, `PracticaRecetasView` y `EstudianteFarmaMixin` | Check Django ejecutado; permisos funcionales no probados | Queryset filtra curso y POST vuelve a comprobar matrícula | Implementado, checks básicos | Falta prueba con usuarios/curso ficticios y URL directa |
| RF-010-03/06 — clave docente reservada y pistas | T-010-01/02 | `Receta.motivo_rechazo_esperado`, `.defer()` estudiantil, pista y retroalimentación | Sin prueba automatizada | Plantilla estudiantil no muestra clave antes de responder | Implementado en código, pendiente revisar navegador | No verificado con inspector/navegador por bloqueo de Computer Use |
| RF-010-04/05 — decisión, motivo y una respuesta | T-010-02/03 | `RespuestaReceta`, formset de decisión y constraint única | Sin prueba funcional | Resultado/feedback se presenta después del POST | Implementado en código, no aceptado | No se probaron todos los motivos |
| RF-010-07/08/09 — descuento FEFO por intento | T-010-03 | `responder_receta` y `_registrar_consumo_stock` | Sin prueba funcional | La transacción agrupa stock, lotes, respuesta y auditoría | Implementado en código, no probado | No se simuló concurrencia ni fallo de stock |
| RF-014-01 — entrada a tres módulos educativos | T-014-06 | `templates/pages/clinitens/clinitens.html`, `CliniTensSimulacionApp/urls.py` | Plantillas cargadas; rutas resueltas | DAU, laboratorio y Kardex tienen acceso; administración permanece pendiente | Implementado localmente; navegador pendiente | Sin inspección visual ni perfil HTTP |
| RF-014-02/03/06 — preparar/publicar/practicar por curso | T-014-01/02/03 | `CasoSimulacion`, vistas docente/alumno y consultas por curso | Django check y cotejo migraciones | Caso publicado y alumno matriculado; intento único por estudiante | Implementado en código, no probado funcionalmente | Requiere fixtures de permisos y validación docente |
| RF-014-04 — resultados ficticios sin interpretación | T-014-04 | `ResultadosLaboratorioForm`, `IntentoSimulacion.resultados_laboratorio` | Template compila; sin POST | Valores libres no se clasifican clínicamente | Implementado en código, no probado | Formato JSON requiere revisión de usabilidad |
| RF-014-05 — historial educativo Kardex | T-014-05 | `EventoKardex`, constraint de primera acción única, correcciones encadenadas | Migration check; sin concurrencia simulada | Actor/fecha/estado preservados, corrección agrega evento | Implementado en código, no probado | No es registro de administración clínica real |
| RF-010-10 — conservación de recetas históricas | T-010-01 | Migración 0007 añade FK opcional y respuestas; no asigna curso | `migrate` aplicado a base local con respaldo; `makemigrations --check` limpio | Hash del backup registrado en spec 010 | Migrado localmente | No aplicado a otro entorno |
| RF-011-01/02 — acción y confirmación de eliminación | T-011-02 | `recetas.html`, `RecetasView`, ruta POST | Revisión estática; navegador pendiente | El formulario incluye CSRF y confirmación antes del POST | Implementado localmente; sin revisión de interacción | No se probó botón en navegador |
| RF-011-03/04 — ámbito y conservación de historial | T-011-02 | `EliminarRecetaView`, `eliminar_receta` | Revisión estática; no se ejecutaron peticiones funcionales | Revalida `objetos_del_docente`; bloquea respuestas, dispensaciones y cualquier dato de entrega; elimina líneas/receta en transacción | Implementado localmente; no probado | No se probó acceso ajeno/concurrente |
| RF-011-05 — resultado y vuelta al historial | T-011-02 | Mensajes Django y redirect `farmatef:recetas` | `manage.py check` y reverse de URL ejecutados | Mensaje de éxito o error y vuelta al listado | Check básico correcto; UX no probada | Aceptación docente pendiente |
| RF-012-01/02 — asignación segura de colaboradores | T-012-01 | `Curso.docentes_colaboradores`, `CursoColaboradorForm`, agregar/quitar POST y `curso_detalle.html` | Check Django; sin prueba funcional | Owner/admin por filtro de curso; queryset restringe a MANAGER activo | Implementado localmente, verificación básica | Migración 0008 no aplicada; UI no revisada |
| RF-012-03/04 — acceso a recetas por curso compartido | T-012-02 | `cursos_visibles_para_docente`, `recetas_visibles_para_docente`, `RecetasView` y servicios | Check Django y rutas/plantillas cargadas; sin prueba funcional | Owner y colaboradores actuales ven recetas del curso; al remover, el filtro deja de incluirlas | Implementado localmente, verificación básica | Matriz de roles no ejecutada |
| RF-012-05/06/07 — alcance FarmaTEF y aislamiento | T-012-02/03 | Formularios de receta y vistas de curso | Revisión estática | Se mantienen medicamentos propios; sin acceso colaborativo a roster/fichas/resultados/lotes ajenos; estudiantes e inactivos no gestionan | Implementado localmente, no funcionalmente probado | Requiere prueba directa/permiso antes de aceptación |
| RF-012-08 — relación de colaboración | T-012-01/04 | `CliniTensDocenteApp.0008_curso_docentes_colaboradores` | `makemigrations --check --dry-run` limpio; migración aplicada localmente | Migración M2M aditiva sin backfill ni cambio de matrículas/propietarios; respaldo en spec 012 | Aplicada localmente | No aplicada a producción |
| RF-013-01/02 — acceso a etiquetas y ámbito de catálogo | T-013-02/03 | `EtiquetaLoteForm`, `EtiquetadoView`, `farmatef/etiquetado/` y portada | `manage.py check`; reverse y carga de plantilla | `PermitsPositionMixin`, `objetos_del_docente`, relación lote/medicamento comprobada por formulario | Implementado localmente; verificación técnica básica | No se probó URL directa por matriz de roles |
| RF-015-01/02 — búsqueda y ficha sintética | T-015-02/03 | `CasoSimulacionForm`, campos `paciente_*`, `DAUInicioView`, `dau_inicio.html` | `check` y carga de plantilla | Código SIM no vacío único; matrícula y publicación filtran casos | Implementado en código; check correcto | No se probaron POST ni URL directa |
| RF-015-03/04/05 — signos, procedimientos y cierre DAU | T-015-01/04 | `AtencionDAU`, `ProcedimientoDAU`, `DAURegistroView`, `dau_registro.html`, `dau-calculos.js` | Migración en memoria y carga de plantilla | PAM/IMC recalculados en servidor; cierre bloquea escrituras; procedimientos acumulados | Implementado localmente; sin prueba funcional | Base normal aún no migrada; no se probó cierre |
| RF-015-06 — historial y PDF ficticio | T-015-05 | `DAUHistorialView`, `descargar_dau_pdf`, `dau_historial.html` | Reverse de rutas; ReportLab ya disponible | Consultas propias/matriculadas; marcas de datos ficticios en documento | Implementado en código | PDF no generado/revisado; historial no probado en navegador |
| RF-015-07/08 — propiedad, inscripción y presentación adaptable | T-015-03/06 | Querysets DAU, mixin estudiante, `static/css/dau.css` | `manage.py check`; plantilla cargada | Comprobaciones de acceso en cada vista y reglas responsive CSS | Implementado en código; revisión estática | No se ejecutó matriz HTTP, teclado ni viewport móvil |
| RF-016-01/02 — preparación docente por módulo | T-016-01/02/04 | `DocenteModuloView`, formularios DAU/laboratorio/Kardex, tres rutas y `docente_modulo.html` | Check Django; plantillas/rutas cargadas | Cada formulario guarda solo su bloque; el DAU incluye perfil SIM y proceso | Implementado localmente, check básico correcto | No se ejecutó POST de guardado |
| RF-016-03/04/05 — seguridad y recorridos separados | T-016-03/04 | `DocenteMixin`, cursos visibles, bloqueo si `publicado`; rutas de práctica existentes | Inspección estática; reverses correctos | Cards docente van a páginas distintas; estudiante mantiene DAU, laboratorio y Kardex específicos | Implementado localmente, sin prueba funcional | No se ejecutó matriz HTTP ni navegación visual/teclado |
| RF-017-01 — continuidad DAU | T-017-01/06 | Flujo DAU 015 y plantillas DAU existentes | `check`; plantillas/rutas cargadas | Signos/procedimientos/cierre siguen en DAU propio | Código conservado; validación técnica básica | Sin revisión navegador ni POST |
| RF-017-02 — órdenes y etiquetas tubo a tubo | T-017-01/02/03 | `CasoSimulacion.ordenes_laboratorio`, `IntentoSimulacion.tubos_laboratorio`, `grupos_tubos`, etiquetas | Migración 0005 en memoria; `check`; siete plantillas/reverses cargados | IDs controlados por servidor; una etiqueta por muestra/tubo y solo tubos marcados | Implementado localmente, validación técnica básica | No se comprobó impresora ni matriz de accesos |
| RF-017-03 — Centro de Apoyo Diagnóstico | T-017-01/02/04 | `documentos_diagnosticos`, `documentos_diagnosticos_revisados`, página estudiante/docente | Migración 0005 en memoria; `check`; siete plantillas/reverses cargados | Categorías laboratorio/imagen/ECG/informe; revisión individual por intento | Implementado localmente, validación técnica básica | Sin pruebas POST, visuales o académicas |
| RF-017-04/05 — nombre, compatibilidad y seguridad | T-017-05/06 | Portada, rutas CAD, alias Kardex y datos históricos | Carga portada y reverses; inspección estática | CAD ocupa navegación vigente; tablas/eventos Kardex conservados; filtros curso/propiedad existentes | Implementado localmente | No migrado a base habitual; revisar permisos por URL directa |
| RF-018-01/02 — pasos paciente/exámenes/resumen | T-018-02/05 | `LaboratorioSolicitudView`, `laboratorio.html`, catálogo docente por caso | Pendiente de check y carga de plantilla | Paciente SIM, operador autenticado, selección de catálogo, validación de IDs | Implementación local | Sin revisión de navegador ni interacción |
| RF-018-03/05 — emisión, snapshot e historial propio | T-018-01/03 | `SolicitudLaboratorioSimulada`, `HistorialLaboratorioView` | Pendiente de migración en memoria y revisión de filtros | Código único, datos snapshot, propietario y matrícula | Implementación local | No se ejecutó matriz HTTP |
| RF-018-04/06 — PDF y etiquetas | T-018-04/06 | vistas PDF/etiquetas y plantillas de impresión | Pendiente de carga técnica | Contenido SIM; etiquetas agrupadas por muestra/tubo; distintivo educativo | Implementación local | Sin render visual ni escala física; barra decorativa no escaneable |
| RF-013-03/04 — límites, vista previa y no alteración de stock | T-013-02/06 | formulario y template `etiquetado.html` | Inspección de implementación; sin prueba funcional | Límites ancho 40–150 mm/alto 30–150 mm, copias 1–100; POST solo renderiza; no crea ni actualiza modelos | Implementado localmente; sin prueba de interacción | Sin verificación funcional del inventario |
| RF-013-05 — impresión en milímetros | T-013-02/04 | CSS `@page` y caja de etiqueta en mm | Inspección estática; sin impresora/navegador | Una copia por página y aviso de escala 100%, ajuste y márgenes | Implementado; calibración pendiente | No certifica escala física, área imprimible ni diferencias entre controladores |
| RF-013-06/07/08 — distribución, presets y salida | T-013-05 | `etiquetado.html`, dos columnas, tamaños 55×44/40×30/60×40/100×50, medidas editables e impresión del navegador | Lectura estática; navegador no revisado | La edición invalida el botón imprimir hasta actualizar la vista; no se promete PNG | Implementado localmente; no revisado visualmente | PDF es opción del diálogo del navegador; sin calibración física |
| RF-013-09 — distinción lote/medicamento y etiqueta legible | T-013-06 | `EtiquetaLoteForm.label_from_instance`, explicación de partida, mínimos de dimensiones y ajuste de texto | Lectura estática; navegador no revisado | Selector muestra número, vencimiento y stock; ancho mínimo 40 mm y alto mínimo 30 mm | Implementado localmente; verificación visual pendiente | Los datos concretos dependen del lote y del catálogo |
| RF-013-10 — lotes dependientes del medicamento | T-013-07 | Widgets agregan metadatos y conservan los `choices` de sus campos; JS filtra y limpia lote incompatible; la vista mantiene `clean()` | Check, migraciones, vínculo widget/campo y metadatos verificados; sin prueba de interacción | Opciones cargan desde el queryset autorizado, incompatibles ocultas en cliente y relación validada en servidor | Implementado localmente; navegador pendiente | No se consultaron los registros reales ni se hizo matriz de permisos/prueba de envío manipulado |

## Implementación local — 006 / Modales con Tailwind 4

Relación con RF-004-02 y RF-003-03/05/06: corrección de compatibilidad e interacción existente; no sustituye su evidencia histórica. Código autorizado tras revisión; tareas técnicas realizadas salvo verificación visual parcial T-006-06.

| Requisito | Tarea(s) previstas | Archivos existentes afectados / referencia | Evidencia disponible | Estado / límite |
|---|---|---|---|---|
| RF-006-01 — centrado y adaptación | T-006-02/03/06 | `usuarios_lista.html`, `static/css/styles.css`, CSS compilado | Antes (0,0) y después centrado; capturas/medidas a 1440/768/390 | Implementado/comprobado; zoom 200% pendiente |
| RF-006-02 — apertura, cierre y teclado | T-006-02/03/04/06 | Cuentas/pacientes con dialog nativo; helper compartido intacto | Foco, Escape/clic exterior, reapertura y fondo bloqueado en IAB; prueba de clic exterior | Implementado/comprobado con límites; movimiento reducido no emulado ni otros motores revisados |
| RF-006-03 — carga y errores de pacientes | T-006-02/04/06 | `pacientes.html`, `static/js/paciente-modal.test.cjs` | Cuatro fallos antes, cinco regresiones correctas después; éxito/carga/cambio paciente en navegador | Implementado; red/error verificados en controlador, no inducidos en UI integrada |
| RF-006-04 — permisos y contratos preservados | T-006-05 | Backend existente intacto, nueve hashes de referencias coincidentes | 35 pruebas Django, 21 GET y cuatro POST sobre fixtures; matriz JSON | Verificado en alcance 006; no es suite completa ni validación 005 |
| RF-006-05 — build y regresión transversal | T-006-06/07 | Build/controles existentes, portadas/ingreso ficha/FarmaTEF | Build 4.3.3 correcto y nueve JS; regresión móvil sin desbordamiento | Comprobado con límites; no prueba todos los flujos ni aceptación humana |

Paquete: [spec](../specs/006-modales-tailwind4/spec.md), [plan](../specs/006-modales-tailwind4/plan.md), [tareas](../specs/006-modales-tailwind4/tasks.md) y [validación](../specs/006-modales-tailwind4/validation.md). Implementación autorizada y realizada; aceptación final pendiente. Evidencias de permisos/interfaz/regresión y capturas en `docs/evidencias/006-modales/`.

## Incremento 019 — apartados y RAE / 2026-11-09

| Requisito | Tareas | Implementación | Evidencia y límites |
|---|---|---|---|
| RF-019-01/02 — orden/reutilización/accesos | T-019-01/02/04 | `homeApp/views.py`, portada clínica, destinos existentes | Siete apartados; matriz 35 opciones/25 destinos 200 para cinco perfiles ficticios; sin reconstruir FCE/DAU/lab/CAD/paneles |
| RF-019-03 — identidad y adaptación | T-019-03/04 | Tokens/layout existentes, iconos, fuente CSS y build | Chrome 1440/768/390, 3/2/1 columnas, H1 único y sin overflow de documento; Tab/ancla y movimiento reducido; zoom y otros motores pendientes |
| RF-019-04 — primera versión RAE autorizada | T-019-05 | Modelo/migración 0007, formularios, vistas y tres plantillas RAE en `CliniTensSimulacionApp` | 14 regresiones nuevas dentro de 61 Django correctas, flujo navegador con dos pestañas/cierre/historial/nuevo registro; concurrencia lógica, no carga; no hay validación clínica |
| RF-019-05 — rama/datos | T-019-01/04 | `jonathan` con upstream existente, settings/fixture aislados | Sin commit/push ni acceso a base habitual; 0007 solo en pruebas, aplicación habitual pendiente |
| RF-019-06 — preparar pacientes sin duplicarlos | T-019-06 | Guía en portada, `PacienteEnfermeriaDocenteForm`, preparación docente y enlace en casos | Hereda validación SIM; prueba de conservación de DAU/lab/órdenes/informes, bloqueo publicado y ajeno; creación/completado en navegador con identidades sintéticas |

Detalles: [spec 019](../specs/019-apartados-area-clinica/spec.md) y [validación](../specs/019-apartados-area-clinica/validation.md). Aceptación humana pendiente; el navegador usa puente stdio con Django/CSRF reales por bloqueo de loopback, no una red HTTP/despliegue.

## Reglas de lectura

RF-020-01/02 → `preparacion.py`, vistas docentes y tarjetas/pasos: cinco regresiones nuevas y recorrido paciente→publicación con un único caso. RF-020-03/04 → revisión, condiciones de publicación compartidas y filtrado de selección/POST: pendientes, manipulación, ajeno y solo lectura comprobados. RF-020-05 → CSS existente y capturas Chrome 1440/390 sin overflow; teclado completo/zoom/aceptación pendientes. [Evidencia 020](../specs/020-preparacion-clinica-guiada/validation.md). Sin cambios de esquema.

- Durante el diseño, marcar rutas y pruebas como propuestas o no ejecutadas.
- Tras implementar, registrar archivos y pruebas reales; incluir comando, entorno, resultado y límites en `validation.md`.
- No reutilizar resultados de otra spec como evidencia de un requisito nuevo.
- Una prueba puede respaldar más de un requisito; esta matriz no representa porcentaje de cobertura.
- Una prueba de backend no demuestra por sí sola interacción JavaScript, diseño adaptable, accesibilidad ni legibilidad de documentos.
- Diferenciar código implementado, validación técnica y aceptación de usuarios responsables.
- No presentar KPI, SLA o fechas como compromisos hasta que las partes responsables los acuerden.

## Referencias

- [Spec 001 — línea base histórica](../specs/001-linea-base-clinitens/spec.md)
- [Spec 002 — correcciones](../specs/002-correcciones-observaciones/spec.md) y [validación](../specs/002-correcciones-observaciones/validation.md)
- [Spec 003 — rediseño](../specs/003-redisenio-integral/spec.md) y [validación](../specs/003-redisenio-integral/validation.md)
- [Spec 004 — dependencias](../specs/004-actualizacion-dependencias/spec.md) y [validación](../specs/004-actualizacion-dependencias/validation.md)
- [Spec 005 — FarmaTEF](../specs/005-farmatef-mvp-informe2/spec.md), [plan](../specs/005-farmatef-mvp-informe2/plan.md), [tareas](../specs/005-farmatef-mvp-informe2/tasks.md) y [validación](../specs/005-farmatef-mvp-informe2/validation.md)
- [Spec 006 — modales con Tailwind 4](../specs/006-modales-tailwind4/spec.md), [plan](../specs/006-modales-tailwind4/plan.md), [tareas](../specs/006-modales-tailwind4/tasks.md) y [validación](../specs/006-modales-tailwind4/validation.md)


## Datos de catálogo autorizados — 2026-10-31

RF-005-05 / inventario existente: 109 medicamentos del Vademécum 2023 cargados en base habitual bajo valita tras aprobación de tabla. Sin cambios de código/esquema; sin lotes ni stock cargado. Cantidades ficticias preparadas aparte. Evidencia, límites y recuperación en la sección de carga de `specs/005-farmatef-mvp-informe2/validation.md` y `output/farmatef/vademecum-2023-carga.json`. Los 11 suplementos siguen pendientes. No valida dispensación ni pruebas futuras.

RF-020-06/07 → T-020-04/05: apps/plantillas tradicionales cotejadas en ramas y preservadas por SHA-256 (59 fuentes); integración ficticia en memoria, 66 regresiones; paciente RAE agrupado y estados docentes explícitos, capturas 1440/390. No se unen catálogos ni se cambian los módulos existentes. Evidencia en validation.md de 020.

RF-021-01/02 → respaldo SQLite ro e inventario privado; conteos/identidades preservados. RF-021-03 → core.local_runtime y omisión optativa de read_env; hashers normales, localhost y cookies separadas. RF-021-04 → tres cuentas nuevas temporales, sin cambiar las originales ni reasignar datos. RF-021-05 → integración de acceso y gestión con ensayo + 66 regresiones aisladas; límites y recuperación en specs/021-base-original-acceso-local/validation.md.

RF-022-01 → index y CSS, inicio por áreas/destino alumno comprobados. RF-022-02/03 → widget FarmaTEF y medicamento-select.js: opciones autorizadas, texto libre/ajeno rechazado, selección y lote compatibles. RF-022-04 → navegador ficticio con filas dinámicas, reset, teclado, no coincidencias y fallback sin JS; 70 Django/4 JS existentes/build correctos. Evidencia y límites en specs/022-inicio-selector-medicamentos/validation.md.

RF-023-01/02/03 → inventario, práctica, servicio de stock y etiqueta vinculada a la dispensación. Evidencia de matrícula, selección incorrecta, falta de stock, descuento y acceso a la etiqueta en [validación 023](../specs/023-practica-farmacia/validation.md).

RF-024-01/02/03/04 → comprobante de la entrega, campos ficticios por línea, código de barras en el selector y segundo intento. Evidencia de acceso, stock, respuesta progresiva y PDF en [validación 024](../specs/024-cierre-dispensacion-farmatef/validation.md).

RF-025-01/02 y RNF-025-01/02 → portada, inventario, registro y permisos. RF-025-03/04 → Code 128, impresión y etiquetas propias. RNF-025-03/04 → laboratorio PostgreSQL y comparación de modelos. [Casos y resultados por requisito](../specs/025-retroalimentacion-farmatef/validation.md).

RF-025-05 → plantilla de portada y CSS adaptable de FarmaTEF. Validado en Chrome a cuatro anchos con los enlaces originales.

RF-025-06 → vista docente de Recetas, filtros por número y panel de detalle. Comprobado en Django el ámbito de acceso y en Chrome el flujo de búsqueda y selección.

RF-025-07 → POST de etiquetado y vista previa parcial. Comprobados en Django los errores y permisos, y en Chrome la selección automática y la impresión de copias.

RF-025-08 → formulario de medicamento, selector de lotes y captura de código por teclado. Verificados en Django los códigos visibles por docente y en Chrome los recorridos con código nuevo y existente. [Validación](../specs/025-retroalimentacion-farmatef/validation.md).

RF-023-05 → formulario y selector de práctica. Se compara la indicación junto al campo con los datos del lote. [Validación](../specs/023-practica-farmacia/validation.md).

RF-023-06 → formulario, campo de explicación en el intento e historial docente. [Validación y recuperación](../specs/023-practica-farmacia/validation.md).

RF-019-08 → enlace principal de Área clínica a los casos según cargo. [Validación](../specs/019-apartados-area-clinica/validation.md).

RF-019-09 → plantilla estudiantil de casos y variantes por módulo. Verificados los estados vacío y con casos publicados en escritorio y móvil.

RF-020-08 → navegación y acciones de los cuatro módulos docentes y del ingreso a Ficha Clínica. [Verificación](../specs/020-preparacion-clinica-guiada/validation.md).

RF-032-01/02 → ancho de la plantilla compartida de DAU, Enfermería, Laboratorio y Centro de Apoyo Diagnóstico. [Medición en Chrome y permisos](../specs/032-ancho-modulos-clinicos-docentes/validation.md).

RF-033-01 → enlaces en práctica, portada y shell estudiantil; acceso contextual con curso/creador tras dispensar. RF-033-02/05 → `FarmaTEFApp/vitrina.py`, `VitrinaView` y `tests_vitrina.py`: catálogo registrado, stock vigente, autorización y JSON seguro. RF-033-03/04 → `vitrina.html`, `static/css/vitrina.css`, `static/js/vitrina.js`: parejas de muebles, frente/fondo, agotados, teclado y lista alternativa. [Validación 033](../specs/033-vitrina-farmacia/validation.md).


RF-034-01 → `UsuarioApp.models.AreaDocente/Profile`, `migrations/0004_profile_area_docente_and_more.py` y `tests_migracion_areas.py`: categorías, asignación inicial Ambos y ensayo de reversión. RF-034-02 → formularios/vista/ruta `UserTeacherArea`, creación/listado/perfil y `tests_areas.py`: selección requerida y edición exclusiva administrativa. RF-034-03/04 → `core.permissions`, `areas`, `middleware`, `context_processors`, `media` y consultas de fichas/recetas: navegación, GET/POST/PDF/medios y efecto en siguiente petición. RF-034-05 → cursos compartidos y `CursoColaboradorForm`: propiedad y colaboración por categoría sin borrar vínculos. [Validación 034](../specs/034-areas-docentes/validation.md).


SAL-01/02 (036) → modelos_sala, geometria_sala, migración FarmaTEF.0011, plantilla sala y módulos sala-farmacia/sala-modelo: sala configurable, seis muebles, huellas, orientación y compartimentos. SAL-03/04 → sala.py: asignación por ID, stock vigente/cero, CAS, transacciones y protección de ubicaciones. SAL-05 → views_sala: propietario/área/matrícula, POST docente y consulta estudiantil. SAL-06 → retorno de PracticaRecetasView y localizador de dispensación propia con productos realmente entregados. SAL-07 → navegación/portada/Inventario, sustitución de 033, SVG local, teclado y tabla alternativa. **16 regresiones nuevas, 128 Django (una omitida), 9 JS y navegador ficticio**; [evidencia y límites 036](../specs/036-sala-farmacia/validation.md). Migración 0011 aplicada a la base local con respaldo/autorización, integridad/check posteriores correctos. Configuración de la sala y aceptación docente pendientes.

SAL-08 (036) → tipo entrance en geometria_sala, validación de unicidad en sala.py, zona rotulada en sala-farmacia.js/CSS y selector de configuración. Persistencia sobre columnas existentes, sin cajones/frontal y visible al alumno. 59 regresiones Django (una omitida), seis JS, build e IAB con guardado/recarga correctos. 0012 declara choices y produce SQL no-op; pendiente en base habitual, sin bloquear la función bajo esquema 0011. [Evidencia SAL-08](../specs/036-sala-farmacia/validation.md).

SAL-09 (036) → referencia geométrica y conciliación en work/sala036_aplicar_referencia.py; respaldo consistente, ensayo en copia y aplicación mediante guardar_sala con CAS. Sala local 11 × 9 m, 13 elementos, versión 1, ubicaciones previas preservadas y geometría exacta comprobada. Sin cambios de inventario/recetas ni migraciones. [Evidencia de la carga](../specs/036-sala-farmacia/validation.md).

RF-035-01/02 → a7389be publicado en codex/pruebas-render y primer despliegue Render exitoso con ambos recursos Free, manual, main intacta. RF-035-03/07 → PostgreSQL 17.12 nuevo, configuración propia, medios temporales y correo desactivado; persistencia tras segundo arranque y administrador pendientes. RF-035-04 → login público y redirección anónima de inventario/medios comprobados en navegador; matriz autenticada pendiente. RF-035-05/06 → recuperación y carga pendientes. [Evidencia](../specs/035-demo-render-gratuita/validation.md), sin aceptación completa ni capacidad acreditada.

RF-035-02/03/04, actualización del 16/12 → administrador activado, tres variables iniciales retiradas de Render; despliegue posterior Live, sesión persistente y logout/login admin correctos. La contraseña no se leyó ni copió; correo no reproducido en evidencia. Esto acredita persistencia de cuenta y acceso tras reinicio; no sustituye pruebas de negocio, restauración ni carga. [Validación actualizada](../specs/035-demo-render-gratuita/validation.md).

RF-035-08 → core/render_demo_settings.py lee opción booleana y test_render.py prueba login/entrada con opción ausente/false/1; once regresiones Render y ocho clínicas correctas. 24b76df desplegado en Free con opción 1: enlace en login y formulario público comprobados en navegador. No hay cambios de ramas principales, modelos o permisos clínicos. [Evidencia de activación](../specs/035-demo-render-gratuita/validation.md).

035/052, actualización del 17/12 → origin/valentina 2766cfc integrado en la rama Render: localizador de ubicación y cámara 3D/arrastre, sin migraciones nuevas. Check/cotejo, 157 Django correctas/una omitida, once regresiones Render, 17 JS y build correctos. e976863 publicado y desplegado Live (dep-dchujfhksfps73ahv1pg, 1m 37s); login/taller públicos comprobados y cuatro recursos 200 con contenido cotejado. Recorrido docente público pendiente. [Evidencia](../specs/035-demo-render-gratuita/validation.md).

RF-035-09 → T-035-13: PDF/JSON 363 filas cotejadas; cuatro ensayos aislados de carga/rollback/reintento/guardia; carga Render 363 productos/lotes/ubicaciones con 44184 unidades. Verificación UI y persistencia tras arranque normal Live; [evidencia](../specs/035-demo-render-gratuita/validation.md).

RF-005-03/04/05/07/08 → verificación académica de `302a72a` por casos PT-01 a PT-10, comprobante y etiqueta, recuperación SQLite, tiempos en navegador y carga HTTP local. [Matriz de requisitos, pruebas y resultados para ES2](borradores/RESULTADOS_PRUEBAS_INFORME2.md).

RF-005-04/07/08 y RNF-025-03 → QA-052-01 a QA-052-06. Compose con Django y PostgreSQL 17.12 ejecutado, PT-05 aprobado y resultados iniciales de carga HTTP registrados. Los ensayos en curso y sus límites se documentan en la [matriz de retroalimentación y evidencias](borradores/LABORATORIO_DOCKER_POSTGRES_INFORME2.md) y la [validación 052](../specs/052-laboratorio-docker-postgres/validation.md).

Retroalimentación sobre evidencia ZAP → QA-052-06 → Informe 3, factibilidad técnica, sección 6.4, matriz A7 y anexo A12. Los archivos originales respaldan el alcance público. PT-06/PT-08 respaldan por separado los accesos y formularios verificados. [Validación 052](../specs/052-laboratorio-docker-postgres/validation.md).

QA-052-06 → Reensayo de A12 del 17 de diciembre. Las dos corridas equivalentes documentan los accesos por rol y el retiro de la alerta 10003 al servir DOMPurify 3.5.1 en la candidata de laboratorio. [Resultados y límites](../specs/052-laboratorio-docker-postgres/validation.md).

RF-053-01/02/03 → DOMPurify 3.5.1 en la distribución, licencia, manifiestos npm y URL versionada de la plantilla base. La respuesta HTTP de los estáticos recolectados coincide con el paquete oficial. El anexo A12 adjunta el resultado ZAP de la versión integrada y los archivos de corrección. [Validación 053](../specs/053-dompurify-351/validation.md).

RF-035-02/04 → integración de main 49912e2 en codex/pruebas-render preservando configuración y evidencias previas. Suite aislada de aplicaciones, arsenal, configuración Render y JavaScript, cotejo de migraciones y build correctos. [Evidencia](../specs/035-demo-render-gratuita/validation.md). Despliegue manual y verificación pública pendientes.

061 ampliada: copia original privada → ArchivoDemo/storage clínico demo → recuperación por asociación con permisos/CSRF → pruebas tests_storage_demo.py y tests_adjuntos.py. Migración aditiva 0009, snapshot clínico antes de migrate; validación pública pendiente y datos personales/archivos fuera de Git. Main fuera de alcance.

061 cierre técnico: recuperación privada de nueve rutas / diez relaciones originales → verificación visual de miniaturas y confirmaciones canceladas → ocho fuentes respaldadas y siete copias remotas cotejadas SHA-256. Pruebas completas 190 (189 correctas/una omitida) antes de descarga explícita y 15 enfocadas después; once configuración Render y cuatro JS correctas en preparación. No se declara carga/concurrencia PG ni aceptación docente; ver validation.md. Main y datos existentes conservados; servicio Free existente.

061 visual: plantilla formulario.html + filtro adjuntos.nombre_adjunto + estilos attachment-* → 15 regresiones existentes correctas/build/maqueta/medidas → 6958ac8 Live. Conservación de URLs, nombres guardados, datos y main; revisión autenticada final pendiente por sesión caducada.


062 — Búsqueda/perfil/área usuarios: UsuarioApp/forms.py UserFilterForm, views.py UserListView, usuarios_lista.html, filtros-usuarios.js y estilos compartidos. Regresión UsuarioApp/tests_filtros.py, validación en specs/062-filtros-usuarios/validation.md. Implementado localmente; publicación pendiente.

062 publicación autorizada: cab7d60, Render dep-dckp3r56e07s73cvls70 Live. Revisión autenticada pendiente por login; evidencia en specs/062-filtros-usuarios/validation.md.

063: solicitud de retirar leyenda repetida → inventario.html (cut/with) → cuatro casos de renderizado aislado. Evidencia specs/063-leyenda-inventario/validation.md.

063: commits 37213e8 y c9c1df5 publicados en rama Render, despliegue final dep-dckpia6tlv9c7394av9g Live y verificación autenticada satisfactoria. Ver validation.md 063.

064: carrera/área y varias secciones → Profile.carrera, Curso.carrera/responsable, CasoClinico.responsable/version; academico.py + signals.py para matrícula/clasificación atómica, permisos centrales para propietario efectivo y medios, formularios/rutas administrativas y filtro usuarios; 18 regresiones académicas y tres JS. Guía y límites en specs/064-carreras-y-responsables/. Implementado localmente, sin publicación ni asignación de Sandro.

064 publicación autorizada → commit 2382a13 → Render dep-dcktkvm1egvs73bpikqg Live → snapshot interno 54 tablas verificado antes de cinco migraciones → revisión autenticada de Carrera/Configurar sección/Asignar responsable sin guardar asignaciones. Main y Sandro conservados. Ver validación 064.


065 solicitud de colaboración → CasoClinico.docentes_colaboradores/contenido_version + migración 0014; permisos centrales, ColaboracionCasoForm, asignación CAS, edición CAS, actividades del docente de la sección, adjuntos privados y protección de eliminación; 18 regresiones nuevas y suite 233. Guía/informe/evidencia en specs/065-colaboracion-casos/. Implementado localmente, pendiente autorización de publicación/respaldo/migración; sin asignaciones reales ni cambios en main.


065 autorización de publicación → 5be0d0d → dep-dcku1vvavr4c73dpj46g Live → snapshot interno 54 tablas verificado → 0014 OK → revisión autenticada de listado/formulario/miniaturas, sin asignar. Dieciséis comprobaciones Render/respaldo correctas. Main intacta; asignaciones manuales de la usuaria.


066 petición de navegación sin redundancia → clinitens.html retira guía docente inferior, dashboard.html incorpora gestión de cursos/pacientes con clases existentes → cuatro pruebas homeApp y dos renderizados ficticios 200. Sin CSS/modelos/rutas nuevos. Evidencia y limitación de navegador en specs/066-accesos-area-clinica/validation.md.


066 publicada: 4e79a4e, despliegue dep-dckv3umgekts73botoo0 correcto en mismo Render Free, sin migraciones/main/datos. Portada y panel revisados visualmente con sesión Camila; ambos nuevos accesos abren Cursos/Pacientes. Destinos administrador/docente/alumno verificados en fixtures; móvil no revisado. Evidencia en specs/066-accesos-area-clinica/validation.md.


067: permisos de alumno por Profile.carrera en contexto/middleware/medios; carrera vacía sin acceso a áreas. Siete regresiones nuevas y suite 240 (239 correctas/una omitida), sin migración ni cambios en datos/main. Publicación y despliegue gratuitos autorizados; pendiente comprobación Live. Ver specs/067-permisos-alumnos-carrera/validation.md.


067 publicada: 0c5efc0 Live, dep-dckvk1bl550s73fqi6vg, mismo servicio Free y sin migración/main/datos de cuentas. Menú y rutas de alumno limitados a carrera; 239 pruebas correctas/una omitida. Sesión real cambió de Sofía a docente durante despliegue; se verificó acceso docente conservado, rechazo de alumnos comprobado en fixtures, no en sesión Sofía. Próximo paso opcional: recargar Inicio con Sofía y probar enlace Farmacia. Ver validación 067.


068 implementada: plano común reutiliza primera sala existente, edición de distribución/candado/ubicaciones solo ADMIN; consulta docente/alumno y visor conservados. Stock/inventarios/historia sin escrituras de conversión ni migración. Suite 247 (246 correctas/una omitida), siete regresiones nuevas. Publicación gratuita autorizada, pendiente Live/revisión visual; main intacta. Ver specs/068-plano-comun-farmacia/validation.md.


068 publicada: 3b72d73, dep-dckvrrbl550s73frf8n0 Live en Render Free, sin migración/main/stock. Constanza consulta plano existente 11x9 m con E1–E4 y mobiliario en 2D/3D, sin edición. Inventarios mantienen ámbito previo; su lista de productos vacía no impide ver plano. Administración/POST denegados comprobados en fixtures. Guía y límites en specs/068-plano-comun-farmacia/. Próximo paso: uso del plano común por equipo docente.


069 preparada: consulta de sala docente usa inventario_visible activo, mismo catálogo y ubicaciones que inventario aunque autor distinto; localizador coherente. Administración conserva edición y alumnos su ámbito. Cuatro regresiones nuevas, suite 251 (250 correctas/una omitida), sin migración/stock/main. Publicación autorizada, revisión real pendiente. Ver specs/069-inventario-sala-docente/validation.md.


069 publicada: bb11ff5, dep-dcl03p29lscs73apij6g Live en Render Free, sin migraciones/main/stock. Constanza ya consulta medicamentos y contenido del estante; verificado Hierro Polimatosado en E2 fondo columna 3 fila 6. Sin guardados ni reasignaciones. Suite 251 (250 correctas/una omitida), validación en specs/069-inventario-sala-docente/.


070 preparada localmente: búsqueda y filtro por mueble/sin ubicación en Consultar medicamento, orden alfabético/conteo/limpiar, mismo catálogo autorizado y ubicación. Once pruebas JS y treinta Django correctas, render ficticio 200. Navegador interrumpido por entrada del usuario; revisión visual y autorización específica de publicación pendientes. Sin stock/main ni despliegue. Ver specs/070-filtros-consulta-sala/validation.md.


070 publicada: e78e66c, dep-dcl0a859fdbs73bgfa60 Live en mismo Render Free, sin migración/main/stock/ubicaciones. Constanza: catálogo364, HIERRO2, E1 92, combinación sin resultados0, limpiar364, Sin ubicación0. Diseño escritorio y selección/localización comprobados; móvil pendiente. Once pruebas JS/treinta Django correctas. Evidencia en specs/070-filtros-consulta-sala/validation.md.
