# Validación — DOMPurify 3.5.1

2026-12-17. Plan inicial de validación en el laboratorio ficticio de QA-052-06.

| Control | Evidencia esperada |
| --- | --- |
| V-053-01 | Integridad npm, versión y SHA-256 de la distribución en el proyecto. |
| V-053-02 | Página de ingreso, URL versionada, estado HTTP, SHA-256 y resultado de ZAP con la rama de trabajo integrada. |
| V-053-03 | Informe revisado y archivos de entrega cotejados con los del proyecto. |

## Resultados

El paquete npm de DOMPurify 3.5.1 coincidió con su integridad SHA-512. El binario distribuido por npm, el archivo local, los estáticos recolectados y el cuerpo HTTP tienen SHA-256 `a13be6d8a4a810f42894a3112b219d642e403146100afee22d923a0ae9476d64`. Los atributos Git conservan LF en el archivo distribuido y su licencia.

Node 24.24.0, npm 11.12.1: `npm ci --ignore-scripts --no-audit --no-fund` pasó con 38 paquetes instalados en una copia temporal. Django con `core.test_settings`: `check` sin incidencias y 157 pruebas (156 aprobadas y 1 omitida por requerir PostgreSQL). Cuatro pruebas Node aprobadas.

El laboratorio reutilizó las herramientas del seguimiento 052 sobre Windows, Django 5.2.18 y PostgreSQL 17.12. El 17 de diciembre entre 18:13:06 y 18:13:17 (UTC−03) ZAP 2.17.1 observó las sesiones de docente y estudiante ficticios. La página de ingreso referenció `/static/vendor/purify.min.js?v=3.5.1`, la respuesta fue HTTP 200 y su SHA-256 coincidió. Resultado: 58 URL, cola pasiva en cero, 0 altas, 2 medias, 1 baja y 4 informativas. La regla 10003 quedó ausente.

El ZIP de A12 conserva la evidencia histórica y añade los seis archivos de la corrección, el recorrido y los informes HTML y JSON. Los archivos del ZIP se cotejaron byte por byte. No hubo migraciones de aplicación ni despliegue. Queda revisar CSP, origen cruzado de estáticos y cookie CSRF según la configuración del piloto.
