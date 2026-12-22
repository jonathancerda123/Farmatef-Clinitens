# Estado y punto de reanudación — CliniTENS

## Arsenal APS cargado en Render — 035 / 2026-12-17

Solicitud explícita completada solo para admin de la demo: 363 presentaciones del PDF cotejado, precios/lotes/44184 unidades y ubicaciones ficticios, orden alfabético en 35 compartimentos del estante existente. Registro previo y geometría conservados. Carga atómica y ensayo de rollback/reintento correctos. 35264a2 desplegado Live; Start Command temporal retirado y segundo despliegue con arranque normal Live. Navegador confirmó 363 lotes/ubicaciones y persistencia tras segundo despliegue; localizador Zopiclona revisado visualmente. Sin cambios en main/esquema/plan Free. [Validación](../specs/035-demo-render-gratuita/validation.md). Próximo: revisión humana del catálogo y distribución; no prueba de capacidad concurrente.

## Actualización de Render desde valentina — 035 / 2026-12-17

Por solicitud de la usuaria se integraron en codex/pruebas-render fa56db6 y 2766cfc de valentina (052): ubicación desde el inventario y giro/inclinación/arrastre del plano 3D. Merge sin conflictos y sin migraciones nuevas. Conservadas configuración de Render y activación de talleres. Main partió en 2766cfc y no se modificó; trabajo local del manual preservado.

Check/cotejo correctos; 157 pruebas Django correctas y una omitida, once de Render, 17 JS y build Node 22.23.5 correctos. Publicado e976863 en la rama Render y desplegado en el servicio Free existente: Live en 1m 37s, dep-dchujfhksfps73ahv1pg. Login/taller públicos disponibles y cuatro recursos de sala/inventario 200 con SHA-256 cotejado. Próximo paso: aceptación del inventario/localizador/arrastre con cuenta docente; no se realizó ese recorrido autenticado en público. La solicitud de retirar -demo fue cancelada: no se creó otro servicio ni se suspenderá el actual. [Evidencia](../specs/035-demo-render-gratuita/validation.md).

## Ingreso con código de taller habilitado en Render — 035 / 2026-12-16

Por solicitud explícita se corrigió la opción que estaba habilitada solo en el proceso local. core/render_demo_settings.py lee CLINITENS_TALLER_INVITADOS como booleano; se configuró 1 en el servicio Free y se desplegó 24b76df desde codex/pruebas-render. Live en 1m 22s. Login público muestra «Ingresar con código de taller» y el enlace abre el formulario de código/alias, revisado visualmente. Once regresiones Render y ocho de talleres/DAU correctas. Se confirmó que el código clínico de Jonathan f8ac2ef ya está incluido; main no se modificó.

No se crearon casos, talleres ni participantes en la comprobación pública. Para probar un código válido hay que generar un taller desde un caso publicado de la nueva base. Conserva los límites Free y los pendientes de recorrido de negocio, capacidad y restauración. [Evidencia](../specs/035-demo-render-gratuita/validation.md).

## Administrador y limpieza de credenciales iniciales — 035 / 2026-12-16

La usuaria ingresó username admin, su correo y contraseña directamente en Render. Cuenta creada y primer login confirmado. Después autorizó retirar DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_EMAIL y DJANGO_SUPERUSER_PASSWORD: se eliminaron las tres, se verificaron las cinco claves de funcionamiento restantes y se guardó con Save and deploy. Despliegue dep-dchf0ruc6qcc738ffmmg Live en 42,6 s. La sesión persistió tras recarga; logout y nuevo login con admin/Superusuario también correctos, sin leer su contraseña. Cuenta y sesión conservadas en PostgreSQL.

Main sigue en 8d7f547 y la publicación se limita a codex/pruebas-render, con recursos Free. Próximo paso: recorrido docente/estudiante, persistencia de registros de negocio y restauración con datos ficticios. Correo desactivado y adjuntos efímeros continúan como límites; no se declara aceptación completa. [Evidencia](../specs/035-demo-render-gratuita/validation.md).

## Primera demo pública Free — 035 / 2026-12-16

Con autorización explícita, preparación publicada en codex/pruebas-render (a7389be); main conserva 8d7f547. Render creó PostgreSQL 17.12 Free/1 GB y Web Service Free en Oregon, sin añadir medio de pago. Auto-Deploy Off. Base con vencimiento mostrado 15/01/2027. Primer despliegue exitoso (1m 48s) y pantalla de login pública/estilos revisados en https://clinitens-farmatef-demo.onrender.com/accounts/login/ . Inventario y medio inexistente consultados sin sesión redirigen a login.

No se copiaron base/medios locales. Administrador aún pendiente de contraseña ingresada por la usuaria en Render; después comprobar acceso, retirar variables iniciales y validar persistencia/funciones autenticadas. Correo desactivado, medios efímeros; carga y restauración pendientes. No se declara aceptación completa ni producción. [Evidencia](../specs/035-demo-render-gratuita/validation.md).

## Preparación actualizada para Render — 035 / 2026-12-16

Se retomó la demo gratuita y se actualizó codex/pruebas-render por fast-forward a valentina 817a5f0, que incluye main y los avances de Jonathan. La carpeta principal conserva valentina y los cambios locales del manual. Configuración y guía en core/render_demo_settings.py y deploy/render, aún sin commit/push. La guía exige Web Service y PostgreSQL Free, datos ficticios nuevos, secretos solo en el panel y actualizaciones manuales.

Pruebas con venv-demo/Python 3.11.1/Django 5.2.18: diez regresiones Render correctas, check/cotejo sin incidencias, suite de seis apps con 156 correctas y una omitida por PostgreSQL, 17 JS y build Node 22.23.5 correctos. No se ha validado Linux/Gunicorn, PostgreSQL real, HTTP público ni recuperación. Correo desactivado y adjuntos temporales explícitos. [Evidencia y límites](../specs/035-demo-render-gratuita/validation.md).

Próximo paso: autorización explícita de commit/push de la preparación en codex/pruebas-render, luego crear recursos Free y comprobarlos. No se crearon servicios ni base, no se inició el plazo de 30 días y no se abrió la base habitual ni .env/media. Confirmar acceso actual a Render: la sesión de noviembre es evidencia histórica.

## Búsqueda de inventario por código de barras — 058 / 2026-12-18

El campo Buscar medicamento acepta el código de barras y queda visualmente vacío al quitar los filtros. Implementado en Jonathan y la demo integrada 8051, con pruebas FarmaTEF correctas en ambas copias y búsqueda por Enter verificada en Chrome. Próximo paso: aceptación del usuario en el inventario. [Validación](../specs/058-busqueda-inventario-codigo-barras/validation.md).

## Revisión integrada en 8051 — 2026-12-18

La demo activa pasó posteriormente a la copia `.test-artifacts/revision-valentina-8051`, con los cinco commits de `valentina` hasta `9f05958` y las modificaciones locales de Jonathan combinadas. Incluye la ubicación y giro de sala 3D, edición auditada, receta PDF, inventario compartido y prácticas por código, selector/orden de laboratorio y códigos breves. Se resolvió el único conflicto en el índice de specs conservando ambas numeraciones. No se cambió la rama principal de trabajo.

La copia ficticia se respaldó mediante SQLite Backup API desde la demo anterior. Se aplicaron únicamente FarmaTEF 0014–0016, sin migraciones pendientes ni errores de integridad o claves foráneas. Django: 170 aprobadas y una omitida por PostgreSQL. JavaScript: cuatro aprobadas después de incorporar las dependencias del lock existente; build Tailwind 4.3.3 correcto. Se verificó que un único servidor responde en 8051 con el JS de sala de Valentina y Chrome mostró las nuevas columnas Ubicación y Acciones, enlaces al plano 3D y apertura de práctica por código. Queda la revisión funcional manual y visual de los flujos y documentos nuevos. Para reiniciar la copia integrada, usar `.test-artifacts/iniciar-revision-valentina-8051.cmd`. La anterior base ficticia queda disponible para recuperación.

La vista previa ficticia existente `taller-clinico-8051.sqlite3` arrancó en `http://127.0.0.1:8051/` con `core.test_settings` y el entorno `clinica-019-env`. Plan de migración vacío, check correcto, 160 pruebas Django aprobadas (una omitida por PostgreSQL) y cuatro JavaScript aprobadas. Verificados ingreso por HTTP, marca Aula Salud en la portada de Chrome y recursos estáticos. Próximo paso: revisar manualmente marca y navegación, CAD, taller, Enfermería, Urgencia, Laboratorio, Ficha y finalmente el recorrido integrado de FarmaTEF. [Validación de marca](../specs/056-marca-aula-salud/validation.md).

## Accesos integrados en CAD — 055 / 2026-12-18

Centro de Apoyo Diagnóstico estudiantil muestra DAU, Laboratorio y resultados diagnósticos directamente por caso. Se verificaron 39 pruebas y el retorno en Chrome a tres tamaños con datos ficticios. Próximo paso: confirmar en 8051 ejecutado desde esta copia de jonathan. [Validación](../specs/055-accesos-integrados-cad/validation.md).

## Retorno al área clínica — 054 / 2026-12-18

Las entradas estudiantiles DAU y RAE y el listado de Ficha Clínica de docente y ADMIN incorporan el botón azul superior de retorno, compartido con Ficha del alumno. 72 pruebas Django y revisión Chrome ficticia a 1440/768/390 px correctas. Próximo paso: recargar y confirmar en la instalación habitual. [Validación](../specs/054-retorno-area-clinica/validation.md).

## Laboratorio Docker y PostgreSQL — 052 / 2026-12-11

Django 5.2.18 y PostgreSQL 17.12 arrancaron en Docker dentro de la VM Ubuntu 26.04. PT-05 aprobó la competencia por stock. La carga inicial tuvo fallos y el tramo configurado para 45 alcanzó un pico observado de 15. Se verificaron la recuperación de la sesión tras un corte de BD, el reenvío manual tras desconectar Chrome y una restauración en 27 s. [Guía](../qa/postgres/README.md) · [Resultados para el informe](borradores/LABORATORIO_DOCKER_POSTGRES_INFORME2.md) · [Validación y límites](../specs/052-laboratorio-docker-postgres/validation.md).

El 15 de diciembre se repitieron el arranque y las migraciones en un proyecto Docker ficticio. Los bloqueos de CPU impidieron completar la nueva medición. Próximo paso: iniciar las sondas periódicas de disponibilidad y cotejar una escritura autorizada tras restaurar en una VM estable.

El anexo A12 del Informe 3 conserva el reporte ZAP del 11 de diciembre (36 URL públicas) y el reensayo autenticado del 17 (58 URL por variante, con docente y estudiante ficticios). ZAP reprodujo la alerta de DOMPurify con 3.4.16 y dejó de registrarla con 3.5.1 en la copia candidata. La spec 053 incorporó 3.5.1 al proyecto y al ZIP de entrega. El laboratorio sirvió la versión incorporada con HTTP 200, huella coincidente con npm y 0 alertas altas en 58 URL. Próximo paso: revisar las alertas restantes con la configuración del piloto. [Validación 053](../specs/053-dompurify-351/validation.md). [Validación 052](../specs/052-laboratorio-docker-postgres/validation.md).

## Taller clínico, pauta y acceso de Ficha — 051 / 2026-12-10

Vista previa aislada en 8051. El docente genera y cierra invitaciones para un caso SIM; el alumno entra con alias y sin matrícula previa. Laboratorio compara exámenes y secuencia con la pauta después de emitir. En Ficha se escribe el código y la desactivación bloquea el caso y editor. Migración 0008 ensayada solo en copias ficticias y memoria. Próximo paso: revisión supervisada con Victoria. [Validación](../specs/051-taller-clinico-victoria/validation.md).


## Práctica clínica a partir de la revisión de Victoria — 050 / 2026-12-10

La demo 8025 ofrece búsqueda SIM en Laboratorio Clínico y Apoyo Diagnóstico. El alumno selecciona exámenes, tubos y secuencia antes de emitir. La orden y las etiquetas conservan la secuencia. Desactivar el código deja la ficha en solo lectura y bloquea cambios en servidor. Próximo paso: revisión del equipo con perfiles ficticios. [Validación](../specs/050-practica-clinica-victoria/validation.md).


## Descarga directa del RAE — 049 / 2026-12-10

**Descargar PDF** está disponible en 8025 desde el detalle y la vista de impresión de Enfermería. La usuaria confirmó el guardado del alumno. Se verificó la descarga con permisos y se revisó visualmente el PDF de una y tres páginas. Próximo paso: revisar la descarga desde 8025. [Validación](../specs/049-impresion-rae-cierre-dau/validation.md).


## Impresión de Enfermería y cierre flexible de Urgencia — 049 / 2026-12-10

La demo 8025 permite imprimir el RAE guardado y finalizar un DAU con un dato de cierre, un procedimiento o signos vitales. Chrome comprobó los flujos de alumno y docente sobre una copia de la demo y la suite registró 148 pruebas aprobadas y una omitida. Próximo paso: revisión del uso en 8025. [Validación](../specs/049-impresion-rae-cierre-dau/validation.md).


## Registro rápido de Enfermería — 048 / 2026-12-10

El prototipo RAE acepta códigos de práctica con prefijo SIM, permite cerrar con cuidados u observaciones y ofrece seguimiento docente por curso, estudiante y estado. Detalle de solo lectura con autor y fechas. La vista previa 8048 usa una copia ficticia con el caso `SIM-00000482-0`. Chrome verificó alumno y docente, 145 pruebas Django aprobadas y una omitida. Próximo paso: revisar con la usuaria y Victoria. [Validación](../specs/048-registro-rapido-enfermeria/validation.md).


## Paleta común de CliniTENS — 047 / 2026-12-10

Ficha, escalas, Balance hídrico, Apoyo diagnóstico y simuladores clínicos comparten los tokens de CliniTENS. Se conservaron los estados de riesgo y la identidad de FarmaTEF. Chrome verificó la ficha de Necesidades a 1440, 768 y 390 px y el foco de teclado en las escalas. La demo 8025 entrega el CSS nuevo. Próximo paso: revisar la ficha en la demo. [Validación](../specs/047-paleta-clinitens/validation.md).

## Demo integrada en localhost:8025 — 2026-12-10

Se preparó `.test-artifacts/demo-8025-integrada.sqlite3` mediante SQLite Backup API desde la demo ficticia anterior. En esta copia se aplicaron FarmaTEF 0011–0013 y UsuarioApp 0004 con `core.test_settings`. Se conservaron cursos, casos y fichas y se completó FarmaTEF con 364 productos con precio y ubicación, 13 muebles, 50 movimientos y 14 recetas, incluidas tres nuevas para practicar dispensación y rechazo. La base habitual de 8020 y la demo anterior se conservaron.

Arranque desde PowerShell con `.test-artifacts/iniciar-demo-8025.ps1`. Los accesos ficticios de docente, estudiante y administración se guardaron aparte en la carpeta ignorada. Integridad SQLite correcta. Se verificaron login por HTTP con las tres cuentas, nueve rutas autenticadas, denegación estudiantil en métricas y entrega del JavaScript del plano 3D. Próximo paso: probar con las cuentas de la demo la dispensación `DEMO8025-DISP`, descargar el ticket y revisar los casos clínicos disponibles. La prueba de arranque no recorrió formularios ni revisó visualmente los PDF.

## Integración local de la rama de Valentina — 2026-12-10

La rama local `jonathan` avanzó de `07030ae` a `21ed296` mediante `git merge --ff-only`. Incluye el candado de sala, precios, historial de inventario, plano 2D/3D, comprobante tipo ticket, logos y métricas FarmaTEF. Se conservaron las ediciones y archivos locales del Informe 2, con sus originales en `.test-artifacts/integracion-valentina-438f0f2a/original`. Las dos especificaciones 037 conservan sus rutas.

Verificación en Windows con Python 3.12.0, Django 5.2.18, allauth 65.19.7 y `core.test_settings`: `manage.py check` correcto; `makemigrations --check --dry-run` sin cambios; `manage.py test` con 141 aprobadas y una omitida por requerir PostgreSQL. Node 24.22.3 ejecutó las 17 pruebas JavaScript correctamente. Tailwind CLI 4.3.3 compiló en un archivo de prueba y confirmó las cuatro utilidades esperadas. Sin revisión visual nueva de navegador o PDF.

Próximo paso: revisar el circuito docente con datos ficticios. La migración FarmaTEF 0013 se ensayó en SQLite en memoria durante la suite; el estado del esquema de la base habitual de este equipo queda por verificar antes de usarla. No se ejecutaron scripts de carga, migraciones sobre datos habituales ni push.
## Formularios de movimientos — 046 / 2026-12-09

Registro y filtros rediseñados con paneles alineados, etiquetas superiores y cuadrícula adaptable. IDs únicos entre formularios. Nueve pruebas correctas y navegador de escritorio/móvil revisado. Prototipo 8021 actualizado. Ver specs/046-movimientos-presentacion/validation.md.

## Barra de acciones del inventario — 045 / 2026-12-09

Acciones superiores unificadas en una barra, regreso independiente y registro destacado. Revisión visual de escritorio y 390 px con fixture. Prototipo de revisión en 8021. Ver specs/045-barra-inventario/validation.md.

## Métricas ficticias — 044 / 2026-12-09

Carga autorizada de 44 movimientos educativos del catálogo APS de valita. Dashboard muestra 306 unidades vendidas, 144 dispensadas, 15 de ajuste y 327 medicamentos sin salidas. Respaldo y ensayo correctos. Ver specs/044-metricas-ficticias/validation.md.

## Métricas de medicamentos — 043 / 2026-12-09

Dashboard desde inventario con unidades vendidas, dispensadas, otras salidas y medicamentos sin salidas. Ranking por categoría y lista paginada. Doce pruebas correctas y revisión de navegador con fixture. Ver specs/043-dashboard-medicamentos/validation.md.

## Logos por área — 042 / 2026-12-09

Cápsula aportada incorporada en identidad compartida, accesos FarmaTEF y boleta aprobada. Catorce regresiones correctas y PDF renderizado. CliniTENS recibido e INACAP vectorizado, incorporados por área. Verificación visual y de PDF en 042. Ver specs/042-logos-identidad/validation.md.

## Comprobante tipo ticket — 041 / 2026-12-09

Descarga existente adaptada a 80 mm, folio y detalle por lote. Muestra ficticia renderizada y once regresiones correctas. Pendiente aceptación docente y recarga del servidor local. Ver specs/041-comprobante-ticket/validation.md.

## Plano de farmacia en dos vistas — 040 / 2026-12-09

La sala abre en 2D y permite consultar la distribución en 3D con los botones «Ver en 2D» y «Ver en 3D» al inicio de la sala. La perspectiva usa el kit Anatomy local y las medidas de la sala. El docente puede volver a la planta para arrastrar muebles. Ver [validación](../specs/040-plano-isometrico/validation.md). Pendiente la revisión del docente en la sala de práctica.

## Consulta de sala accesible — 039 / 2026-12-09

Corrección posterior solicitada: estante ampliado (SVG hasta 680px de ancho, sin tope anterior de 360px de alto), superficie propia y contenido debajo en consulta. Al desbloquear se recupera configuración lateral junto al plano como antes; frontal en fila siguiente durante edición y junto al plano durante consulta. CSS versionado evita caché del layout anterior. Verificados ambos modos a 1440/1920/390 con fixture, 27 regresiones y build correctos; ver detalle en validación 039. Esta preferencia posterior actualiza la ubicación del editor descrita en el párrafo histórico siguiente.

Por corrección solicitada: plano y frontal del mueble juntos arriba; editor docente debajo y completamente oculto mientras el plano está bloqueado. Desbloquear recupera controles. Consulta de compartimentos y selector estudiantil conservados. 27 regresiones correctas, build correcto y navegador docente/alumno con fixture a 1440/768/390; sin desbordes observados. [Evidencia y límites](../specs/039-sala-consulta-accesible/validation.md). Servidor habitual 8020 reiniciado. Sin cambios de datos/migraciones, commit/push/despliegue. Próximo: recargar la sala y revisar con docente; aceptación pendiente.

## Inventario APS de demostración — 038 / 2026-12-09

Por petición explícita, reemplazados los 109 medicamentos sin historia de valita por 363 presentaciones cotejadas con el PDF oficial entregado. Cada una tiene precio CLP ficticio, lote SIM/stock positivo y ubicación válida; 91/91/91/90 presentaciones en los cuatro estantes deslizantes. Muebles sin cambios. Respaldo/ensayo y aplicación atómica correctos; 363 entradas auditadas, integridad/check correctos. [Evidencia, respaldo y límites](../specs/038-inventario-demostracion-aps/validation.md). Servidor 8020 activo. Rutas y datos verificados en copia; navegador muestra login. Próximo: entrar y revisar catálogo/ubicaciones con docente; aceptación pendiente. Sin migraciones, commit/push/despliegue.

## Activación local 037 — 2026-12-09

Autorizada expresamente por la usuaria tras el error de columna plano_bloqueado. Respaldo consistente verificado y ensayo en copia privada correctos; 0012 ya aplicada, plan exclusivamente 0013, aplicación local e integridad/esquema/check correctos. Servidor activo en 127.0.0.1:8020 con core.local_runtime, sin aviso de migraciones pendientes. Navegador autenticado abre directamente configuración de sala sin el error. [Respaldo, comandos, límites y recuperación](../specs/037-control-plano-precios-movimientos/validation.md). Esta evidencia actualiza el estado histórico de migración pendiente indicado abajo. Próximo: revisión docente y prueba funcional de candado/precios/movimientos con datos ficticios; aceptación completa pendiente. Sin commit/push/despliegue.

## Candado, precio y movimientos — 037 / 2026-11-26

Implementado tras «autorizo»: candado persistente del plano con CAS/servidor; precio CLP en registro, columna y edición acotada; filtro por CLASIFICACIÓN del arsenal y Sin clasificar; historial paginado de movimientos, ingresos/ajustes/salidas con motivo, saldos, actor y vínculo a dispensación. Alta y consumo guardan historial en la misma transacción; reenvío de ajuste no duplica. Admin impide cambios directos de unidades y edición/borrado del historial. Comando de carga de arsenal usa alta auditada.

Migración FarmaTEF 0013 aditiva ensayada solo en memoria y `.test-artifacts/control037-qa.sqlite3`; 0012/0013 pendientes en base habitual, que no se abrió. Precio anterior queda sin informar; no se reconstruye historia pasada. Checks/cotejo/build y pruebas con core.test_settings correctos; navegador integrado agotó conexión a localhost y servidor QA se detuvo. Revisión visual y aceptación docente pendientes. Próximo: revisar UI y activar migraciones con autorización específica/respaldo verificado. [Evidencia 037](../specs/037-control-plano-precios-movimientos/validation.md). Sin commit/push/despliegue.

## Figuras de producción del Informe 2 — 037 / 2026-11-26

Arquitectura y comunicaciones se corrigieron según la transcripción docente. Los dos draw.io, SVG y PNG están en `output/informe2/diagramas-revision-docente`. Se cotejó el XML y se revisaron los PNG renderizados en Chrome. Próximo paso: confirmar con el equipo/profesor la inclusión en el Informe 2 y los servicios opcionales indicados en la [validación 037](../specs/037-diagramas-produccion-informe2/validation.md).

## Sala de farmacia — 036 / 2026-11-24

SAL-09: por solicitud de reproducir la imagen, la sala del inventario local quedó configurada a **11 × 9 m y 13 elementos**: cuatro estantes arriba, mesón debajo, pizarra izquierda, seis mesas en dos columnas/tres filas y Entrada inferior derecha. Sala inicialmente inexistente; se creó con versión 1, sin asignaciones de medicamentos previas. Respaldo consistente/verificado en `.test-artifacts/sala036-distribucion/`, ensayo en copia antes del guardado real, geometría cotejada exactamente, integridad y check correctos. No se trasladó ningún contenido de la fixture ni se modificó stock/recetas ni otras salas. Próximo paso: recargar Sala de farmacia y revisar la distribución con la usuaria/docente; los medicamentos se asignan desde la configuración existente.

Ampliación SAL-08: docente puede añadir una **Zona de entrada** desde «Añadir mobiliario o entrada», ajustar nombre/tamaño/posición/orientación y guardarla con el plano; el alumno la ve como referencia. Reutiliza tablas actuales, sin asignaciones de medicamentos ni frontal de mueble. 59 regresiones Django (una omitida), seis JS, check/cotejo/build e IAB docente/alumno correctos; guardado y lectura demostrados sobre fixture con esquema 0011. Se preparó 0012 de choices, SQL no-op, pendiente de aplicar en una futura operación autorizada; no bloquea el uso de la entrada. La base habitual no se tocó en esta ampliación. Evidencia y límites en validación 036.

Se reemplazó la vitrina de envases 033 por Sala de farmacia, un apartado de FarmaTEF con acceso docente desde portada, navegación e Inventario. Una sala por propietario del inventario; medidas, varios muebles de seis tipos, posición/orientación y compartimentos configurables. El docente asigna medicamentos registrados por ID y el alumno solo consulta. Stock derivado de lotes vigentes, cero conserva ubicación y ausencia de asignación se informa explícitamente. No hay reparto ficticio por alfabeto.

Después de dispensar correctamente, la práctica redirige automáticamente al localizador de esa dispensación propia: selector de productos realmente entregados, mueble en el plano y compartimento en vista frontal, con fondo descubierto. El localizador no descuenta stock. Conserva resultado/comprobante/etiquetas. La URL vieja de vitrina redirige a la nueva consulta; gráficos y recursos antiguos retirados. Permisos en servidor por área, propietario y matrícula; configuración y asignación usan versiones CAS y transacciones.

Verificación `.venv` Python 3.11.1/Django 5.2.18, Node 20.15.0 y `core.test_settings`: **128 Django (127 correctas, una omitida por PostgreSQL), 9 JS, check/cotejo/build correctos**. IAB: guardado de medidas, asignación y receta de dos productos con redirección automática; escritorio, 768 y 390 px sin desbordamiento. SVG Anatomy local, sin Three.js/WebGL ni paquetes nuevos. [Evidencia y límites](../specs/036-sala-farmacia/validation.md).

**FarmaTEF.0011_sala_farmacia aplicada a la base local tras «autorizo» de la usuaria.** Respaldo consistente/verificado de 819200 bytes en `.test-artifacts/sala036/db.sqlite3.before-sala036-20261124T162854540714Z`; SHA-256 y resultado en `respaldo.json`. El plan contenía exclusivamente 0011; aplicación correcta, tablas nuevas verificadas, `quick_check=ok` posterior y check Django sin incidencias mediante `core.local_runtime`, que omite `.env`. No se inspeccionaron filas ni credenciales ni medios. No se precarga una distribución: el docente configurará una sala vacía desde FarmaTEF → Sala de farmacia. Revisión ficticia separada en 127.0.0.1:8036, captura `.test-artifacts/sala035/alumno-dispensacion.png`. Sin commit/push/despliegue. Próximo paso: configurar sala y revisar con el docente; cambios locales 034 y trabajo paralelo 035-demo-render-gratuita preservados.

## Áreas docentes — 034 / 2026-11-19

Implementadas Farmacia, Enfermería y Ambos en el perfil MANAGER. ADMIN/superusuario eligen el área al crear cuentas y la cambian desde Usuarios → Cambiar área; el perfil personal la muestra sin permitir su edición. Inicio y navegación muestran solo los módulos habilitados. Middleware central deniega rutas directas GET/POST y PDF; medios clínicos, consultas de fichas y recetas también comprueban el área. Los estudiantes y permisos de propiedad/matrícula mantienen su comportamiento.

Cursos e importación siguen compartidos para preparar prácticas de farmacia y enfermería. La colaboración de recetas admite Farmacia/Ambos; cambiar el área retira el acceso en la siguiente petición y conserva relaciones y registros históricos.

Verificación con `.venv` Python 3.11.1/Django 5.2.18/allauth 65.19.7 y `core.test_settings`: 119 pruebas Django, 118 correctas y una omitida por PostgreSQL; 17 regresiones nuevas, seis JS, check, cotejo de migraciones y build correctos. Portadas por especialidad y formularios revisados en Edge con HTML renderizado a partir de datos ficticios. HTTP 8034 no conectó en los navegadores; no se afirma envío de formularios por navegador ni revisión móvil. [Evidencia y límites](../specs/034-areas-docentes/validation.md).

La usuaria autorizó respaldo y migración local después de las pruebas. Respaldo consistente `.test-artifacts/areas034/db.sqlite3.before-areas034-20261119T052603Z`, 811008 bytes, integridad correcta. `UsuarioApp.0004` aplicada únicamente a la base local mediante `core.local_runtime`, que omite `.env`; los docentes anteriores reciben Ambos. Sin inspección de filas, credenciales ni medios reales, sin despliegue ni commit/push. Rama `valentina` y trabajo local anterior preservados. Próximo paso: revisar el resultado con la usuaria/docente y clasificar quienes deban usar una sola área.


## Vitrina de farmacia para estudiantes — 033 / 2026-11-19

Se integró la maqueta aprobada en `/farmatef/practica/vitrina/`, con layout y fondo compartidos y acento jade. El alumno accede desde la navegación, su portada FarmaTEF, Mis recetas y el resultado de una dispensación registrada. Es una consulta opcional: no reserva ni descuenta stock. Curso matriculado e inventario del creador de recetas se validan en servidor; inventarios de distintos docentes se consultan por separado.

La vitrina usa medicamentos activos registrados y suma existencias de lotes vigentes. Cuatro muebles de 35 espacios, dos por vista, orden alfabético, módulos deslizables por arrastre/clic/teclado, agotados oscuros con X y cantidades al seleccionar. Lista de consulta alternativa y paginación interna de espacios con más de tres productos. Se indica la hora de consulta; Actualizar recarga las existencias.

Verificación con `.venv` Python 3.11.1/Django 5.2.18 y `core.test_settings`: 102 pruebas Django (101 correctas, una omitida por PostgreSQL), seis JS, check, cotejo de migraciones y build correctos. Navegador integrado a 1280/768/390: sin desbordamiento horizontal, selección de agotado, movimiento por clic y teclado, cambio de pareja y enlace contextual desde receta dispensada. [Evidencia y límites](../specs/033-vitrina-farmacia/validation.md).

Sin migraciones nuevas, commit/push ni lectura/modificación de base habitual o `.env`. Servidor QA 8033 con base nueva exclusivamente ficticia `.test-artifacts/vitrina033-qa.sqlite3`; no cambia la demo 8025. Próximo paso: revisión de la usuaria/docente en la instalación de trabajo. Arrastre real, movimiento reducido emulado y pruebas en otros motores pendientes.

## Integración de ramas — 2026-11-19

La usuaria autorizó integrar `jonathan` (`302a72a`) en `main`, publicar y actualizar su rama `valentina`. Se combinaron los documentos de ambas ramas. DAU incorpora la estructura nueva basada en tokens compartidos; los pasos docentes conservan los colores por área de `main` y las acciones adaptables de `jonathan`. El CSS distribuido se regeneró desde las fuentes combinadas.

Validación de integración con Python 3.11.1/Django 5.2.18 de `.venv` y `core.test_settings`, porque el target indicado en AGENTS está ausente. `check` sin incidencias, `makemigrations --check --dry-run` sin cambios, suite de las seis apps con 94 pruebas correctas y una omitida por requerir PostgreSQL. Cuatro pruebas JS y build Tailwind 4.3.3 correctos. La suite usó base en memoria. Revisión visual de la combinación pendiente. Los paquetes 026–028 creados independientemente conservan sus rutas e identificadores originales en el índice. Próximo paso de validación, recorrer DAU y los módulos docentes con la identidad por área.

## Portada de FarmaTEF — 028

La portada comparte identidad con CliniTENS y usa contenido de farmacia con acento jade. Las alertas sustituyen la guía en la columna derecha de la presentación. Tras revisar el exceso de espacio vacío, se compactaron título, alertas y herramientas. Los bloques de herramientas completos son enlaces. Por la preferencia más reciente de la usuaria, se muestran en 2×2 en escritorio, con iconos y textos ampliados, y una columna en móvil. Build y cinco pruebas pertinentes correctos, perfiles y conteos comprobados con datos ficticios. La usuaria aprobó guardar y subir la versión con herramientas en 2×2. Próximo paso de validación: recorrido de formularios en vivo. [Evidencia](../specs/028-portada-farmatef/validation.md).

## Identidad por área — 027

Se aplica la propuesta autorizada de azul profundo compartido, jade para FarmaTEF y azul intenso para CliniTENS. El inicio presenta las dos identidades y las rutas directas conservan su acento, incluso al mostrar errores de formulario. Se comprobaron build, contraste, rutas y pantallas ficticias de escritorio/móvil. La usuaria aprobó guardar y subir la combinación junto con la portada de 028. [Evidencia y límites](../specs/027-identidad-por-area/validation.md).

## Ancho de los módulos clínicos docentes — 032 / 2026-11-18

DAU, Enfermería, Laboratorio y Centro de Apoyo Diagnóstico usan el mismo ancho que la tabla de Estudiantes. Los bordes coincidieron a 1920, 1440, 768 y 390 px. La demo 8025 ya sirve el ajuste. [Validación](../specs/032-ancho-modulos-clinicos-docentes/validation.md).

Próxima revisión docente. Abrir los cuatro módulos desde el área clínica de la demo.

## Entrada de Urgencia con el patrón de Enfermería — 031 / 2026-11-18

La demo 8025 muestra el historial arriba, el buscador centrado y los pacientes SIM en tarjetas debajo. La entrada usa los componentes de Enfermería y se comprobó en la pestaña activa de Chrome. [Validación](../specs/031-dau-entrada-enfermeria/validation.md).

Próxima revisión: abrir un registro desde una tarjeta del DAU.

## Diseño compartido del DAU — 030 / 2026-11-18

El DAU estudiantil usa navegación y colores de CliniTENS. La entrada reúne búsqueda y pacientes ordenados por código, el registro organiza signos, procedimientos y cierre, y el historial distingue borradores de atenciones finalizadas. Chrome verificó las tres vistas a 1440, 768 y 390 px y el recorrido se ensayó sobre una copia 8025. [Validación](../specs/030-dau-diseno-compartido/validation.md).

Próxima revisión: abrir el DAU en la demo 8025 con el perfil de estudiante.

## Tres avances de ficha simulada — 029 / 2026-11-18

En la demo 8025, `FCE-APS028-01` quedó con 13/13 secciones resueltas y dos recontroles, pendiente de calificación. Los borradores `FCE-APS028-02` y `FCE-INT-03` quedaron con 6/13 y 3/13. Las tres fichas pertenecen al alumno ficticio existente. [Validación y respaldo](../specs/029-fichas-simuladas-progreso/validation.md).

Próxima revisión docente: abrir la ficha 4 en Estudiantes y buscar los borradores por código en Seguimiento en vivo.

## Inventario y prácticas APS en la demo — 028 / 2026-11-18

La demo 8025 tiene 364 productos con mínimos y existencias, 467 lotes nuevos simulados y 7 lotes previos. Las cinco recetas `APS028-01` a `APS028-05` se reparten entre Farmacia QA y Práctica clínica integrada. El curso clínico tiene cinco nuevos escenarios `SIM-APS028-01` a `SIM-APS028-05` para DAU, RAE, Laboratorio y CAD, con cinco actividades FCE y ejemplos de historial para el alumno ficticio. [Validación y respaldo](../specs/028-demo-aps-operativa/validation.md).

Próxima revisión docente: recorrer el retiro FOFAR `APS028-02` y su caso clínico `SIM-APS028-02`.

## Arsenal APS en la demo FarmaTEF — 027 / 2026-11-18

La demo local 8025 incorporó las 363 presentaciones del Arsenal APS 2024–2026. La carga agregó 359 y actualizó cuatro en sus registros originales. Se conservaron los siete lotes, el historial y la Solución de simulación. Las altas tienen mínimo 0 y están disponibles en el catálogo para registrar lotes. El inventario muestra 364 registros en las seis columnas existentes. [Validación, respaldo y recuperación](../specs/027-arsenal-inventario-demo/validation.md).

Próximo paso: revisión docente del inventario y de sus filtros en la demo local.

## Número de lote en mayúsculas — 026 / 2026-11-16

FarmaTEF y Django admin guardan las altas de lotes en mayúsculas y rechazan duplicados por medicamento aun si el lote registrado contiene minúsculas. La [validación aislada](../specs/026-lotes-mayusculas/validation.md) registra cinco regresiones. Próximo paso de revisión funcional: registrar un lote ficticio con letras mixtas y comprobar en inventario el número y el rechazo de una segunda alta. Los registros de la captura tienen vencimientos distintos y su conciliación requiere revisión individual.

## Precarga de demo integrada — 2026-11-16

La demo local 8025 tiene el curso «Práctica clínica integrada · Demo 8025», con cuatro casos publicados `SIM-INT-01` a `SIM-INT-04`, cuatro actividades `FCE-INT-01` a `FCE-INT-04`, pacientes y resultados ficticios. Incluye historiales de DAU, enfermería y laboratorio, revisiones de apoyo diagnóstico y fichas en distintas etapas. Se conservaron las cuatro recetas FarmaTEF previas y se añadió `qa025-admin` para revisar Usuarios.

La carga fue aditiva en `.test-artifacts/farmacia-025-fixture.sqlite3`, tras un respaldo SQLite con `quick_check=ok` en `.test-artifacts/qa-farmacia-025/demo-antes-precarga-integrada-20261116T032251046876Z.sqlite3`. El ensayo independiente pasó 49 comprobaciones de rutas, permisos, etiquetas y PDF con `core.test_settings`. Para recuperar el estado anterior, detener la demo y restaurar ese respaldo antes de reiniciarla. Los datos precargados pertenecen a esta demo local.

La pantalla estudiantil «Mis casos de práctica» muestra un aviso único cuando no hay casos publicados. Cada caso disponible tiene una tarjeta con su curso, resumen y accesos. Se verificaron ambas vistas con datos ficticios a 1440, 950 y 390 px.

## Retroalimentación de FarmaTEF — 025 / 2026-11-15

El ajuste visual de la portada docente apila las alertas arriba a la derecha en escritorio y encima de los módulos en móvil. Stock bajo se muestra en ámbar y vencimiento próximo en rosa. Se alinearon las acciones de las cuatro tarjetas y se comprobó la navegación con teclado.

Recetas dedica la columna principal al registro y deja la búsqueda por número a la derecha. Se puede ingresar un fragmento y abrir una de las coincidencias debajo de la lista. El acceso por número exacto desde el historial sigue abriendo el detalle.

Etiquetado actualiza la vista previa al elegir medicamento y lote o cambiar medidas y copias. La validación permanece en servidor. El flujo automático y un PDF de dos páginas para dos copias se verificaron con datos ficticios.

En la práctica estudiantil, cada selector muestra al lado la presentación y cantidad pedidas. Las opciones y la selección muestran la presentación, el lote, su vencimiento y sus existencias. La pista docente sigue disponible en el reintento. Verificado en escritorio y móvil con datos ficticios.

«Otro motivo» solicita una explicación breve que queda en el intento. Se aplicó la migración aditiva 0010 en la demo ficticia del puerto 8025 después de respaldarla. La revisión docente del texto se verificó en Chrome.

La portada docente abre las alertas filtradas en el inventario. El registro de medicamentos y lotes tiene su propia pantalla. Los estudiantes ven etiquetas Code 128 de sus dispensaciones y pueden usar los códigos en el selector de práctica. Validado localmente en `jonathan` con datos ficticios. Próximo paso: probar impresión y lector físicos, ejecutar el laboratorio en Docker e incorporar al notebook la exportación anotada de Roboflow. [Evidencia de pruebas](../specs/025-retroalimentacion-farmatef/validation.md).

## Comprobación de módulos y claridad de textos — ampliación 020

Por petición de conservar módulos existentes se compararon ramas remotas actualizadas y copia OneDrive. Los apartados tradicionales ya están implementados y se mantienen intactos. La prueba adicional en memoria creó curso/caso/código/paciente/resultado, consultó fichas y seguimiento y comprobó aislamiento; 66 regresiones correctas. Los contadores tradicionales no incluyen casos RAE/DAU/lab/CAD de simulación, por lo que Juan no incrementa esas métricas. No se conectaron ambos historiales. Se ordenó solo el paciente RAE y la guía de preparación: fieldsets, situación/antecedentes separados y “Falta preparar” en lugar de “Pendiente” ambiguo. Sin módulos/archivos funcionales nuevos ni migraciones. Evidencia y límites en validación 020; próximo: revisión del usuario, con los módulos tradicionales protegidos.

## Preparación clínica guiada — 020 / 2026-11-09

Tras el reporte de confusión en tarjetas, se sustituyeron enlaces dispersos por avance, siguiente paso y «Continuar preparación» por caso. Alta abre paciente; cada guardado continúa a Urgencia → Laboratorio → Apoyo diagnóstico → revisión/publicación, manteniendo un único caso autorizado. Publicados permanecen solo lectura, con instrucciones acordes. Se conservan requisitos de publicación actuales. Sin migraciones nuevas ni commit/push; cambios 019 intactos en `jonathan`. [Validación 020](../specs/020-preparacion-clinica-guiada/validation.md): 66 Django, cuatro JS, build y navegador con fixture/puente. Próximo: el usuario prueba el recorrido con su caso; aceptación pendiente.

## Petición actual — apartados clínicos y RAE / 2026-11-09

Se trabaja en `jonathan`, que ya sigue `origin/jonathan`; base `df23932`, árbol inicialmente limpio. No se cambió de rama ni se hizo staging, commit o push. La portada presenta, en el orden solicitado, Ficha Clínica Electrónica, Registro de Atención de Urgencia, Registro de Atención de Enfermería, Laboratorio Clínico, Centro de Apoyo Diagnóstico, Perfil Docente y Perfil Administrador. Reutiliza los módulos y accesos existentes, incluida la ficha para demostración docente; no se crearon ingresos paralelos.

El usuario confirmó una primera versión propia de RAE: búsqueda de paciente SIM publicado de un curso matriculado, cuidados y observaciones, borrador parcial, finalización de solo lectura e historial propio paginado. `AtencionEnfermeria` conserva registros separados de DAU/Kardex, un borrador por alumno/caso y guardados condicionales por versión. El paciente y la publicación se comparten con el caso existente. La portada explica dónde crear casos y completar pacientes; la preparación RAE reutiliza validación SIM y conserva los demás bloques.

Pasaron check/cotejo, 61 pruebas Django (14 RAE), cuatro JS y build Tailwind. Matriz de portada: 35 opciones/25 destinos permitidos, cinco perfiles ficticios. Navegador Chrome a 1440/768/390: orden, ancho, búsqueda/errores, guardado, dos pestañas, cierre, historial y nueva atención; transporte por puente de pruebas stdio porque loopback estaba bloqueado. No se valida red HTTP real, zoom 200%, otros motores ni aceptación clínica. [Spec/alcance](../specs/019-apartados-area-clinica/spec.md), [validación](../specs/019-apartados-area-clinica/validation.md), [capturas y reporte](evidencias/019-apartados/navegador.json).

En esta copia no están `.venv` ni el target anterior. Se instaló `requirements.txt` sin cambiar versiones en `.test-artifacts/clinica-019-env` con Python 3.12.0. La migración nueva `CliniTensSimulacionApp.0007` solo se aplicó a memoria y a una fixture nueva en `.test-artifacts`; no se abrió `.env`, base habitual ni medios. **Para usar RAE en la instalación habitual falta revisar/aplicar 0007 con respaldo y autorización para ese destino.** Próximo paso: revisión del usuario y preparación de ese entorno; commit/push quedan para su solicitud posterior.

## Petición actual — DAU, laboratorio y Centro de Apoyo Diagnóstico / 2026-11-05

La solicitud 017 distingue procesos. DAU conserva signos vitales, procedimientos y cierre. Laboratorio permite órdenes con muestra/tubo, registro tubo a tubo y etiquetas educativas imprimibles. Centro de Apoyo Diagnóstico reemplaza el Kardex en la experiencia vigente y separa resultados ficticios de laboratorio, imagen, ECG e informes; el historial/modelos Kardex anteriores se conservan sin reutilizarlos. Migración 0005 creada y aplicada solo a memoria mediante `core.test_settings`; la base habitual no se migró. `manage.py check` y `makemigrations --check --dry-run` pasan. Navegador, impresión física, matriz de permisos y revisión docente/estudiante siguen pendientes. Ver [spec 017](../specs/017-flujos-dau-laboratorio-cad/spec.md).

La solicitud 018 amplía el laboratorio a un flujo de tres pasos (paciente SIM, exámenes y resumen), emisión de orden con snapshot, PDF, etiquetas por tubo e historial propio. La migración 0006 se aplicó en la base local tras crear y verificar el respaldo `.test-artifacts/lab-018/db.sqlite3.before-20261105`; la base recibida/producción no se modificó. Los checks técnicos pasan; revisión visual, docente y de impresión pendiente. Ver [spec 018](../specs/018-flujo-laboratorio-por-pasos/spec.md).

## Colaboración con GitHub — 2026-11-03

El usuario solicita subir el proyecto a `jonathancerda123/Farmatef-Clinitens` para trabajar desde dos equipos. Quedan autorizados la inicialización de Git, el primer commit y su publicación en ese repositorio; sin despliegue ni operación sobre la base recibida. Se comprobó que el remoto está vacío y es público. La carpeta local ya se inicializó con rama `main`; las menciones posteriores a ausencia de `.git` conservan el contexto histórico de 006.

Se amplió `.gitignore` y se añadió [la guía de colaboración](COLABORACION_GITHUB.md). La revisión del índice preparado contó 699 archivos y cero coincidencias con las rutas excluidas de configuración privada, base, medios, entornos, dependencias y temporales. Una búsqueda estática de patrones de secretos en archivos candidatos solo señaló dos valores ficticios de pruebas; no equivale a una auditoría exhaustiva. No se abrieron `.env`, bases ni medios. Se detectó whitespace preexistente en archivos incluidos, conservado sin reformatear. No se ejecutaron pruebas funcionales porque este cambio solo prepara versionado y documentación.

Se creó el commit inicial local `ae32dfa`. El primer intento de push quedó esperando y se interrumpió; el reintento no interactivo confirmó que Git no dispone de autenticación utilizable: `unable to get password from user`. La conexión de GitHub de la aplicación sí tiene permisos, pero esa sesión no autentica automáticamente el Git de Windows. No se ha confirmado publicación. Próximo paso: ejecutar `git push -u origin main` en una terminal interactiva y completar el inicio de sesión de GitHub; comparar después el commit local con el remoto. A continuación, clonar en el segundo equipo y preparar allí el entorno conforme a la guía. No compartir contraseñas ni tokens en el chat.

| Campo | Estado actual |
|---|---|
| Producto | CliniTENS: aplicación web para gestionar actividades, registros, usuarios y resultados de una organización. Incluye FarmaTEF para procesos de inventario y dispensación simulada. |
| Fase | Desarrollo de un prototipo funcional para revisión de usuarios y responsables del negocio. |
| Alcance técnico | El alcance vigente está descrito en la [especificación de FarmaTEF](../specs/005-farmatef-mvp-informe2/spec.md). |
| Capacidades existentes | Cuentas, perfiles, permisos, actividades, registros estructurados, revisión y publicación de resultados. |
| FarmaTEF implementado | Inventario ficticio, recetas multimed, casos asignados a curso, respuestas individuales y despacho FEFO simulado con stock atómico. |
| FarmaTEF pendiente | Comprobantes, etiquetas, pruebas funcionales y revisión visual/educativa del flujo estudiantil. |
| Integración externa | No implementada. No hay conexión con farmacias, sistemas clínicos, proveedores de identidad ni servicios de IA. |
| Verificación del incremento actual | `check` y cotejo de migraciones limpios con settings de prueba; no se ejecutaron pruebas funcionales ni navegador para el recorrido estudiante. |
| Entorno de desarrollo | El intérprete Python configurado para las dependencias actuales apunta a una instalación inexistente en este equipo. |
| Datos | Las pruebas y demostraciones deben usar registros ficticios. No se inspeccionaron ni modificaron `.env`, la base de datos recibida o los archivos de `media/`. |
| Siguiente hito | Completar un recorrido demostrable de inventario y dispensación simulada, validar reglas y permisos con usuarios responsables y registrar su aceptación y los pendientes. |

## Petición actual — DAU según referencia visual / 2026-11-04

Se reorganizó la pantalla DAU para aproximar las capturas compartidas: entrada por código ficticio, ficha de paciente, cuadrícula de signos, procedimientos cronológicos, cierre DAU, historial e impresión/PDF. Identidad del funcionario proviene de la sesión. PAM e IMC se recalculan en servidor; los datos permanecen marcados como simulación. [Spec 015](../specs/015-dau-flujo-visual/spec.md).

La migración `CliniTensSimulacionApp.0003` se generó y aplicó únicamente en la base SQLite en memoria de `core.test_settings`. **No se aplicó a la base local normal**; antes de usar el formulario DAU allí, revisar el plan, crear respaldo en `.test-artifacts/backups/` y ejecutar la migración. Pasaron `manage.py check`, cotejo de migraciones y carga de cuatro plantillas/resolución de rutas en settings aislados. No se ejecutaron pruebas funcionales, no se generó/revisó PDF ni se usó navegador; aceptación visual y pedagógica pendiente.

## Petición actual — accesos docentes diferenciados por módulo / 2026-11-04

Las tarjetas docentes ya no llevan a una misma ruta: DAU, laboratorio y Kardex tienen páginas de preparación distintas. Cada página permite editar únicamente su bloque en casos borrador de cursos visibles; los casos publicados se muestran en solo lectura. La DAU docente permite mantener identidad sintética SIM y escenario; laboratorio mantiene contexto de solicitud; Kardex mantiene actividades por línea. No se cambió el esquema. Pasaron `manage.py check`, cotejo de migraciones y carga/reverse de páginas/rutas con `core.test_settings`. No se corrieron pruebas funcionales, no se verificaron accesos por petición HTTP ni se revisó navegador. Aceptación visual/funcional pendiente. Ver [spec 016](../specs/016-modulos-clinicos-separados/spec.md).

## Petición actual — DAU, laboratorio y Kardex / 2026-11-04

La usuaria pidió implementar los tres módulos pendientes de la portada. Se añadió `CliniTensSimulacionApp`, con casos ficticios vinculados a cursos, preparación docente, práctica por etapas DAU/laboratorio/Kardex, intentos aislados por estudiante e historial de eventos Kardex. La cuarta tarjeta de administración de módulos permanece pendiente. [Spec 014](../specs/014-simuladores-clinicos/spec.md), [plan](../specs/014-simuladores-clinicos/plan.md), [tareas](../specs/014-simuladores-clinicos/tasks.md), [validación](../specs/014-simuladores-clinicos/validation.md).

Pasaron `manage.py check`, `makemigrations --check --dry-run`, carga de plantillas y resolución de rutas. Las migraciones se probaron en memoria y después se aplicaron a la base local tras guardar una copia en `.test-artifacts/backups/db.sqlite3.pre-simulaciones-20261104.bak`; `showmigrations` confirma ambas. No se inspeccionaron los registros. No se ejecutaron pruebas funcionales ni revisión de navegador. Próximo: actualizar la página de gestión y confirmar el flujo; luego revisar con la docente.

## Petición actual — 006, modales / 2026-10-21

Paquete documental revisado; el usuario autorizó después «ya revisé, puedes implementar». Se aplicó 04-implementar con comprobaciones del plan. [Spec](../specs/006-modales-tailwind4/spec.md), [plan](../specs/006-modales-tailwind4/plan.md), [tareas](../specs/006-modales-tailwind4/tasks.md) y [validación](../specs/006-modales-tailwind4/validation.md) actualizados. Aceptación funcional final pendiente.

Implementado: centrado y límites de scroll explícitos en cuentas; pacientes usa diálogo nativo tras reproducir foco detrás del overlay, con cierre siempre disponible y protección contra respuestas antiguas. Componente/helper compartido sin consumidor localizado intactos. No cambiaron backend, modelos, permisos, dependencias ni datos recibidos.

Esta carpeta no contiene `.git`: no hay rama/commit ni limpieza verificables; se compararon únicamente copias propias de los archivos editados. El launcher target volvió a fallar. 006 se comprobó con Python instalado 3.12.0 y paquetes del target, `core.test_settings` y fixture nueva en `.test-artifacts`; no se repararon entornos ni se valida 005 con esos resultados.

Resultados: check, 35 pruebas Django, 9 JS y build Tailwind 4.3.3 correctos; 21 GET/cuatro POST de permisos con resultados esperados. Navegador 1440/768/390, cierre/foco y scroll interno; regresión móvil de portadas, ingreso a ficha e inventario. T-006-06 parcial: quedan zoom real 200% y emulación de movimiento reducido. Próximo paso: completar esas comprobaciones y revisión funcional del usuario. El alcance/autorización y pendientes de FarmaTEF 005 siguen separados.

## Estado de FarmaTEF

Recetas incorpora búsqueda, historial, líneas múltiples (hasta 10), despacho parcial docente y práctica estudiantil asignada a cursos. La clave de falsificación/vencimiento se reserva a docentes; el estudiante recibe pistas y retroalimentación después de responder. Solo una respuesta correcta de dispensar en receta válida descuenta stock por FEFO atómicamente; otras respuestas no cambian existencias. El historial ofrece eliminar recetas sin actividad; las que tienen respuestas o dispensaciones se conservan. La spec 012 añade docentes colaboradores por curso con acceso limitado a recetas FarmaTEF; migración 0008 aplicada a la base local después de un respaldo. `manage.py check`, el cotejo de migraciones, carga de plantillas y rutas pasan con `core.test_settings`; la revisión de navegador y pruebas funcionales siguen pendientes. Detalles: [spec 009](../specs/009-historial-entrega-parcial/validation.md), [spec 010](../specs/010-practica-estudiantil-recetas/validation.md), [spec 011](../specs/011-eliminar-recetas-sin-actividad/validation.md) y [spec 012](../specs/012-docentes-colaboradores-farmatef/validation.md).

El 2026-11-03 se añadieron cinco recetas técnicas no clínicas multimed a la base local (`DEMO-MULTI-*`), dos medicamentos y una unidad por línea, sin alterar lotes ni existencias. Respaldo previo: `.test-artifacts/recetas-011/db.sqlite3.before`.

La spec 011 agrega eliminación docente de recetas sin respuestas ni datos de entrega. No cambió el esquema ni se eliminaron registros de la base durante la implementación; la revisión del botón en navegador sigue pendiente.

La spec 012 agrega asignación y revocación de colaboradores para que Alexandra pueda acceder a las recetas del curso autorizado por su responsable. La migración `CliniTensDocenteApp.0008` se aplicó después del respaldo `.test-artifacts/recetas-012/db.sqlite3.before`. Próximo paso: agregar a Alexandra desde el detalle del curso y revisar su historial.

La spec 013 agrega Etiquetado desde la portada FarmaTEF. La vista prepara una etiqueta de un lote accesible, con dimensiones y copias acotadas; no persiste ni modifica stock y no requiere migración. La pantalla se ajustó a la referencia aportada: formulario y datos a la izquierda, vista previa y controles a la derecha, cuatro presets y medidas editables. Tras las capturas de la usuaria se aclaró que medicamento es el producto y lote la partida; el selector destaca número de lote, vencimiento y stock y filtra las partidas según el medicamento seleccionado. Un reporte de selectores vacíos identificó que los widgets personalizados habían perdido sus `choices`; se restableció la vinculación campo/widget y se comprobó sin consultar los registros de inventario. La relación también se valida en servidor. Los mínimos son 40×30 mm para evitar recortes. `manage.py check`, cotejo de migraciones, vínculo de opciones y resolución de plantilla/ruta pasan tras esta corrección. No se ejecutaron pruebas funcionales ni se pudo completar la revisión visual automatizada porque la herramienta no identificó con confianza la URL activa; no se interactuó con páginas. Pendiente calibrar con impresora; se solicita imprimir al 100% y medir una copia antes de usar el tamaño.

El primer incremento permite a usuarios autorizados registrar medicamentos y lotes de demostración, consultar existencias y ver alertas calculadas desde el stock mínimo y las fechas de vencimiento almacenadas.

El siguiente recorrido propuesto es localizar una receta ficticia, validar productos y cantidades, seleccionar lotes disponibles, confirmar la operación y actualizar el inventario en una transacción atómica. Si ocurre un error, no debe quedar un descuento parcial ni generarse un comprobante que indique éxito.

Los comprobantes y etiquetas deben indicar que corresponden a una operación simulada. El prototipo no debe utilizarse para dispensar medicamentos reales ni para tomar decisiones clínicas. La generación asistida por IA tampoco está implementada; cualquier integración futura requiere revisión de privacidad, costos, seguridad y aprobación del contenido antes de mostrarlo a usuarios.

## Preparación para una entrega funcional

Antes de acordar una entrega con una organización usuaria, se deben definir:

- Los perfiles que usarán cada función y los permisos asociados.
- Las reglas de catálogo, lotes, vencimientos, recetas, sustituciones y dispensación.
- El historial que se debe conservar y cómo se corrigen errores operativos.
- Los criterios de aceptación que permitan demostrar cada flujo.
- El entorno de demostración, respaldo, recuperación y responsables de aprobación.
- Los indicadores de servicio que realmente se medirán.

La entrega se considerará aceptada cuando las personas responsables revisen los criterios acordados y quede registrada la evidencia de lo que funciona y de lo que permanece pendiente. No hay fecha de entrega comprometida en este documento.

## Riesgos y decisiones pendientes

- El intérprete Python indicado no inicia; hasta contar con un entorno válido, el código actual no está verificado.
- La migración `0001_initial` requiere cotejo automático y aplicación de prueba en una base ficticia aislada.
- Las reglas operativas de recetas, cantidades, sustituciones, lotes, vencimientos y dispensación deben acordarse con usuarios responsables.
- Deben definirse los permisos de administración del catálogo, autorización de dispensación y acceso al historial.
- Los indicadores de servicio, disponibilidad y rendimiento no se han medido ni constituyen compromisos.
- El prototipo aún no está preparado para almacenar o procesar información real; faltan verificaciones técnicas y operativas.

## Reglas para reanudar

- Inspeccionar archivos y estado del proyecto antes de editar.
- Distinguir requisitos acordados, propuestas, implementación y validación.
- Usar datos ficticios en pruebas y demostraciones.
- No leer secretos, datos de la base local ni contenido de `media/`.
- Aplicar permisos en el servidor y verificar también las rutas directas.
- Registrar comandos y resultados únicamente después de ejecutarlos.
- Antes de migrar un entorno persistente, documentar respaldo, migración y recuperación.
- No desplegar, modificar producción, hacer commit/push ni eliminar historia sin autorización explícita.

## Referencias internas

- [Definición del producto](PROYECTO.md)
- [Arquitectura](ARQUITECTURA_BASE.md)
- [Trazabilidad](TRAZABILIDAD.md)
- [Entorno, verificación y recuperación](ENTORNO_Y_VERIFICACION.md)
- [Revisión de preparación operativa](VALIDACION_PREPRODUCCION.md)


## Carga autorizada de catálogo Vademécum 2023 — 2026-10-31

Tras revisar la tabla extraída de las fichas pp. 8–55, el usuario confirmó la base habitual y la cuenta valita, e indicó «Solo preparar cantidades; no crear lotes todavía». Se verificó exclusivamente identidad/rol activo de valita, esquema/migración y catálogo/lotes necesarios para esta operación, sin leer contraseñas, .env ni media. La autorización puntual permite esta carga en la base habitual; no habilita otras lecturas o migraciones.

Se crearon 109 medicamentos bajo valita (cuenta activa ADMIN/superusuario). El catálogo estaba vacío: no se actualizaron existentes. Para nombres repetidos se añadió concentración y forma al nombre, conforme a la restricción existente por responsable, sin cambiar modelos. Datos ausentes o contradictorios no se completaron: Diclac conserva concentración vacía y Tronsalan forma vacía, con evidencia en manifiesto. Los 11 suplementos no se cargaron.

Las cantidades ficticias de 1 a 40 (2.465 unidades propuestas para medicamentos) permanecen solo en el archivo de preparación. No se crearon lotes ni vencimientos ni códigos de barras. El stock mínimo conserva el valor predeterminado del modelo (0); el stock de los nuevos medicamentos es 0. No se modificó código, configuración, dependencias ni migraciones.

Plan, recuperación, preparación y manifiesto con IDs/páginas/notas: `output/farmatef/vademecum-2023-plan-carga.json`, `vademecum-2023-preparacion.md`, `vademecum-2023-preparacion.json` y `vademecum-2023-carga.json`. Respaldo SQLite previo en `.test-artifacts/farmatef-vademecum-2023/` (ruta exacta en manifiesto); no compartirlo como artefacto público.

Comandos ejecutados mediante bloques Python por stdin con `C:/Users/jonat/AppData/Local/Programs/Python/Python312/python.exe`, paquetes del target por sys.path: inspección acotada SQLite en modo lectura; `settings.configure` mínimo para auth/contenttypes/FarmaTEFApp sin importar settings normales ni core.test_settings; `full_clean` de los 109 modelos; respaldo SQLite e integrity_check; ensayo de las 109 altas en transaction.atomic con rollback obligatorio; carga atómica; reapertura y comparación de campos/autor/valores predeterminados; cotejo de lotes antes/después mediante instantánea y SHA-256; integrity_check final. Resultados correctos, 109 altas, 0 actualizaciones, lotes 0 antes/0 después. Python 3.12.0, Django 5.2.18. Launcher target sigue roto; no se reparó.

Límites: no se ejecutó navegador, URLs ni suite funcional completa; esta verificación respalda la carga de datos, no certifica permisos de vistas ni dispensación/descuento. No hubo migraciones, despliegue, commit/push. Próximo paso: revisar catálogo visible con valita; antes de cargar otro PDF comparar los cuatro campos y reportar nuevos/existentes/diferencias, sin sobrescritura automática ni cambios de lotes/existencias. Crear lotes o probar descuentos requiere una solicitud posterior.

2026-11-10: por petición del usuario se cambió la marca compartida, su etiqueta accesible, el pie y el título de Inicio a «FarmaTEF y CliniTENS». Sin cambios en nombres funcionales/rutas de módulos. Check Django y prueba existente homeApp correctos; Chrome ficticio a 1440/390 sin desbordamiento y captura móvil inspeccionada. Sin migraciones ni commit/push.

2026-11-10: el usuario autorizó explícitamente crear el commit y publicar este avance en origin/jonathan, con el mensaje «Agrega registro de enfermería y preparación guiada de casos clínicos». El merge a main queda pendiente de revisión. Se verificaron nuevamente 66 pruebas Django, cuatro JavaScript y cotejo de migraciones. La publicación de código no aplica la migración 0007 a otras instalaciones ni comparte la base ficticia de prueba; preparar respaldo y migración allí antes de usar RAE. Las menciones previas a ausencia de commit/push describen los cierres anteriores a esta autorización.

2026-11-10 — Spec 021: usuario autorizó utilizar datos originales y cuentas adicionales de prueba. Fuente respaldada en lectura; destino operativo db.sqlite3 en la carpeta actual, sin reemplazar base previa. 10 cuentas y registros originales conservados, tres nuevas temporales sin superusuario, sin cambiar contraseñas/estados originales. Migración 0007 ensayada y aplicada al destino. Inicio local en 8020 con core.local_runtime, sin .env/test_settings; demo 8019 independiente. Credenciales/inventario privados en .test-artifacts/original-021/accesos-locales.txt. Check, login/alta/búsqueda/activación/perfil/cambio de password y 66 regresiones correctas con límites en validación 021. Medios no copiados; siguiente paso: usuario inicia sesión, cambia su contraseña temporal y prepara curso/caso de prueba propio. No commit/push de este incremento.

2026-11-10 — Spec 022: inicio simplificado a dos accesos grandes FarmaTEF/CliniTENS, actividad debajo y destino de farmacia estudiantil específico. Selector de medicamento con buscador integrado en etiquetas/lotes/recetas, metadatos, teclado y filas dinámicas, conservando select nativo/POST/validación y lotes dependientes. Usuario confirmó el patrón. 70 Django, cuatro JS existentes, build y navegador ficticio con límites documentados. Sin migraciones ni cambios en datos originales; preservar 021. Próximo: usuario recarga inicio y prueba búsqueda en 8020. No commit/push.

2026-11-10 — Spec 023: el docente prepara los productos y lotes; cada alumno inscrito busca en el inventario del autor, selecciona un lote por línea y puede imprimir la etiqueta de su propia dispensación. 75 pruebas Django y recorrido Chrome/PDF con datos ficticios. Próximo paso: probar con Docente de prueba y Alumno de prueba una receta válida y otra sin stock suficiente.

2026-11-10 — Se reorganizó la práctica estudiantil en tres pasos. El motivo aparece al elegir rechazo y el resultado ofrece la etiqueta como acción principal. Revisado en Chrome con datos ficticios en móvil y escritorio.

2026-11-11 — Spec 024: FarmaTEF genera el comprobante PDF de una dispensación simulada, admite dosis e indicaciones ficticias por línea, busca lotes por código de barras y conserva dos intentos. Validado con base ficticia y PDF rasterizados. Próximo paso: respaldar la base habitual, aplicar la migración y probar una receta nueva en el servidor del puerto 8020.

2026-11-24 — Informe 2: verificación académica de `302a72a` en Windows con datos ficticios. Django registró 94 aprobadas y una omitida por requerir PostgreSQL. JavaScript registró nueve aprobadas. Se comprobaron validación de inventario, reversión de fallo interno, permisos por URL, comprobante PDF, etiqueta y recuperación de una copia SQLite. Las 90 navegaciones medidas fueron inferiores a 3 s. A 20 sesiones HTTP se observó un error 500 y latencias sobre el umbral. Próximos ensayos: instalación en Ubuntu, competencia por stock en PostgreSQL y piloto con docente y estudiantes. [Resultados y protocolo para ES2](borradores/RESULTADOS_PRUEBAS_INFORME2.md).

2026-11-24 — Continuación del Informe 2: ejecución web de 302a72a con Ubuntu 26.04.1 LTS en VirtualBox y Python 3.12.16. Aprobadas las 90 navegaciones individuales frente a la referencia de 3 s. A 20 sesiones HTTP hubo 10 respuestas válidas sobre 3 s y un HTTP 400. Se verificaron la dispensación, la etiqueta, el comprobante y los accesos no autorizados. Sigue pendiente la competencia por stock en PostgreSQL y el piloto con usuarios. [Comparación de resultados](borradores/RESULTADOS_PRUEBAS_INFORME2.md#resultados-en-ubuntu-y-comparación-con-windows).

2026-12-18 — Spec 037: se prepararon cuatro páginas draw.io (CO-01, TC-01, IC-01 y AR-01) con la retroalimentación docente del 5 de diciembre, una justificación de infraestructura y la actualización base Route 53 a USD 74,12/mes. Se verificaron las referencias XML y se abrió CO-01 en diagrams.net. Queda pendiente revisar las otras tres páginas a escala de informe, exportar PNG e incorporar las figuras al informe para aceptación docente. Ver specs/037-diagramas-produccion-informe2/validation.md.

2026-12-20 — Sincronización y activación local de Jonathan. Por autorización explícita, `jonathan` avanzó de `f8ac2ef` a `1a0531c` con seis commits de Valentina y se publicó en `origin/jonathan`. Las ediciones previas se conservaron localmente, con respaldo Git. El índice de specs mantiene las numeraciones paralelas de ambos equipos.

Se revisó el plan con `manage.py migrate --plan --settings=core.local_runtime` y se respaldó SQLite mediante la API de backup en `.test-artifacts/migraciones-jonathan/20261220T154436Z/db.sqlite3.before` (1.019.904 bytes). La copia de ensayo y la base habitual pasaron las nueve migraciones: simulación 0008, FarmaTEF 0010–0016 y UsuarioApp 0004. `quick_check` y `foreign_key_check` correctos antes y después, sin migraciones pendientes. El manifiesto privado `respaldo.json` del mismo directorio conserva el plan, SHA-256 y resultado del ensayo. El check Django no registró incidencias. En el código integrado, `core.test_settings` ejecutó 176 pruebas Django (175 correctas, una omitida) y el cotejo de migraciones no detectó cambios. Intérprete: `.test-artifacts/clinica-019-env/Scripts/python.exe`, Django 5.2.18.

La recuperación requiere detener escritores, preservar los cambios posteriores y restaurar código y base de forma coordinada. Próximo paso: revisar los recorridos de [taller clínico](../specs/051-taller-clinico-victoria/spec.md), [inventario compartido](../specs/055-inventario-compartido/spec.md) y [eliminaciones protegidas](../specs/060-eliminaciones-gestion/spec.md) en una instalación autorizada. La revisión visual y aceptación de usuario quedan pendientes.

2026-12-20 — Publicación autorizada de los cambios locales en `jonathan` y `main`. Antes del commit se comprobó que ambas ramas remotas partían de `1a0531c`. Se repitieron las 176 pruebas Django (175 aprobadas, una omitida) con `core.test_settings` y nueve pruebas JavaScript (mensajes, modal de pacientes y compilación), todas las ejecutadas correctamente. El CLI Tailwind 4.3.3 generó una hoja CSS idéntica a la versionada (SHA-256 `cf3d33a31add554bc28c1f3a6a646cc870676bae750ce581d8ceb3e0781a7fa5`); se cotejó asimismo DOMPurify 3.5.1 con el hash documentado en la spec 053. Se publican los archivos de código, QA y documentación de los avances locales. Los respaldos y datos locales permanecen ignorados. Próximo paso: revisión académica y visual de las funcionalidades integradas; el laboratorio PostgreSQL conserva su procedimiento de prueba independiente.

2026-12-20 — Render: integración de main 49912e2 en codex/pruebas-render desde fb55bdb, preservando configuración y 22 commits propios. Validación local aislada: 180 Django (179 aprobadas, una omitida), 11 de configuración Render, 17 JS y build Tailwind correctos; sin nuevas migraciones. [Validación](../specs/035-demo-render-gratuita/validation.md). Próximo paso: despliegue manual autorizado y revisión de acceso.

## Recuperación de adjuntos demo Render — 061
Preparada y autorizada la recuperación sin borrar relaciones/main ni contratar servicios. Copia local privada de ocho originales verificada. Storage clínico privado PostgreSQL limitado a la demo, migración 0009 aditiva con snapshot clínico previo, rutas para recuperar archivo faltante y health de versión. Suite 187 (186 correctas/una omitida), 11 Render, 4 JS; build correcto. Ver specs/061-adjuntos-individuales/validation.md. Próximo paso: desplegar mismo servicio Free, comprobar proceso efectivo, recuperar nueve rutas y verificar miniaturas/confirmación cancelada conservando diez asociaciones.

Cierre 061: corrección funcional 07182cc Live en el mismo servicio Free. Nueve rutas de adjuntos recuperadas, seis/cuatro asociaciones conservadas, miniaturas revisadas y confirmaciones canceladas sin borrar. Ocho originales respaldados privadamente; siete copias descargadas desde Render coinciden en SHA-256, incluidos ambos videos; dos fotos Roberto mantienen respaldo original y recuperación visual, sin copia remota adicional por fin de sesión. PostgreSQL almacena los adjuntos privados por fragmentos; persiste tras despliegue pero conserva vencimiento Free. Main intacta, sin gastos ni servicios nuevos. Evidencia y límites en specs/061-adjuntos-individuales/validation.md; mantener copia local y revisar en el uso docente.

061 visual: preparada uniformidad de adjuntos en tarjetas, miniaturas/iconos 80 px, títulos legibles, nombres originales conservados y botones alineados. Quince pruebas correctas, build y medidas 1280/390 sin desborde. Sin cambios de base, archivos ni main; publicación en rama Render y revisión pública pendientes. Ver validation.md de 061.

061 visual publicada: commit 6958ac8 Live en Render, misma instancia gratuita, sin migraciones ni cambios en datos/main. Tarjetas uniformes, iconos/vistas previas, nombres legibles y pies alineados; 15 pruebas y build correctos. Revisión de maqueta/medidas realizada; sesión de Render caducó al refrescar, por lo que queda pendiente confirmar visualmente el caso autenticado. Próximo paso: iniciar sesión y revisar la sección Adjuntos actuales.


062: filtros de usuarios implementados en checkout aislado Render, sin publicar. Seis pruebas focalizadas y suite 197 (196 correctas/una omitida), build correcto; revisión de plantilla ficticia 1280/390 sin desborde. Pendiente autorización de publicación para este nuevo alcance y revisión autenticada. Sin modificar main ni datos. Ver specs/062-filtros-usuarios/validation.md.

062 publicada: cab7d60 Live en el mismo servicio Render Free, sin migraciones ni cambios en main/datos. Copia previa de adjuntos conservada según log. Sesión caducada: queda pendiente revisión autenticada de los filtros. Ver validación 062.

063: preparada retirada visual de leyenda repetida del inventario, conservando las observaciones originales y registros. Cuatro casos de renderizado correctos; publicación y revisión autenticada pendientes.

063 cerrada: c9c1df5 Live en Render Free. Leyenda repetida retirada en ambas variantes; observaciones originales conservadas. Revisión autenticada del inventario y cinco casos locales correctos. Sin modificaciones de datos/main.

064 implementada localmente: carrera obligatoria en nuevas secciones, matrícula excluyente por carrera, clasificación administrativa de cursos heredados y responsable asignable de curso/caso conservando autoría e historia. Filtro de alumnos por carrera y guía para que la usuaria elija el área de Sandro. Cinco migraciones aditivas probadas en memoria; sin cambios reales/main. Evidencia en specs/064-carreras-y-responsables/validation.md. Próximo paso: autorización específica de publicación, respaldo actualizado y migración en el mismo servicio gratuito; Sandro queda a cargo de la usuaria.

064 publicada: 2382a13 Live en Render Free. Respaldo interno actualizado y verificado de 54 tablas en backup_academico064, cinco migraciones aplicadas OK, controles revisados con sesión administradora en Brave. Cursos heredados siguen Sin clasificar; Ernesto/Roberto mantienen responsable admin. No se asignó ni cambió área/cursos/casos de Sandro, ni main. La usuaria hará el recorrido de specs/064-carreras-y-responsables/guia.md. Límites del respaldo y evidencia en validation.md.


065 implementada localmente: principal administrador y docentes colaboradores explícitos por caso, mismo material y actividades propias, edición con versión y asignación administrativa manual. Suite 233 (232 correctas/una omitida), migración aditiva y build correctos; formulario/listado ficticios revisados en escritorio/móvil. No se asignó a Sandro ni se modificó main o Render. Próximo paso: autorización específica de publicación, respaldo actualizado y migración gratuita; después revisión autenticada. Ver specs/065-colaboracion-casos/validation.md y guia.md.


065 publicada: 5be0d0d Live en Render Free, snapshot nuevo backup_colaboracion065 de 54 tablas verificado antes de migración 0014 OK. Formulario autenticado muestra admin y colaboradores elegibles; sin seleccionar/guardar ni cambiar asignaciones, cuentas, cursos o main. Próximo paso: la usuaria asigna principal/colaboradores desde Casos clínicos según guia.md. Evidencia y límites del respaldo interno en validation.md.


066 implementada localmente: retirada guía inferior duplicada del área clínica, accesos propios de módulos conservados, gestión explícita de cursos/pacientes en panel docente. Cuatro pruebas homeApp y render ficticio correctos; navegador bloqueado por fallo de herramienta, revisión visual pendiente. Sin cambios de datos/main ni publicación. Próximo paso: revisión visual y autorización específica de publicación.


066 publicada: 4e79a4e, despliegue dep-dckv3umgekts73botoo0 correcto en mismo Render Free, sin migraciones/main/datos. Portada y panel revisados visualmente con sesión Camila; ambos nuevos accesos abren Cursos/Pacientes. Destinos administrador/docente/alumno verificados en fixtures; móvil no revisado. Evidencia en specs/066-accesos-area-clinica/validation.md.


067: permisos de alumno por Profile.carrera en contexto/middleware/medios; carrera vacía sin acceso a áreas. Siete regresiones nuevas y suite 240 (239 correctas/una omitida), sin migración ni cambios en datos/main. Publicación y despliegue gratuitos autorizados; pendiente comprobación Live. Ver specs/067-permisos-alumnos-carrera/validation.md.


067 publicada: 0c5efc0 Live, dep-dckvk1bl550s73fqi6vg, mismo servicio Free y sin migración/main/datos de cuentas. Menú y rutas de alumno limitados a carrera; 239 pruebas correctas/una omitida. Sesión real cambió de Sofía a docente durante despliegue; se verificó acceso docente conservado, rechazo de alumnos comprobado en fixtures, no en sesión Sofía. Próximo paso opcional: recargar Inicio con Sofía y probar enlace Farmacia. Ver validación 067.


068 implementada: plano común reutiliza primera sala existente, edición de distribución/candado/ubicaciones solo ADMIN; consulta docente/alumno y visor conservados. Stock/inventarios/historia sin escrituras de conversión ni migración. Suite 247 (246 correctas/una omitida), siete regresiones nuevas. Publicación gratuita autorizada, pendiente Live/revisión visual; main intacta. Ver specs/068-plano-comun-farmacia/validation.md.


068 publicada: 3b72d73, dep-dckvrrbl550s73frf8n0 Live en Render Free, sin migración/main/stock. Constanza consulta plano existente 11x9 m con E1–E4 y mobiliario en 2D/3D, sin edición. Inventarios mantienen ámbito previo; su lista de productos vacía no impide ver plano. Administración/POST denegados comprobados en fixtures. Guía y límites en specs/068-plano-comun-farmacia/. Próximo paso: uso del plano común por equipo docente.


069 preparada: consulta de sala docente usa inventario_visible activo, mismo catálogo y ubicaciones que inventario aunque autor distinto; localizador coherente. Administración conserva edición y alumnos su ámbito. Cuatro regresiones nuevas, suite 251 (250 correctas/una omitida), sin migración/stock/main. Publicación autorizada, revisión real pendiente. Ver specs/069-inventario-sala-docente/validation.md.


069 publicada: bb11ff5, dep-dcl03p29lscs73apij6g Live en Render Free, sin migraciones/main/stock. Constanza ya consulta medicamentos y contenido del estante; verificado Hierro Polimatosado en E2 fondo columna 3 fila 6. Sin guardados ni reasignaciones. Suite 251 (250 correctas/una omitida), validación en specs/069-inventario-sala-docente/.


070 preparada localmente: búsqueda y filtro por mueble/sin ubicación en Consultar medicamento, orden alfabético/conteo/limpiar, mismo catálogo autorizado y ubicación. Once pruebas JS y treinta Django correctas, render ficticio 200. Navegador interrumpido por entrada del usuario; revisión visual y autorización específica de publicación pendientes. Sin stock/main ni despliegue. Ver specs/070-filtros-consulta-sala/validation.md.


070 publicada: e78e66c, dep-dcl0a859fdbs73bgfa60 Live en mismo Render Free, sin migración/main/stock/ubicaciones. Constanza: catálogo364, HIERRO2, E1 92, combinación sin resultados0, limpiar364, Sin ubicación0. Diseño escritorio y selección/localización comprobados; móvil pendiente. Once pruebas JS/treinta Django correctas. Evidencia en specs/070-filtros-consulta-sala/validation.md.
