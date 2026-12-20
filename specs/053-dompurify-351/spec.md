# 053 — Incorporación de DOMPurify 3.5.1

2026-12-17. La solicitud autoriza incorporar DOMPurify 3.5.1 al proyecto y al paquete de entrega, verificar el recurso servido en laboratorio y actualizar el anexo A12.

QA-052-06 detectó la biblioteca 3.4.16 y verificó el candidato 3.5.1 en una copia de laboratorio. Esta incorporación sincroniza la distribución web y su licencia con la dependencia npm. La plantilla base incluye una versión en la URL del recurso para renovar la caché. Se mantienen la interfaz de sanitización y los permisos existentes.

| Requisito | Aceptación |
| --- | --- |
| RF-053-01 | Manifiesto, lock y archivo local corresponden a 3.5.1 y el paquete oficial coincide con la integridad fijada. |
| RF-053-02 | El HTML referencia el recurso versionado y el cuerpo HTTP servido desde los estáticos recolectados del proyecto tiene el mismo SHA-256 que el paquete oficial. |
| RF-053-03 | A12 registra la incorporación y el ensayo con cuentas ficticias. El ZIP contiene los archivos de corrección y los resultados anteriores y actuales. |

La corrección afecta archivos estáticos, plantilla y metadatos npm. La validación se realiza en un laboratorio aislado con PostgreSQL y datos ficticios.
