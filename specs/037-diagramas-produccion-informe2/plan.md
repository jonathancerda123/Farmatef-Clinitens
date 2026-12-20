# Plan documental

Usar como base los editables de arquitectura, topología AWS e infraestructura AWS de `output/informe2`. Mantener una EC2 inicial, una instancia RDS en una zona y la segunda subred de aplicación reservada. DNS y empaquetado en contenedor están por confirmar.

Conservar los tramos propuestos HTTPS/TCP 443, HTTP/TCP 8000 y PostgreSQL sobre TLS/TCP 5432. El primero termina en el ALB, el segundo llega a Nginx y Django inicia el tercero. Representar el salto local Nginx–Gunicorn mediante un socket Unix propuesto. Identificar los respaldos automáticos de RDS y los snapshots propuestos del EBS de adjuntos.

Generar los entregables en `output/informe2/diagramas-revision-docente` y verificar edición, legibilidad y coherencia entre las figuras.
