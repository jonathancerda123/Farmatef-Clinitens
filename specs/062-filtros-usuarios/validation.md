# Validación 062
Implementado en checkout aislado de codex/pruebas-render; sin cambiar main ni cuentas/datos reales. Búsqueda por usuario/nombre/apellido/correo, perfil y área docente; estado activo/inactivo y paginación conservan parámetros. Área docente se limpia/deshabilita para Alumno/Administrador también en servidor. Superusuario sin perfil incluido en Administrador.

## Evidencia ejecutada
- Python 3.11.1 / Django 5.2.18, intérprete .test-artifacts/venv-demo/Scripts/python.exe; configuración independiente core.test_settings.
- manage.py test UsuarioApp.tests_filtros --settings=core.test_settings: seis pruebas correctas, 1.256 s. Roles, superusuario sin perfil, áreas/AMBOS, correo con espacios, parámetros inválidos, paginación/estado y accesos directos (403 alumno/docente, 302 anónimo).
- manage.py test homeApp UsuarioApp CliniTensDocenteApp CliniTensFichaApp FarmaTEFApp CliniTensSimulacionApp --settings=core.test_settings: 197 pruebas, 196 correctas/una omitida, 35.274 s; check sin incidencias.
- npm.cmd run build en theme/static_src: correcto, Tailwind 4.3.3. Entorno local Node 20.15; Render utiliza Node 22 según configuración existente.
- Navegador sobre HTML renderizado del template real con cuentas ficticias, CSS compilado y script local: 1280 px cuatro columnas; 390 px una columna, sin desborde horizontal. Perfil Alumno deshabilita área; Docente la habilita. Inspección visual parcial de captura (visor recorta viewport emulado); medidas DOM verificadas. No equivale a aceptación autenticada en Render.

## Límites y siguiente paso
Sin modelos, migraciones ni cambios persistentes. No se consultó .env, base local, media ni credenciales. El usuario autorizó explícitamente commit/push en codex/pruebas-render y despliegue gratuito sin modificar main. Publicación en curso. Publicar en la misma instancia gratuita, conservar main, y revisar con cuenta administradora. La matrícula TENS-2026 anterior continúa pendiente por autenticación.

## Publicación autorizada
Commit cab7d604c83ae9bcc68152bf795551233e5446c7 publicado en origin/codex/pruebas-render. Render dep-dckp3r56e07s73cvls70: Deploy succeeded | Live, 21-12-2026 17:55 GMT-3. Instancia Free existente srv-dcheof9ksfps739ufeng; RESPALDO_061 copia previa conservada; No migrations to apply. Main local conserva 1a0531ca81c73b951ae4f92e847c58059fe2f3cf; no se publicó a main. Acceso público /usuarios/ redirige correctamente a login; comprobación autenticada pendiente por sesión caducada. Próximo paso: iniciar sesión administradora y revisar búsqueda/perfil/área sin modificar cuentas.
