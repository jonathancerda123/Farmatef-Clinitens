# 058 — Búsqueda de inventario por código de barras

Solicitud del usuario, 2026-12-18. Implementación autorizada en FarmaTEF.

- RF-058-01. El campo Buscar medicamento acepta el código de barras almacenado del producto, incluso con ceros iniciales. Conserva la búsqueda por nombre, principio activo, clasificación, presentación y lote, y los filtros existentes.
- RF-058-02. El buscador vacío no presenta texto de ejemplo ni controles adicionales. Se conserva su etiqueta y el envío del formulario con Enter o Filtrar.

La búsqueda opera sobre los medicamentos activos autorizados por la vista. Sin cambios de esquema, datos, permisos ni flujos de inventario.
