# Validación

2026-12-09. Entorno venv-demo, configuración core.test_settings.

- Once pruebas de FarmaTEFApp.tests.PracticaConInventarioTests correctas, incluida descarga PDF y denegación a otro estudiante.
- Muestra de tres medicamentos ficticios generada y revisada mediante pdftoppm. Ancho de 80 mm, una página.
- Caso de 70 líneas con nombres extensos y caracteres de marcado generado correctamente en 15 páginas. Revisada visualmente la segunda página, con cabecera de tabla repetida, cantidades y folio.
- git diff --check correcto. Poppler emitió avisos de fuentes Symbol/ArialUnicode al renderizar. Los textos Helvetica se ven correctamente en las imágenes inspeccionadas.
- Muestra disponible en output/pdf/boleta-farmatef-muestra.pdf. Pendiente aceptación docente y comprobación en el servidor local después de recargar su proceso.

## Adaptación a la referencia de la usuaria

Encabezado con símbolo farmacéutico vectorial, datos en dos columnas, separadores discontinuos, secciones de paciente y medicamentos, recuadro de estado, Code128 y QR generados con ReportLab. La muestra se marca PREVIEW y el comprobante registrado codifica su folio. RUT, edad, sexo, diagnóstico y autorización quedan con guion porque el modelo carece de esos datos.

Muestra renderizada y revisada completa, una página de 80 × 234 mm aproximadamente. Las once pruebas del flujo volvieron a pasar. Caso de 70 líneas generado correctamente. El símbolo se simplificó a una cruz monocroma. Aceptación visual pendiente.
