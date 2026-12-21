# Validación — 058

2026-12-18. Python 3.12.0, Django 5.2.18 y `core.test_settings`.

- La regresión inicial en la copia integrada falló en las cuatro variantes de búsqueda por código. Tras incluir el campo, las variantes completa, con espacios, parcial y combinada con nombre pasan. Se comprobó el filtro combinado, la búsqueda por lote y la ausencia del texto de ejemplo.
- `manage.py test FarmaTEFApp --settings=core.test_settings`: Jonathan, 55 aprobadas y una omitida por PostgreSQL; copia integrada, 63 aprobadas y una omitida por PostgreSQL. Las pruebas incluyen las restricciones de acceso existentes.
- En Chrome, 8051, el buscador vacío carece de placeholder. Al introducir `7801234567890` y pulsar Enter se obtuvo únicamente «Solución de simulación». Quitar filtros recuperó el buscador vacío. No se usó un lector físico.

Sin migraciones ni cambios de datos. Aceptación humana pendiente.
