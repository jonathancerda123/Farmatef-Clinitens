# 044 — Movimientos ficticios para las métricas

Valentina solicita poblar el dashboard del prototipo con métricas ficticias. Autoriza generar movimientos locales del catálogo de demostración de valita.

Usar únicamente medicamentos de fuente Arsenal APS y lotes simulados. Seleccionar hasta 36 productos, con ventas en 24, dispensaciones en 12 y ajustes en ocho de los primeros. Cantidades deterministas, limitadas al saldo disponible, con observación SIM visible y operaciones UUID estables. Dejar los demás productos sin movimientos nuevos de salida.

Respaldar SQLite con Backup API, ensayar en copia privada y aplicar transacción atómica. Conservar catálogo y ubicaciones. Verificar idempotencia, coherencia de saldos y sumas del dashboard. La muestra representa operaciones educativas actuales, sin fechas o recetas históricas inventadas.
