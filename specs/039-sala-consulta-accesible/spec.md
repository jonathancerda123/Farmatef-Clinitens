# 039 — Sala bloqueada y mueble accesible

Fecha: 2026-12-09. Fuente: correcciones explícitas de la usuaria/docente; implementación autorizada por la solicitud. Aceptación humana pendiente.

## Corrección posterior solicitada

La usuaria señala que el estante sigue pequeño y solicita recuperar la configuración lateral al desbloquear. En consulta bloqueada, mantener el frontal junto al plano, ampliar la superficie del mueble y colocar su contenido debajo para no dividir su ancho. En edición, recuperar plano/configuración lado a lado como antes; el frontal ampliado queda en la siguiente fila. Esta preferencia posterior sustituye la decisión inicial de ubicar siempre el editor debajo. Mantener estados/permisos y datos. Versionar URL del CSS específico para evitar que la caché conserve el layout anterior observado en la captura.

## Problema y alcance

Con el plano bloqueado se siguen mostrando controles deshabilitados de configuración; la vista frontal del mueble está después del plano y del panel largo. La usuaria solicita ocultar configuraciones al bloquear y subir el mueble para hacerlo accesible.

RF-039-01: en gestión, plano bloqueado oculta todo el panel de configuración (medidas, propiedades, asignación y guardado); conserva sala, mueble, contenido y acción Desbloquear plano. Al desbloquear reaparece la configuración sin pérdida de datos.

RF-039-02: plano y frontal del mueble seleccionado aparecen juntos en la zona superior de consulta, dos columnas en escritorio y plano compacto seguido del mueble en móvil. Selección de compartimentos muestra contenido junto al mueble. Configuración editable debajo, sin empujar el frontal. Selección de entrada no muestra frontal vacío.

RF-039-03: preservar permisos/CSRF/versiones/CAS/bloqueo servidor, muebles, medicamentos, stock y consulta estudiantil. Bloqueo no permite geometría por teclado/arrastre ni POST directo. No modificar persistencia, migraciones, dependencias o datos locales para probar.

RF-039-04: teclado, foco visible, títulos H2/H3 y orden DOM coherente. Comprobar escritorio 1440, tableta 768 y móvil 390 sin desborde horizontal; verificar selección y bloqueo/desbloqueo con fixture.

## Decisión visual

Conservar tokens de marca: canvas #F5F7FB, superficie #FFFFFF, texto #212E42, secundario #536379, jade #008568 y navegación #243B64; fuentes Segoe UI/Trebuchet MS existentes. Consulta prioritaria: plano a izquierda, mueble y contenido a derecha; controles docentes debajo. Evitar una cabecera adicional o nuevos adornos. Esta estructura resuelve la distancia concreta observada en las capturas. Sin cambios de ilustración Anatomy ni de colores.

Permisos existentes: docente Farmacia/Ambos por propietario; ADMIN/superusuario activo según alcance actual, alumno solo su consulta autorizada, anónimo redirigido. Ocultar controles es presentación; servicios siguen autorizando. Sin commit/push/despliegue.
