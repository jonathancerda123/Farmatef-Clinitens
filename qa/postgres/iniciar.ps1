$ErrorActionPreference = 'Stop'

if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    throw 'Docker no está en PATH. Abre Docker Desktop con contenedores Linux y vuelve a abrir PowerShell.'
}

function Invoke-LabDocker {
    $ErrorActionPreference = 'Continue'
    & docker @args
    if ($LASTEXITCODE -ne 0) {
        throw "Docker terminó con código $LASTEXITCODE al ejecutar: $($args -join ' ')"
    }
}

$compose = @('compose', '--env-file', 'qa/postgres/compose.env', '-f', 'qa/postgres/compose.yaml')
$evidence = '.test-artifacts/postgres-052'
$run = Get-Date -Format yyyyMMdd-HHmmss

Push-Location (Join-Path $PSScriptRoot '../..')
try {
    New-Item -ItemType Directory -Force $evidence | Out-Null
    Invoke-LabDocker version | Tee-Object "$evidence/$run-docker.txt"
    Invoke-LabDocker @compose version
    Invoke-LabDocker @compose config --quiet
    Invoke-LabDocker @compose build web
    Invoke-LabDocker @compose up -d --wait postgres
    Invoke-LabDocker @compose exec -T postgres psql -X -v ON_ERROR_STOP=1 -U clinitens_qa -d clinitens_qa -c 'SELECT version(); CREATE EXTENSION IF NOT EXISTS pg_stat_statements;'
    Invoke-LabDocker @compose run --rm --no-deps web python manage.py migrate --noinput
    $testLog = "$evidence/$run-PT-05.txt"
    Invoke-LabDocker @compose run --rm --no-deps web python manage.py test FarmaTEFApp.tests.DispensacionConcurrenteTests --noinput --verbosity 2 2>&1 |
        Tee-Object $testLog
    if (-not (Select-String -Path $testLog -Pattern '^Ran 1 test in ' -Quiet) -or
        -not (Select-String -Path $testLog -Pattern '^OK$' -Quiet)) {
        throw 'PT-05 debe mostrar una prueba ejecutada y aprobada sin omisiones.'
    }
    Invoke-LabDocker @compose up -d --wait web
    Invoke-LabDocker @compose exec -T web python -m qa.postgres.lab seed
    Invoke-LabDocker @compose exec -T web python -m qa.postgres.lab verify --expected 0
    Invoke-LabDocker @compose exec -T web python -m qa.postgres.lab smoke --expected 0
    Write-Output 'Laboratorio disponible en http://127.0.0.1:8052/accounts/login/'
}
finally {
    Pop-Location
}
