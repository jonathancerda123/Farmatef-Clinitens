# Validación

2026-12-17. Rama valentina, entorno venv-demo, core.test_settings y fixture en memoria.

Suite FarmaTEFApp.tests_sala y FarmaTEFApp.tests correcta: 44 pruebas ejecutadas, una omitida. Ocho pruebas JavaScript de sala-modelo y sala-isometrica correctas. La regresión contextual verifica columna, nueva pestaña, ubicación pendiente, selección F2-4, controles de ubicación únicos en la sala, rechazo de medicamento ajeno, rechazo de sala ajena y acceso de administrador al propietario correcto. Reejecutada la regresión específica después del ajuste de plantilla, correcta.

Navegador integrado sobre fixture en 8052. Clic en Ubicación del inventario creó otra pestaña con docente=1 y medicamento=1. La vista 3D quedó aria-pressed=true, el mueble correspondiente seleccionado y el frontal mostró F2-4 con clase compartimento selected. La columna trasera quedó visible y el contenido mostró el medicamento de prueba. Captura visual revisada. La pestaña recién abierta registró cero errores JavaScript.

Durante la revisión se corrigió un fallo del localizador reutilizado que intentaba escribir en indicadores presentes solo en la consulta estudiantil. La plantilla docente contextual ahora incluye esos indicadores. Se conservan las configuraciones laterales cuando el plano está desbloqueado y el frontal sigue el layout existente.

CSS y JavaScript versionados para evitar caché de la presentación anterior. Sin migraciones ni cambios de inventario, stock o ubicaciones persistidas. Prototipo local actualizado en 8021 para revisión. Aceptación de Valentina pendiente.

## Giro e inclinación del plano 3D

Se añadieron controles de cámara mediante deslizadores. Giro horizontal de 0 a 360° e inclinación de 15 a 75°. La profundidad del mobiliario se recalcula según el ángulo. Se verificó que 0 y 360° producen la misma proyección, que 180° cambia el punto de vista y que se respetan los límites verticales. Pasaron las ocho pruebas JavaScript de sala y la regresión Django del enlace de ubicación.
