# Validación

2026-12-09, Windows, Django 5.2.18 con el entorno venv-demo y core.test_settings. El intérprete target de 004 no estaba instalado en este checkout.

- Pasaron las 27 pruebas de `manage.py test FarmaTEFApp.tests_sala FarmaTEFApp.tests_control_inventario --settings=core.test_settings`, incluidos accesos por URL y permisos.
- Pasaron las ocho pruebas de `node --experimental-default-type=module --test static/js/sala-isometrica.test.mjs static/js/sala-modelo.test.mjs`. Incluyen las cuatro orientaciones, siete tipos de elemento, sala vacía y nombres escapados.
- Chrome abrió páginas renderizadas por Django con una fixture de doce muebles. En consulta bloqueada se seleccionó un estante con Enter y se conservó al volver a 2D. En edición se alternó con un cambio de nombre pendiente. También se alternó en la vista estudiantil. Se revisó la captura a 1440 × 960 y se comprobó el ancho de página a 390 px.
- Resource Timing registró cero solicitudes del dibujante al abrir en 2D. Al activar 3D se recibió una respuesta de 4.972 bytes de contenido (5.272 bytes transferidos en el servidor local de revisión). Al regresar a 3D en la misma página el contador siguió en uno. La medición corresponde al módulo adicional, con los estilos y el controlador del selector en los recursos habituales.

Pendiente la evaluación de legibilidad y utilidad por el docente en su equipo.

Tras el aviso de que el botón pasaba inadvertido, la plantilla presenta ambos botones desde el primer renderizado. En Chrome con la fixture bloqueada se comprobó que «Ver en 3D» quedaba dentro de la ventana inicial a 390 y 1440 px y que un clic en su centro abría la perspectiva. La sesión disponible en el navegador integrado requería autenticación para la ruta docente.
