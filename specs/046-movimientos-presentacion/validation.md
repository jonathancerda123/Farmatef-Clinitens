# Validación

2026-12-09. Entorno venv-demo y core.test_settings.

Nueve pruebas de tests_control_inventario correctas después del cambio, incluyendo movimiento válido, permisos y errores. Plantilla renderizada con fixture ficticia. Se conservaron los BoundFields, campos ocultos, CSRF, errores generales y apertura automática del formulario cuando hay errores.

Revisión visual de navegador. En escritorio, filtros en cuadrícula de cuatro columnas, paneles al ancho del contenido y registro abierto con controles alineados. A 390 × 844, registro y filtros en una columna con botones uniformes. Tabla dentro de región desplazable. Restablecido tamaño de navegador.

Al revisar accesibilidad se detectaron IDs repetidos en ambos formularios. Se configuró auto_id del filtro con prefijo filtro_ sin alterar nombres de parámetros GET. Árbol accesible posterior confirma etiquetas de Lote y Motivo asociadas a sus controles de filtro.

Servidor 8021 actualizado para cargar plantilla, vista y CSS. Aceptación visual de Valentina pendiente.

## Verificación conjunta previa al push

Solicitud explícita de commit/push a valentina. La suite de homeApp, UsuarioApp, CliniTensDocenteApp, CliniTensFichaApp y FarmaTEFApp ejecutó 122 pruebas, con una omitida, y terminó correctamente. Ocho pruebas de sala-modelo/sala-isometrica y cuatro de mensajes/build pasaron. makemigrations --check --dry-run con core.test_settings indicó No changes detected. git diff --check correcto. Se incluye el script de carga ficticia; la base local y sus respaldos están ignorados.
