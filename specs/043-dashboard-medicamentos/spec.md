# 043 — Métricas de medicamentos

Solicitud de Valentina a petición del docente. Implementación autorizada por su solicitud de métricas de medicamentos vendidos y sin salidas.

Dashboard docente accesible desde inventario. Resume unidades de ventas simuladas, dispensaciones, otras salidas y medicamentos sin salidas registradas. Ranking de diez medicamentos por unidades y tabla paginada de medicamentos sin salidas. Incluye productos inactivos para conservar la historia.

MANAGER Farmacia/Ambos consulta inventario propio. ADMIN/superusuario activos consultan el alcance global existente. Anónimo requiere sesión y estudiante/Enfermería carecen de acceso. Reutilizar autorización del inventario.

Los resultados abarcan el historial disponible desde la activación de movimientos. Sin salidas registradas significa ausencia en ese historial. Las métricas usan cantidades de salida brutas por motivo y conservan los ajustes compensatorios en el historial. No se calculan ingresos monetarios porque falta precio histórico.
