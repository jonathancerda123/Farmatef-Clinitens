# 041 — Comprobante de dispensación en formato ticket

Solicitud de Valentina de mejorar el realismo visual de la boleta PDF. Implementación autorizada por la solicitud.

El endpoint de comprobante existente generará un ticket de 80 mm, con identidad FarmaTEF, folio de dispensación, receta, fecha, persona ficticia, detalle por lote y total de unidades. Debe admitir nombres largos y múltiples páginas y conservar los permisos existentes.

La persistencia actual carece de precio histórico de entrega. La propuesta presenta cantidades y conserva la identificación de simulación educativa. La aceptación visual del docente queda pendiente.

## Referencia visual posterior

La usuaria aporta un ticket con marca, documento, estudiante/docente, paciente, detalle vertical, recuadro de vista previa, autorización, código de barras y QR. Adaptar esa jerarquía con tipografía compacta y separadores discontinuos. Los campos ausentes en el modelo se presentan con guion. Los códigos identifican el folio de simulación. La muestra usa vista previa y la descarga registrada usa dispensación simulada.
