# Validación
Pendiente; cambios locales en rama Render, sin main ni datos reales. Reversión por código. Sin migración/dependencia.

## Evidencia local
Once pruebas JS de filtros/geometría/isometría correctas mediante node --experimental-default-type=module --test static/js/sala-filtros.test.mjs static/js/sala-modelo.test.mjs static/js/sala-isometrica.test.mjs (Node20.15 requiere indicador para estos módulos .js; primer intento sin indicador falló por CommonJS, no por lógica). Tres nuevas cubren tildes/mayúsculas, combinación de palabras, estante/sin ubicación, vacío/limpieza/orden, inmutabilidad y ámbito autorizado.
Treinta pruebas Django de sala/plano común/inventario correctas en 0.768 s con venv-demo/core.test_settings. Render real con datos ficticios en memoria 200 y campos/IDs de búsqueda, mueble, limpiar y contador comprobados en HTML. CSS propio adaptable, sin nuevas utilidades Tailwind ni build necesario. Versiones de CSS/JS de la plantilla actualizadas a 070-1. Stock/ubicaciones/permisos no reciben escrituras.
Revisión visual intentada en ventana de prueba local, interrumpida por entrada del usuario detectada en el navegador; no se declara validación visual escritorio/móvil. No se alteró ni publicó la sesión real. Pendiente revisión visual y autorización específica de commit/push/despliegue para este nuevo alcance. Sin main ni datos reales.

Publicación y despliegue gratuitos autorizados expresamente por la usuaria, sin main/stock/ubicaciones. Revisión local de navegador sigue interrumpida por entrada del usuario, sin declarar evidencia visual aún. Render ficticio y pruebas lógicas existentes repetidas antes de publicar; comprobación pública pendiente.
