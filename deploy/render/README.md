# Demo temporal gratuita en Render

Demo publicada el 2026-12-16: https://clinitens-farmatef-demo.onrender.com/accounts/login/ . Primer deploy exitoso de a7389be, con PostgreSQL y Web Service Free. Administrador `admin` activado; tres variables iniciales retiradas y nuevo ingreso comprobado después del despliegue. Contraseña ingresada por la usuaria directamente, no incluida en código ni documentación. Pruebas autenticadas de negocio pendientes. Solo datos ficticios; correo desactivado y adjuntos temporales. No usar core.test_settings, core.local_runtime ni SQLite para el servidor público.

PostgreSQL 17.12 en Oregon, Free/1 GB, vencimiento mostrado 15/01/2027. Servicio web Python 3/Free, actualizaciones manuales, rama codex/pruebas-render; main sin cambios. Las cuentas y datos locales no se transfirieron. Los pasos siguientes documentan la configuración usada y las verificaciones pendientes.

Acceso por código de taller habilitado el 16/12: CLINITENS_TALLER_INVITADOS=1, commit 24b76df desplegado y enlace/formulario público comprobados. Los códigos se generan desde la gestión docente de talleres para casos publicados de esta base de demostración; no se copian los códigos ni casos de la instalación local. El formulario acepta código y alias ficticio conforme a 051.

Revisado el 2026-12-16: la rama de prueba se actualizó a valentina 817a5f0, que ya reúne main y los cambios clínicos de Jonathan. Incluye la versión guardada de sala 2D/3D, movimientos, métricas y talleres. No incluye el manual 047 sin commit ni los datos de la base local.

## Pasos para el primer despliegue

1. Revisar y publicar únicamente la preparación de `codex/pruebas-render` en GitHub, tras la autorización requerida por AGENTS.md. No conectar el servicio al main antiguo para este ensayo.
2. En el panel Render, crear **Postgres → Free**. Nombre sugerido `clinitens-demo-db`; anotar región y vencimiento. No seleccionar instancias de pago ni añadir método de pago para esta demo.
3. Crear **Web Service → Public Git Repository** con el repositorio indicado abajo y seleccionar `codex/pruebas-render`. Si la interfaz no permite elegir la rama, detener y revisar la conexión Git; no desplegar main por sustitución silenciosa.
4. Seleccionar Python y **Free**, en la misma región de la base. Configurar los comandos y variables de las tablas siguientes; mantener actualizaciones manuales.
5. Copiar la conexión interna PostgreSQL a DATABASE_URL dentro de Render, generar SECRET_KEY e ingresar personalmente las tres variables del administrador inicial. No compartir esos valores por chat, Git ni capturas.
6. Iniciar el despliegue; revisar instalación, Tailwind, collectstatic, migraciones y arranque Gunicorn. Comprobar el enlace HTTPS y acceso del administrador. Si solicita verificación financiera o un recurso de pago, detener el flujo.
7. Retirar las tres variables iniciales del administrador y comprobar que conserva su acceso tras el siguiente arranque. Preparar cuentas, curso y catálogo ficticios mediante la aplicación.
8. Probar permisos por URL directa, dispensación, documentos y conservación de registros después de reiniciar y desplegar. Preparar exportación/restauración antes de usar la demo para una presentación.

Crear PostgreSQL el 16/12 daría un vencimiento aproximado el 15/01/2027; registrar siempre el valor exacto del panel. No existe garantía de disponibilidad Free durante la defensa. Mantener una copia local ficticia lista para presentar.

## Configuración manual propuesta

- Repositorio público: https://github.com/jonathancerda123/Farmatef-Clinitens . Comprobar acceso antes de publicar; se puede usar Public Git Repository sin conceder permisos adicionales a GitHub.
- Rama de preparación: codex/pruebas-render; tras revisión e integración, usar main.
- Runtime: Python. Instance Type: **Free**. Una sola instancia. No agregar disco ni servicios de pago.
- Build Command: `bash deploy/render/build.sh`.
- Start Command: `bash deploy/render/start.sh`.
- Auto-Deploy: Off/manual. Con Public Git Repository los despliegues son manuales.
- Python: añadir `.python-version` con `3.12`; Render elige el parche disponible. Node: `NODE_VERSION=22`.
- PostgreSQL: **Free**, misma región que la aplicación; registrar creación/vencimiento reales. Usar su conexión interna como DATABASE_URL. No crear antes de que el código esté publicado y preparado.

Variables del servicio:

| Variable | Valor / origen |
|---|---|
| CLINITENS_RENDER_DEMO | 1 |
| CLINITENS_TALLER_INVITADOS | 1 para mostrar y habilitar el ingreso con código de taller de 051; desactivado por defecto |
| DJANGO_SETTINGS_MODULE | core.render_demo_settings |
| SECRET_KEY | Generado aleatoriamente en Render, al menos 50 caracteres; nunca en Git ni capturas |
| DATABASE_URL | Conexión interna de PostgreSQL ficticio; no compartir por chat |
| NODE_VERSION | 22 |
| RENDER_EXTERNAL_HOSTNAME | Render lo proporciona automáticamente |
| DJANGO_SUPERUSER_USERNAME / EMAIL / PASSWORD | Alta opcional inicial; ingresar personalmente en Render; retirar las tres tras comprobar acceso |

La cuenta inicial solo se crea si el nombre no existe; no restablece cuentas. No hay una contraseña predefinida en el código. No usar credenciales de la instalación local. El administrador puede crear docentes y alumnos ficticios desde la aplicación.

En la demo publicada ya se retiraron DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_EMAIL y DJANGO_SUPERUSER_PASSWORD. El administrador permanece en PostgreSQL: no volver a agregar esas variables para entrar. Se verificaron cierre de sesión y nuevo ingreso el 16/12 tras un despliegue sin ellas.

## Límites explícitos de esta primera demo

Los registros se guardarán en PostgreSQL; los adjuntos subidos al contenedor se perderán al reiniciar, suspender o actualizar. Esta primera configuración no demuestra persistencia de fotos, documentos ni otros medios. No copiar la carpeta media local. PDF y Excel generados para descargar pueden probarse; no implican almacenamiento permanente de esos archivos. La entrega privada sigue pasando por las vistas existentes; WhiteNoise solo sirve estáticos.

El correo está desactivado con backend dummy: recuperación por correo no disponible. No enviar enlaces de recuperación a logs. Para habilitar correo o adjuntos persistentes hace falta resolver un proveedor gratuito y verificar sus condiciones, permisos y cuotas antes de ampliar la demo.

Un worker síncrono reduce el uso de memoria y conserva la coherencia de la caché local de credenciales de un uso. Sus tokens caducan también al reiniciar. No aumentar workers sin diseñar y probar caché compartida. No es evidencia de capacidad para un curso completo.

El arranque aplica migraciones versionadas a la base de demo. Antes de desplegar cambios con migraciones nuevas, exportar y ensayar recuperación; un rollback de código no restaura la base. No activar despliegues durante la defensa.

## Verificación antes de aceptar la demo

1. Instalar/build en Linux, comprobar logs sin secretos y HTTPS sin bucles.
2. Crear administrador mediante variables, probar login y retirar las tres variables iniciales.
3. Crear curso, docente, alumno y stock ficticios; probar permisos, ficha, dispensación y documentos.
4. Reiniciar y volver a desplegar: verificar que PostgreSQL conserva registros; dejar explícita la pérdida esperada de adjuntos temporales.
5. Probar concurrencia de stock, exportación y restauración de datos ficticios. No ejecutar una carga masiva contra Free.
6. Registrar consumos y fecha de vencimiento; mantener copia local demostrable y privada. Abrir la página antes de la defensa para completar el arranque tras suspensión.

PostgreSQL Free dura 30 días, tiene 1 GB y no incluye respaldos administrados. El Web Service Free se suspende tras 15 minutos sin tráfico. Reconfirmar cuotas y ausencia de pagos en el panel.

Fuentes: https://render.com/docs/free · https://render.com/docs/deploy-django · https://render.com/docs/python-version · https://render.com/docs/deploys

## Adjuntos clínicos de la demo (061)
La revisión 061 conserva contenidos clínicos en la misma base PostgreSQL gratuita (ArchivoDemo), accesibles solo mediante el proxy privado y los permisos existentes. Presupuesto de demo: 50 MiB por archivo y 256 MiB en total. No aumenta la vigencia/capacidad del PostgreSQL Free ni reemplaza el respaldo local. Perfiles y otros medios ajenos al catálogo clínico conservan su almacenamiento previo.

Al arrancar, respaldo_adjuntos061.py conserva una copia consistente interna de tablas clínicas antes de migrate, sin reemplazar un snapshot previo. La migración 0009 agrega la tabla y selecciona el backend solo en Render; no borra relaciones ni binarios. No revertir 0009 si tiene contenidos: exportarlos y preparar una recuperación coordinada primero. Copias originales, manifiestos y archivos nunca van en Git. Las rutas de recuperación vuelven a cargar únicamente un archivo faltante sobre su asociación actual; rechazan sobrescrituras y conservan padre/publicación. Retirar una asociación no purga los bytes compartidos.

Comprobar /healthz/adjuntos061/ para distinguir código efectivo de estado Live del panel. Después comprobar miniaturas y cancelar la confirmación de retiro, sin usar fotos existentes como datos desechables.

Actualización de persistencia: 0010 conserva los registros ya recuperados y divide nuevas cargas en fragmentos de 512 KiB para evitar una sentencia binaria grande. La lectura reconstruye un temporal privado con memoria acotada y verifica tamaño/SHA-256; no es almacenamiento público ni purga automática. No revertir 0010 con fragmentos guardados: conservar tabla/formato o exportar contenidos antes de una recuperación coordinada.
