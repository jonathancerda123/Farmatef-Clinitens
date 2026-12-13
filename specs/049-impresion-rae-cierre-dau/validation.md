# Validación — Impresión de Enfermería y cierre flexible de Urgencia

2026-12-10. Windows, Python 3.12.0, Django 5.2.18 y Chrome. La suite usó SQLite en memoria. El recorrido de navegador se hizo en una copia SQLite de la demo mediante `core.test_settings`.

| Requisito | Evidencia |
|---|---|
| RF-049-01 | Chrome abrió el documento guardado del RAE 8 como docente y alumno. Se revisaron autor, fechas, estado, pie educativo y acción de regreso. Se comprobó la llamada al diálogo de impresión y la ocultación de botones en modo impresión. Vista a 390 px sin desplazamiento horizontal. Las pruebas deniegan registro ajeno al alumno y al docente colaborador. |
| RF-049-02 | Chrome completó un DAU con Observaciones y dejó vacíos Motivo de consulta y Evaluación realizada. Se confirmó el estado en solo lectura. La suite verificó además el borrador parcial, el rechazo de un cierre vacío, el cierre usando solo un procedimiento o signos vitales, los límites y la protección tras finalizar. |

`manage.py check` correcto y `makemigrations --check --dry-run` sin cambios. Suite Django con 148 aprobadas y una omitida por requerir PostgreSQL. Capturas en `.test-artifacts/enfermeria-049-capturas/`. Se verificó el CSS de impresión en Chrome; no se imprimió en papel ni se guardó un archivo PDF desde el diálogo.

Se recargó 8025 conservando la base ficticia existente. Acceso HTTP comprobado y ruta de impresión protegida por inicio de sesión. Se detuvo la copia temporal de pruebas. Próximo paso: revisión de la usuaria sobre ambos recorridos antes de avanzar a Laboratorio.

## Descarga directa del PDF

La revisión de la usuaria confirmó el guardado del alumno y señaló la ausencia de un botón de descarga. **Descargar PDF** quedó accesible en el detalle y en la vista de impresión. La ruta entrega `application/pdf` como adjunto y usa la autorización y la política de caché de la vista de impresión. Suite Django: 148 aprobadas y una omitida; se comprobaron estudiante propietario, docente dueño del curso, administración y peticiones directas no autorizadas. Se generaron en la copia ficticia el RAE 8 y un caso con notas largas. Poppler renderizó una y tres páginas A4 respectivamente, revisadas completas, con fechas, autor, notas y numeración legibles. Se recargó 8025 con su base ficticia y se verificó la nueva URL protegida.
