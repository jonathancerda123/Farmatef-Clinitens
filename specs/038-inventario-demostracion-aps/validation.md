# Validación — 038

Fecha: 2026-12-09. Solicitud explícita autoriza reemplazo local y datos ficticios. Cambios previos 037 preservados.

## Preparación ejecutada

- git status inspeccionado: cuatro documentos 037 modificados y script operativo 037 sin seguimiento; conservados.
- PDF extraído con pypdf del runtime incluido 26.1207.11428: siete páginas. Cotejo de cinco campos por cada una de 363 presentaciones contra la página indicada en JSON existente: cero campos ausentes tras normalizar Unicode/espacios/case. Página 1 renderizada con pdfplumber y revisada visualmente. No se infieren medicamentos nuevos.
- Consulta acotada con core.local_runtime: valita, 109 medicamentos activos sin fuente; cero lotes, líneas de receta y movimientos. Cuatro estantes deslizantes, siete filas cada uno.

## Aplicación y resultados

Servidor 8020 detenido. `.test-artifacts/venv-demo/Scripts/python.exe -u work/catalogo038_actualizar.py`: correcto (Python 3.11.1, Django 5.2.18). Respaldo privado consistente `.test-artifacts/catalogo038/20261209T040632046310Z/db.sqlite3.before`, 888832 bytes; SHA-256 `86999481648a89f2fdae85291e4c5bb695d6f2ebc546333d327c73285a768df6`; quick_check correcto. Ensayo privado `.test-artifacts/catalogo038-ensayo-20261209T040632046310Z.sqlite3` con core.test_settings; resultado idéntico al aplicado con core.local_runtime. Manifiesto, ensayo.json y resultado.json privados en carpeta del respaldo.

| RF | Evidencia ejecutada | Resultado |
|---|---|---|
| 01 | Cotejo adicional de cada fila completa concatenando nombre/forma/concentración/clasificación/observación contra su página PDF, normalizando Unicode/espacios/case | 363 filas coincidentes, cero ausentes; modelo conserva cinco atributos y fuente documental |
| 02 | full_clean de productos/lotes; lectura acotada de cada lote/movimiento del catálogo y comparación con plan determinista | 363 precios entre 100 y 20000 CLP; stock 20–240 por presentación, total 47115 unidades ficticias; un lote SIM con vencimiento futuro por producto; 363 entradas auditadas coherentes |
| 03 | full_clean de cada ubicación, comprobación de propietario/tipo/compartimento y geometría antes/después | 363 ubicaciones válidas; estantes 1–3 con 91 presentaciones cada uno, estante 4 con 90; cada compartimento contiene dos o tres; todos los muebles conservados sin cambios |
| 04 | Estado inicial exacto de nombres/109 productos y ausencia de lotes/recetas/ubicaciones; delete limitado por propietario/IDs dentro de transacción | 109 eliminados sin cascadas; únicamente 363 productos activos nuevos en valita; no se reasignó historia |
| 05 | Backup API, SHA-256/integridad, huella de origen sin cambios durante ensayo, transacción, comparación ensayo/real y quick_check posterior | Correcto; manifiesto aplicado=true; script aborta ante catálogo distinto o ya cargado (guardia inspeccionada, reejecución no probada) |

Check Django sin incidencias tanto en copia como destino. Servidor reiniciado en 127.0.0.1:8020 con core.local_runtime sin migraciones pendientes. Cliente Django sobre la copia de ensayo: inventario anónimo 302, inventario autorizado 200 y sala autorizada 200; datos_sala expone 363 productos con stock positivo/ubicación. No es una regresión completa de permisos ni prueba de carga.

Navegador integrado: recarga muestra login; sesión ya cerrada, no se usaron ni inspeccionaron credenciales. Revisión visual del catálogo actualizado y aceptación docente pendientes. No se guardaron formularios mediante navegador. La comprobación lógica de datos/rutas en copia no sustituye la revisión visual.

Sin .env, secretos, medios, cuentas ajenas, dependencias, migraciones, commit/push o despliegue. Se consultó y modificó solo inventario/sala del propietario autorizado; respaldo SQLite completo privado. Próximo: iniciar sesión y revisar inventario, precios y ubicaciones. Recuperación: detener escrituras y preservar/revisar operaciones posteriores antes de restaurar respaldo y código compatibles; no sobrescribir automáticamente.
