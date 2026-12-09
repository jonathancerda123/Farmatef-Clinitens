# Validación

2026-12-09. La cápsula original fue copiada a static/img/farmatef-mark.png conservando píxeles y transparencia. Aplicada en marca compartida, navegación de farmacia, tarjeta de inicio, portada FarmaTEF, favicon del área y comprobante PDF. Las páginas de acceso reutilizan la marca compartida.

La boleta aprobada está integrada en el generador que usa el endpoint de descarga existente. PDF de muestra regenerado con la cápsula y revisado visualmente mediante pdftoppm. Catorce pruebas homeApp y PracticaConInventarioTests correctas con core.test_settings, incluidos descarga y permisos.

El logo azul no está disponible en la ruta recibida ni apareció en la búsqueda acotada en el escritorio e imágenes. Pendiente recibir archivo accesible para integrar identidad clínica. Revisión visual de navegación en navegador y aceptación final pendientes.

## Archivos finales y símbolo INACAP

CliniTENS.png y Cápsula sola.png recibidos en rutas accesibles. Copiados a static/img; SHA256 del PNG azul coincide con el original. El símbolo INACAP se trazó en SVG a partir de la referencia aportada, con fondo transparente y color rojo aproximado de la imagen. Se usa en páginas genéricas, acceso, favicon general y barras antiguas. Los ámbitos clínico y farmacia muestran su símbolo propio en marca, navegación, tarjetas y favicon. La portada clínica y su PDF usan el azul.

Pasaron 35 pruebas homeApp, CliniTensDocenteApp y PracticaConInventarioTests con configuración aislada. Se generó una ficha PDF con fixture y se revisó su primera página renderizada. El símbolo azul, título y campos son legibles.

Revisión en navegador integrada completada con páginas renderizadas por Django y usuarios ficticios en servidor estático 8042. Capturas de inicio y área clínica confirman símbolo INACAP en zona genérica, ambos logos en tarjetas y navegación, y marca azul en cabecera clínica. Se preservan el tamaño y las proporciones. La revisión usa páginas ficticias actualizadas, los servidores con plantillas en memoria requieren recarga del proceso para reflejar los cambios.

## Activación local solicitada

2026-12-09. Reiniciada la instancia conocida de 8021 con core.local_runtime para cargar los módulos PDF y las plantillas actuales. Verificación HTTP desde el propio proceso confirma igualdad de contenido de los tres logos y el CSS con los archivos del proyecto. Navegador recargado en 8021 confirma INACAP en el acceso. Tras el reinicio, la sesión anterior solicita autenticación nuevamente. La descarga existente usa el generador de boleta aprobado.
