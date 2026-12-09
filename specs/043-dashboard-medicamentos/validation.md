# Validación

2026-12-09. venv-demo, core.test_settings, base en memoria.

Pasaron doce pruebas de FarmaTEFApp.tests_metricas y FarmaTEFApp.tests_control_inventario. Caso de varios lotes verifica 7 unidades vendidas, 5 dispensadas, 2 de ajuste y un medicamento sin salida. Las entradas no suman salidas. Productos inactivos conservan sus movimientos. Se probaron ranking por categoría, vacío, parámetros inválidos, alcance ADMIN y URL directa de anónimo, estudiante y docente de Enfermería.

Revisión visual en navegador con HTML renderizado por Django y fixture ficticia en servidor 8042. Tarjetas y filtro legibles, ranking y lista presentes. Se usa CSS acotado y meter nativo. Sin dependencias nuevas.

Activación en el prototipo local 8021 solicitada dentro del flujo de revisión. Aceptación docente pendiente. Las métricas corresponden a salidas brutas registradas y al historial disponible, sin reconstrucción de operaciones previas.
