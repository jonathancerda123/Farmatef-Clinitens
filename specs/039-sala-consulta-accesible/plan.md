# Plan — 039

[Spec](spec.md). Implementación solicitada explícitamente. Cambios previos de 037/038 se preservan.

Corrección posterior: una sola cuadrícula contiene plano, frontal y editor. En consulta muestra plano/frontal; en edición muestra plano/editor y frontal ampliado en la fila siguiente, recuperando la disposición previa expresamente solicitada. Ampliar SVG mediante CSS sin alterar geometría/punteros, sin generar imágenes ni modificar Anatomy. Superficie clara y contenido debajo en consulta; CSS con URL versionada. Validar ambos estados y caché con fixture aislada; reiniciar servidor habitual al cerrar.

1. Reorganizar templates/pages/farmatef/sala.html: frontal junto al mapa; panel docente debajo, hidden cuando bloqueado desde servidor. Conservar elementos/IDs de formularios para inicialización JS y CSRF/versiones. Consulta estudiantil mantiene su selector antes del plano.
2. Ajustar static/css/sala-farmacia.css: dos columnas de consulta; frontal con contenido debajo; mapa compacto en móvil; panel docente ancho acotado, touch-action permite scroll cuando bloqueado. Selección accesible por teclado; hints según estado.
3. Sin cambios de modelos/vistas/servicios. Reutilizar scripts actuales; si hay ajustes de enfoque, conservar selección y módulo activo. No aplicar nuevas migraciones ni alterar base habitual para pruebas.
4. Check y regresiones de sala/control inventario aisladas; build Tailwind. Navegador con fixture independiente (core.test_settings), verificar bloqueado/desbloqueado/selección/contenido a 1440/768/390 y registrar límites.

Recuperación: revertir selectivamente cambios 039 y reconstruir estilos; base no cambia. No restaurar archivos ajenos.
