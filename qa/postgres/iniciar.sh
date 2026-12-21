#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."

if ! command -v docker >/dev/null; then
    printf '%s\n' 'Docker Engine no está instalado en Ubuntu.' >&2
    exit 1
fi

docker_cli=(docker)
if ! docker info >/dev/null 2>&1; then
    sudo -v
    docker_cli=(sudo docker)
fi
compose=("${docker_cli[@]}" compose --env-file qa/postgres/compose.env -f qa/postgres/compose.yaml)
evidence=.test-artifacts/postgres-052
run=$(date +%Y%m%d-%H%M%S)
mkdir -p "$evidence"

"${docker_cli[@]}" version | tee "$evidence/$run-docker.txt"
"${compose[@]}" version
"${compose[@]}" config --quiet
"${compose[@]}" build web
"${compose[@]}" up -d --wait postgres
"${compose[@]}" exec -T postgres psql -X -v ON_ERROR_STOP=1 -U clinitens_qa -d clinitens_qa \
    -c 'SELECT version(); CREATE EXTENSION IF NOT EXISTS pg_stat_statements;'
"${compose[@]}" run --rm --no-deps web python manage.py migrate --noinput
test_log="$evidence/$run-PT-05.txt"
"${compose[@]}" run --rm --no-deps web python manage.py test \
    FarmaTEFApp.tests.DispensacionConcurrenteTests --noinput --verbosity 2 2>&1 | tee "$test_log"
if ! grep -q '^Ran 1 test in ' "$test_log" || ! grep -qx 'OK' "$test_log"; then
    printf '%s\n' 'PT-05 debe mostrar una prueba aprobada sin omisiones.' >&2
    exit 1
fi
"${compose[@]}" up -d --wait web
"${compose[@]}" exec -T web python -m qa.postgres.lab seed
"${compose[@]}" exec -T web python -m qa.postgres.lab verify --expected 0
"${compose[@]}" exec -T web python -m qa.postgres.lab smoke --expected 0
printf '%s\n' 'Laboratorio disponible en http://127.0.0.1:8052/accounts/login/'
