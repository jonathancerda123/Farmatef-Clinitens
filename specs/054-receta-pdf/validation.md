# Validación

La suite FarmaTEF con `core.test_settings` ejecutó 58 pruebas, con 57 aprobadas y una omitida. La prueba del PDF verificó acceso por matrícula, alcance docente y calificación por falsificación. Se renderizaron con Poppler una receta válida y otra con timbre desplazado y se revisó visualmente la firma, el timbre y el pie de simulación.

Se verificó con SQLite `quick_check` el respaldo local `.test-artifacts/db.before-0014-20261217-191741.sqlite3` antes de aplicar 0014. Django confirmó 0014 y 0015 aplicadas. El cambio de opciones de 0015 no ejecuta SQL de esquema. Django informó el arranque en 8021, pero la navegación agotó el tiempo de conexión.

Revisión posterior: la suite aislada ejecutó 60 pruebas (59 aprobadas, una omitida), incluida la validación de fechas, la exclusión de la opción de falsificación anterior y la generación de cada variante del PDF. Los cinco ejemplos renderizados se revisaron visualmente. La clasificación se omitió en ambos roles y las variantes históricas conservan su evaluación.
