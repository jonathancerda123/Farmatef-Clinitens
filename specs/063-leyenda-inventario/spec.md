# 063 — Retirar leyenda repetida del inventario
Solicitud explícita: retirar el texto « | Precio, stock, lote y ubicación ficticios para simulación.». Alcance: presentación del inventario, conservar observaciones originales y todos los datos persistidos. Sin cambios de permisos, modelos, migraciones o estilos. No modificar main.
Aceptación: la leyenda exacta deja de mostrarse; otras observaciones y escape HTML se conservan; si no queda texto no se dibuja una línea vacía.
