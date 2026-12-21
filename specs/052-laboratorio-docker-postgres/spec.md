# 052 — Laboratorio académico con Docker y PostgreSQL

2026-12-11. Fuente: síntesis de la retroalimentación docente entregada en el chat. Autorización: implementar y ejecutar infraestructura y pruebas QA con datos sintéticos. Revisión del Word comentado y aprobación académica pendientes.

## Alcance y aceptación

| ID | Ensayo | Aceptación verificable |
| --- | --- | --- |
| QA-052-01 | Compose con Django y PostgreSQL 17 | Arranque mediante Compose, migraciones sobre instancia ficticia, acceso local y versión efectiva registrada. |
| QA-052-02 | Curso completo y carga HTTP | Hasta 45 sesiones distintas con acceso, lectura, dispensación y lectura de evaluación. Emitir métricas por operación y cotejar estado persistido. |
| QA-052-03 | Competencia por stock | Reutilizar PT-05: una entrega, un rechazo, saldo 2 y un movimiento de 5. |
| QA-052-04 | Interrupción | Registrar pérdida de acceso BD y recuperación. Ensayar también modo sin conexión en navegador, persistencia y reenvío de formulario. |
| QA-052-05 | Continuidad | Restaurar aplicación, BD y adjunto ficticio en destino limpio. Registrar tiempo hasta comprobación y diferencia entre transacciones esperadas y recuperadas. |
| QA-052-06 | Observabilidad y seguridad | Capturar recursos y actividad SQL durante carga. Revisión pasiva local con alcance y alertas registradas. |

El flujo usa el registro automático de la evaluación de intento FarmaTEF. Mantiene los permisos actuales de matrícula, propiedad y rol. El laboratorio no implica despliegue, cambios funcionales, migraciones sobre datos existentes ni aprobación de metas. AWS se documenta como referencia y Render como candidato a piloto.

## Reensayo ZAP para el Informe 3 — 2026-12-17

El seguimiento de QA-052-06 coteja los avisos de DOMPurify con el flujo del modal y compara la revisión pasiva de referencia con un candidato de laboratorio que sirve la biblioteca parcheada. Se acepta con versión y SHA-256 del recurso servido, tráfico autenticado comprobado para docente y estudiante ficticios, cola pasiva finalizada, recuento por severidad y reporte de ZAP adjunto al anexo A12. Si cambia el entorno respecto del ensayo del 11, se registra y se cotejan ambas versiones bajo una misma configuración.
