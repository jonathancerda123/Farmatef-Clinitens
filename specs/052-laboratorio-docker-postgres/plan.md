# Plan técnico 052

[Spec](spec.md). Extender el laboratorio de 025 en qa/postgres y conservar el perfil original para ejecutar pruebas desde el anfitrión.

1. Separar configuración web de laboratorio y configuración de producción. Construcción con lista explícita de archivos y dependencias exclusivas de QA.
2. Usar ORM, allauth, CSRF y formularios actuales para sembrar y medir el flujo de un curso. Ejecutar la prueba transaccional existente en su base Django independiente.
3. Probar interrupción sin recrear PostgreSQL. Exportar base y medios por separado y restaurar en un segundo proyecto Compose con nombre y puerto propios.
4. Registrar métricas HTTP, Docker y PostgreSQL. Documentar revisión pasiva y protocolo del navegador.
5. Verificar en aislamiento y consignar impedimentos. La única persistencia añadida es la de medios sintéticos del laboratorio. El respaldo de PostgreSQL se escribe fuera del contenedor.

## Reensayo pasivo y actualización de A12

1. Revisar los avisos públicos y las opciones activas en la integración. Verificar el paquete publicado para el candidato.
2. Ejecutar el laboratorio en loopback con una base nueva y cuentas desechables. Recorrer páginas y formularios normales mediante el proxy pasivo de ZAP.
3. Comparar la regla de biblioteca vulnerable y registrar las alertas por severidad con el alcance observado. Exportar HTML y JSON sin mensajes de sesión para el ZIP de entrega.
4. Actualizar la copia del Word y revisar el flujo del anexo. Conservar la evidencia histórica del 11.
