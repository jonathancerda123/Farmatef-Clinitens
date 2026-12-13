# Validación — Registro rápido de Enfermería

2026-12-10. Windows, Python 3.12.0 y Django 5.2.18. Vista previa en 8048 con `core.test_settings` y una copia de la demo ficticia. Se agregó un caso de Enfermería y registros de prueba a esa copia.

| Requisito | Resultado |
|---|---|
| RF-048-01 | Chrome abrió el caso con `sim-00000482-0`. La regresión comprueba el prefijo, el identificador SIM anterior y el filtro por publicación y matrícula. |
| RF-048-02 | Chrome rechazó el cierre vacío, guardó un borrador con una observación y lo finalizó. Las pruebas verificaron autor, fecha, versión obsoleta y bloqueo del registro cerrado. |
| RF-048-03 | Chrome aplicó filtros de curso, alumno y estado y abrió el detalle en solo lectura. URL del detalle denegada al estudiante. La suite comprueba, además, otro docente, colaboradores de farmacia, administración, superusuario y solicitudes de escritura. |

`manage.py check` correcto. `makemigrations --check --dry-run` sin cambios. Suite Django con 145 aprobadas y una omitida por requerir PostgreSQL. Chrome revisó el flujo a 1440 y 390 px sin desbordamiento de página; capturas en `.test-artifacts/enfermeria-048-capturas/`. Los estilos usan componentes ya presentes en el CSS distribuido.

La sesión y la matrícula siguen siendo el mecanismo de identidad. El formato de RUT se representa con prefijo SIM y se reutiliza el dato ficticio existente. Aceptación docente pendiente. Próximo paso: probar el caso de revisión con los perfiles de la demo.

## Demo habitual 8025

Una captura mostró la plantilla nueva junto al error antiguo. La ruta de seguimiento devolvía 404 en 8025, que seguía ejecutando Django sin recarga de código. Se reinició únicamente esa instancia con su base ficticia existente. Después, login respondió 200 y la ruta nueva redirigió al login desde una sesión anónima. En una copia SQLite de esa misma base se reprodujo el registro RAE 8 y se confirmó el cierre con `Observaciones` y `Cuidados realizados` vacío. El registro de la usuaria quedó disponible para que ella lo finalice.
