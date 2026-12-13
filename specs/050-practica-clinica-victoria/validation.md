# Validación — Práctica clínica a partir de la revisión de Victoria

2026-12-10. Windows, Python 3.12.0, Django 5.2.18 y Chrome. Suite con SQLite en memoria. Navegador con copia ficticia de 8025 mediante `core.test_settings`.

| Requisito | Evidencia |
|---|---|
| RF-050-01/05 | Búsqueda SIM en Laboratorio y Apoyo Diagnóstico con estudiante inscrito. Casos ajenos rechazados por búsqueda y URL directa. Las cuentas y matrículas fueron las de la demo. |
| RF-050-02 | Chrome filtró exámenes, conservó la selección, rechazó un tubo incorrecto, permitió corregirlo y registró la secuencia B/A. Se emitió la orden y se revisó su PDF A4 y las dos etiquetas de 60 × 40 mm, una por página, con la secuencia elegida. Las pruebas rechazaron posiciones duplicadas, accesos ajenos y una segunda emisión del mismo borrador. |
| RF-050-03 | Chrome buscó `SIM-APS028-02`, mostró el paciente y marcó un resultado como revisado. El servidor rechazó documentos ajenos y consultas de estudiantes sin matrícula. |
| RF-050-04 | El docente pulsó **Desactivar** sobre `FCE-APS028-03` en la copia. El POST directo de la ficha 8 devolvió 403 y el alumno vio solo lectura. **Activar** recuperó la edición. La suite comprobó que el borrador y su versión se conservan al rechazar cambios. |

`manage.py check` correcto, cotejo de migraciones sin cambios, suite Django 151 aprobadas y una omitida por requerir PostgreSQL. `node --check` del filtro de exámenes correcto. Chrome comprobó Laboratorio a 390 px y la orden y las etiquetas se renderizaron con Poppler. La demo 8025 se recargó con la base ficticia existente y se detuvo la copia temporal de pruebas.

La secuencia en la orden refleja la decisión en la simulación. La entrada rápida conserva la identidad autenticada. Próximo paso: que el equipo revise la consigna y la facilidad de acceso con los perfiles de la demo. No se probó impresora física.
