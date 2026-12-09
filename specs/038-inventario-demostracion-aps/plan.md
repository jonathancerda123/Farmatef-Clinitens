# Plan — 038

Solicitud explícita autoriza preparar y aplicar el inventario local descrito en spec.md. Base: modelos Medicamento/LoteInventario, movimientos.registrar_alta, sala.asignar_ubicacion, compartimentos y comando anterior reemplazar_arsenal_aps. Cambios locales de activación 037 se preservan.

1. Leer PDF y cotejar JSON existente. No modificar la fuente oficial.
2. Script work/catalogo038_actualizar.py acotado a valita y estado legado de 109 sin relaciones. Precios deterministas por presentación/formato y existencias 20–240 unidades; fecha local explícita para vencimientos. Marcar ficticios.
3. Parar servidor, backup API SQLite, quick_check/SHA-256 y ensayo con core.test_settings sobre copia privada. Comprobar 363 productos, lotes, movimientos de alta y ubicaciones válidas; lotes/saldos coherentes, muebles idénticos y ningún legado restante.
4. Verificar origen sin cambios, repetir en core.local_runtime, registrar manifiesto, check y reiniciar 8020. Revisar inventario y sala en navegador sin guardar cambios.

No migraciones ni cambios UI. Reutilizar full_clean, servicios transaccionales de movimiento/ubicación y CAS de sala. Exportación privada de resultados JSON para reproducibilidad; no publicar base ni cuentas. Recuperación según spec. Aceptación docente y revisión de cada ubicación pendientes.
