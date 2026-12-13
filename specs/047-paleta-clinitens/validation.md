# Validación — Paleta común de CliniTENS

2026-12-10. Windows, Python 3.12.0, Django 5.2.18, Node 24.22.3, Tailwind CLI 4.3.3 y Chrome. Revisión visual sobre una copia de la demo ficticia mediante `core.test_settings` en 8047. El servidor de revisión se detuvo.

| Requisito | Comprobación | Resultado |
|---|---|---|
| RF-047-01 | Ficha docente 4 / Necesidades a 1440, 768 y 390 px. Ficha estudiantil 8 / Necesidades y Riesgos. | Henderson y Maslow tienen el mismo fondo y símbolo azul. Las selecciones mantienen su estado visual. Las tres escalas comparten fondo y selección, y el foco de teclado se ve en la opción de la ficha estudiantil. |
| RF-047-02 | Apoyo diagnóstico, DAU, Enfermería, Laboratorio, Centro de Apoyo Diagnóstico y Balance en 390 px. Se inspeccionó la página de Necesidades en escritorio. | Rutas HTTP 200 dentro del ámbito CliniTENS y sin desbordamiento horizontal de página. Inventario FarmaTEF conserva el jade. En 8025 la hoja versionada coincide byte a byte con el CSS compilado. |
| RF-047-03 | Ficha en solo lectura del docente y Glasgow editable en estudiante. | Bloqueo de ficha visible. La selección azul de Glasgow conserva el resultado textual de riesgo al usar el teclado. |

`manage.py check` correcto; `makemigrations --check --dry-run` sin cambios; suite Django con 141 aprobadas y una omitida por requerir PostgreSQL; 17 JavaScript aprobadas. Build ejecutado con `node build.cjs` desde `theme/static_src`.

Capturas del navegador guardadas en `.test-artifacts/paleta047-capturas/`. Sin migraciones ni cambios de formularios o datos operativos. No se evaluaron otros navegadores ni se modificaron exportaciones. Próximo paso: revisión visual de la usuaria en la demo 8025.
