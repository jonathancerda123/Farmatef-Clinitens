# Validación — 054

2026-12-18. Windows, Python 3.12.0, Django 5.2.18, core.test_settings y SQLite en memoria. El target de 004 no está presente; se usó .test-artifacts/clinica-019-env.

- `manage.py check --settings=core.test_settings`: sin incidencias.
- `manage.py test homeApp CliniTensDocenteApp CliniTensFichaApp CliniTensSimulacionApp --settings=core.test_settings`: 72 pruebas correctas. La primera ejecución de homeApp detectó una expectativa incorrecta de la nueva prueba: Ficha estudiantil permite MANAGER/ADMIN para demostración según su mixin. Se corrigió la expectativa, no los permisos. Se verificaron las denegaciones reales de DAU/RAE y listado docente.
- `node.exe .test-artifacts/retorno-054/browser.cjs`: 15 combinaciones de vista/perfil y 1440/768/390 px. Chrome confirmó estilo calculado idéntico al de referencia (fondo RGB 37,99,197, blanco, radio 6,4 px), altura y ubicación relativa al contenido, sin desbordamiento horizontal de página. Activación por Enter y retorno a la portada correctos en todas. El primer ensayo de posición absoluta en móvil difería por la altura del encabezado; se comparó la posición relativa al contenido. Capturas revisadas de las entradas de escritorio y móviles.

RF-054-01/02 implementados y verificados en entorno ficticio. No se cambió CSS, por lo que no hizo falta recompilar; no se probaron las vistas internas ni se volvió a ensayar el taller. Sin cambios de datos, migraciones persistentes, despliegue, commit o push. Aceptación humana pendiente: recargar las vistas en la instalación habitual.
