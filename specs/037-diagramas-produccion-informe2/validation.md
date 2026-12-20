# Validación documental

Fecha: 2026-11-26. Alcance: figuras de la propuesta AWS para RF-005-07. Entregables en `output/informe2/diagramas-revision-docente`, junto a los originales del Informe 2.

| Figura | Verificación | Resultado |
|---|---|---|
| Arquitectura | XML draw.io, identificadores y extremos, rótulos, render SVG en Chrome y revisión visual del PNG | 8 enlaces, PNG 2700 × 1758. ALB, Nginx, Gunicorn, Django, RDS, EBS y respaldos integrados. |
| Comunicaciones | Mismos controles, con cotejo de los tres puertos y ausencia de SQLite y VirtualBox | 3 enlaces de red, PNG 2700 × 1064. HTTPS/TCP 443, HTTP/TCP 8000 y PostgreSQL sobre TLS/TCP 5432. |

Comando: `node.exe .test-artifacts/validar-diagramas-037.cjs`, con `NODE_PATH` apuntando a los módulos del runtime Codex y Chrome en modo headless. Ambos SVG se renderizaron a escala 2×. Se inspeccionaron los PNG completos. El XML editable se comprobó por estructura y referencias; no se abrió en el editor diagrams.net.

La configuración de puertos se cotejó con el Informe 2. El socket Unix y las instantáneas EBS se representan como propuestas. El almacenamiento se dibujó conectado a EC2 y los respaldos administrados fuera de las subredes. Quedan pendientes la aprobación docente, la inserción en el Word y la validación operativa de AWS.

Referencias técnicas: [grupos de destino del ALB](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-target-groups.html) y [despliegue de Gunicorn con Nginx](https://docs.gunicorn.org/en/stable/deploy.html).

## Revisión gráfica

Se retiraron los títulos, subtítulos y notas al margen. La reserva de la zona B y los enlaces locales de EC2 quedaron dentro de recuadros. Se reutilizaron los iconos AWS y de navegador del editable original, con pictogramas para los componentes internos y los respaldos. La comprobación en Chrome verificó texto contenido en recuadros, imágenes cargadas y XML con 10 iconos en arquitectura y 4 en comunicaciones. Los PNG finales miden 2700 × 1520 y 2700 × 806, respectivamente.

## Comunicaciones — 2026-11-27

Nueva revisión independiente en `output/informe2/diagramas-revision-docente`. Se verificaron 11 enlaces, 8 iconos, rótulos y referencias XML. Chrome renderizó el SVG a PNG de 2980 × 1304 y se inspeccionó visualmente. DNS .cl y la redirección se representan como configuración prevista. La salida de la subred privada y la API de IA se indican como futuras y sin partida en la estimación 24/7. No se verificó un despliegue AWS ni se abrió el XML en diagrams.net.

## Arquitectura — 2026-11-27

La segunda estimación AWS del 26 de noviembre confirma 730 horas mensuales de EC2, EBS de 20 y 30 GB, AWS Backup mensual, un ALB, dos IPv4 y RDS PostgreSQL Single-AZ. El diagrama vincula estos recursos con Internet Gateway y los tramos TCP 443, 8000 y 5432. El proveedor DNS sigue por confirmar. ACM, SSM Parameter Store, CloudWatch y los endpoints privados se representan como decisiones de diseño sin partida individual en la cotización. Se validaron 14 enlaces, 14 iconos, los rótulos y el XML. Se revisó visualmente el PNG de 3080 × 1588. El editable se comprobó por estructura XML. Aceptación docente pendiente.

## Infraestructura — 2026-11-27

La vista AWS conserva las seis subredes y elimina «Operación del piloto». Se revisó visualmente el PNG de 2256 × 1424 y se verificó que el editable conserva la página VirtualBox del original. Se cotejaron región y capacidades con el PDF a 730 horas. Las siete partidas suman USD 73,62 al mes y el total de 12 meses es USD 883,44, antes de impuestos. La comprobación concilia la aritmética del PDF.

## Revisión de cuatro figuras — 2026-12-18

Se preparó `output/informe2/diagramas-revision-docente/Diagramas corregidos - revision docente.drawio`, `Abrir diagramas en draw.io.html` y `Justificacion de los diagramas corregidos.md`. El XML contiene TC-01 (32 formas y 9 conectores), CO-01 (48 y 35), IC-01 (27 y 6) y AR-01 (43 y 16). Se comprobaron los identificadores y referencias de todos los conectores con Python 3.12, se contrastaron las aplicaciones y dependencias principales con `core/urls.py`, `core/permissions.py`, `core/media.py` y los módulos de vistas/modelos. El costo base con una zona pública Route 53 se calculó en USD 74,12 mensuales y USD 889,44 anuales. Se consultaron las tarifas oficiales de Route 53 y clases RDS. La selección del archivo local mediante Dispositivo no produjo el diálogo de carga automatizable. Se abrió CO-01 directamente mediante el enlace comprimido en diagrams.net, que identificó sus 48 formas y 35 conectores y mostró los símbolos UML. El enlace HTML de las cuatro páginas se comprobó mediante descompresión y comparación exacta con el XML original. Quedan pendientes la revisión visual de las demás páginas a escala de informe, la exportación PNG y la aceptación docente.
