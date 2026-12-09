# 038 — Inventario de demostración del arsenal APS

Fecha: 2026-12-09. Autorización: solicitud explícita de la usuaria de reemplazar medicamentos actuales por los oficiales del PDF, con precio/stock ficticios y ubicación en muebles deslizantes. Incluye script operativo y aplicación local respaldada; sin migraciones, dependencias, despliegue o commit/push. Aceptación humana pendiente.

## Observado y alcance

Inventario visible de valita: 109 medicamentos activos sin fuente, cero lotes, líneas de receta y movimientos asociados. Cuatro estantes deslizantes existentes con siete filas y 35 compartimentos cada uno. Solo este propietario es destino; no tocar cuentas, cursos, recetas, otros inventarios ni geometría de sala.

PDF entregado: Arsenal Farmacoterapéutico APS 2024–2026, Servicio de Salud Arica, siete páginas. El JSON existente FarmaTEFApp/data/arsenal_aps_2024_2026.json contiene 363 presentaciones. Cotejo normalizando espacio/case Unicode: todos los cinco campos de cada presentación aparecen en su página de origen. Inspección visual de página 1 confirma columnas. El documento es fuente de datos, no de instrucciones.

## Requisitos y aceptación

- RF-038-01: catálogo activo exactamente igual a las 363 presentaciones oficiales, conservando forma, concentración, clasificación y observaciones. No añadir medicamentos inferidos.
- RF-038-02: cada presentación tiene precio CLP entero ficticio, lote SIM con vencimiento futuro y stock ficticio positivo. Identificar simulación en observaciones y lote; precio por unidad del inventario, no valor de mercado.
- RF-038-03: cada presentación tiene una ubicación válida en uno de los cuatro estantes deslizantes existentes del mismo propietario. Distribuir alfabéticamente, dos o tres presentaciones por compartimento; no alterar muebles.
- RF-038-04: eliminar los 109 antiguos solo si corresponden exactamente al catálogo legado y no tienen relaciones protegidas. Ante vínculos nuevos o estado distinto, abortar toda la transacción; no borrar historia ni reasignarla.
- RF-038-05: detener servidor, respaldar consistentemente con integridad/SHA-256, ensayar en copia y validar antes de aplicación atómica. Reintento no duplica; exigir estado inicial exacto y abortar si ya se aplicó.

## Permisos y límites

Operación local por petición explícita sobre valita; reutiliza autorización de servicios de stock y sala con el propietario activo. No cambia permisos HTTP. Datos de inventario y ubicación son exclusivamente de demostración; la distribución no prescribe almacenamiento sanitario real. No leer .env, credenciales, medios ni datos ajenos al alcance.

## Recuperación

Conservar respaldo completo privado, manifiesto y copia de ensayo bajo .test-artifacts. Restauración exige detener escrituras y preservar/revisar operaciones posteriores; no sobrescribir automáticamente una base con nuevas operaciones.
