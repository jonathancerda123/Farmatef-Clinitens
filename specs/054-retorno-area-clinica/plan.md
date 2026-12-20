# Plan — 054

Extraer el enlace de ficha/ingreso.html a un parcial de components/design. Incluirlo allí, en simulacion/dau_inicio.html, simulacion/enfermeria_inicio.html y docente/estudiantes.html. Usar clases existentes mb-6 y btn-primary; no cambiar CSS ni recompilar si no se agregan utilidades. Mantener reverse de clinitens y controles de servidor. Preservar cambios locales ajenos.

Regresión en homeApp/tests.py con usuarios ficticios y core.test_settings, incluyendo retorno y URL directa denegada. Comparar el estilo y posición con la referencia en Chrome. Sin persistencia ni migraciones; reversión limitada a las plantillas, parcial y prueba de esta spec.
