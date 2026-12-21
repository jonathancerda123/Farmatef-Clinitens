# 037 — Diagramas de producción del Informe 2

Fecha: 2026-11-26. Alcance documental asociado a RF-005-07. Fuente: transcripción de la revisión docente y diagramas editables del Informe 2. Aceptación docente pendiente.

- Arquitectura: integrar el acceso web, el balanceador, los componentes de la aplicación, los datos privados y sus respaldos en el esquema principal, sin catálogo lateral.
- Comunicaciones: mostrar el flujo de la propuesta AWS desde el navegador hasta PostgreSQL, con protocolo y puerto en cada enlace de red y con las fronteras pública y privada. SQLite y VirtualBox quedan en las figuras de evidencia del laboratorio.
- Entrega: dos figuras editables en draw.io y sus PNG para el informe.

## Revisión de comunicaciones — 2026-11-27

Usar la estimación AWS del 26 de noviembre a 730 horas mensuales para el contexto de producción. Añadir resolución del dominio .cl por UDP/TCP 53, puerto de origen efímero y redirección 301 de HTTP/TCP 80 a HTTPS/TCP 443 en el ALB. Conservar HTTP/TCP 8000, HTTP por socket Unix, WSGI y PostgreSQL sobre TLS/TCP 5432. Dibujar la salida HTTPS/TCP 443 a la API de IA como futura, con mecanismo de salida por definir y fuera de la estimación actual.

## Revisión de arquitectura — 2026-11-27

Actualizar el esquema con las capacidades cotizadas de EC2, EBS, RDS y AWS Backup. Mostrar los puertos 443, 8000 y 5432, Internet Gateway, DNS del dominio .cl, ACM, SSM Parameter Store para secretos y CloudWatch para observabilidad. Separar la ubicación y la función de las integraciones propuestas y de los recursos incluidos en la estimación.

## Revisión de infraestructura — 2026-11-27

Retirar «Operación del piloto» en la vista AWS. Mantener la topología y sus iconos y actualizar región, horas de EC2, IPv4, capacidades EBS y RDS con la segunda estimación AWS. Cotejar el total mensual y anual. Conservar la vista de laboratorio en el editable.

## Retroalimentación del profesor — 2026-12-05, revisión del 2026-12-18

TC-01 debe precisar IPC Unix/WSGI, EBS y controles de seguridad. CO-01 debe usar notación UML de componentes, interfaces y dependencias verificables contra las apps Django. IC-01 debe justificar EC2, capacidad de almacenamiento, RDS Single-AZ y escalabilidad. AR-01 debe definir Route 53 como DNS global fuera de VPC y reflejar su costo. Entregar cuatro páginas editables y justificación para el informe, conservando las versiones anteriores.
