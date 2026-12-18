# Validación

`manage.py test CliniTensSimulacionApp --settings=core.test_settings` ejecutó 34 pruebas correctamente, incluyendo el flujo de selección, evaluación, PDF, acceso y etiquetas. Cotejo de migraciones sin diferencias. `node --check static/js/laboratorio-simulacion.js` correcto.

Se emitieron y renderizaron con Poppler dos órdenes ficticias con selecciones distintas, ambas de una página; se verificaron logo, identidad del paciente, casillas marcadas y orden de tubos. La revisión visual interactiva de la pantalla quedó pendiente por interrupción del navegador de pruebas. Se reinició el prototipo local en 8021 y Django confirmó los checks y la escucha; la ruta de laboratorio denegó la solicitud anónima con HTTP 403, tal como exige su control de acceso.

2026-12-18: posteriormente, con autorización expresa, se respaldó SQLite local (`.test-artifacts/db.before-lab056-browser-20261218-000900.sqlite3`, quick_check correcto), se creó un curso y caso ficticios exclusivos para la cuenta de alumno indicada y se comprobó el recorrido completo en Brave sobre el puerto 8021. Búsqueda por nombre, selección de dos exámenes, eliminación y nueva selección, contador y habilitación de avance correctos. Emisión y pauta correctas, orden de una página abierta en el visor PDF; dos casillas marcadas, las demás vacías, tubos secuenciados y observaciones presentes. No hubo cambios de esquema.
