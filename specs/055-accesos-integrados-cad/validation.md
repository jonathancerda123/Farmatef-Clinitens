# Validación — 055

2026-12-18. Python 3.12.0, Django 5.2.18, entorno .test-artifacts/clinica-019-env y SQLite en memoria con core.test_settings.

- La regresión inicial falló: no había enlace a DAU en CAD. Después del ajuste, `manage.py test homeApp CliniTensSimulacionApp --settings=core.test_settings`: 39 pruebas correctas, incluida la nueva regresión; la búsqueda SIM y los accesos directos ajenos siguen comprobados.
- `manage.py check --settings=core.test_settings`: sin incidencias.
- `node.exe .test-artifacts/cad-055/browser.cjs`: Chrome a 1440/768/390 px, presenta tres acciones antes de abrir resultados, tres al volver y una sola en Laboratorio. Sin desplazamiento horizontal del documento. Capturas en la carpeta indicada.

No se alteraron estilos, vistas servidor, permisos, base persistente, migraciones ni dependencias. No probado en la instancia 8051 del usuario; revisión humana pendiente tras recargar esa instancia con esta copia de la rama jonathan.
