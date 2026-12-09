# Validación y carga local

2026-12-09. Solicitud explícita de crear métricas ficticias. Propietario valita, fuente APS, lotes es_simulado=True.

Vista previa detectó 44 operaciones y 465 unidades. Primera ejecución de ensayo abortó antes de escribir al destino porque core.test_settings exige el archivo directamente en .test-artifacts. Se corrigió la ruta del ensayo.

Carga final con work/metricas044_cargar.py --apply correcta. Backup API y quick_check correctos. Respaldo privado .test-artifacts/metricas044/20261209T053724Z/respaldo.sqlite3. Ensayo y aplicación coinciden en 44 movimientos, 306 unidades vendidas, 144 dispensadas y 15 de ajuste. Todas las salidas se registraron con mover_stock dentro de transaction.atomic y llevan observación SIM-METRICAS-044.

Segunda carga dentro de la misma transacción produjo cero operaciones. Vista previa posterior confirma cero pendientes. La vista real del dashboard consultada como valita mediante RequestFactory muestra ventas 306, dispensadas 144, salidas 465, otras 15, 327 medicamentos sin salidas y diez productos en el ranking. Los saldos se ajustaron y se verificaron no negativos. Los datos se ven al recargar 8021, sin reiniciar el proceso.

Recuperación. Conservar escrituras posteriores y revisar movimientos compensatorios antes de restaurar el respaldo. Restaurar el archivo completo exige detener escritores y evaluar operaciones posteriores. El script no elimina movimientos ni hace restauración automática.

Aceptación visual de los datos por el docente pendiente.
