"""Carga acotada de movimientos educativos del catálogo APS de valita."""
import argparse
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
from uuid import NAMESPACE_URL, uuid5
from datetime import datetime, timezone as utc

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
parser = argparse.ArgumentParser()
parser.add_argument("--apply", action="store_true")
parser.add_argument("--database", type=Path)
args = parser.parse_args()
if args.database:
    database = args.database.resolve()
    if not database.is_relative_to(ROOT / ".test-artifacts"):
        raise SystemExit("El ensayo debe usar .test-artifacts.")
    os.environ["CLINITENS_TEST_DATABASE"] = str(database)
    os.environ["DJANGO_SETTINGS_MODULE"] = "core.test_settings"
else:
    os.environ["DJANGO_SETTINGS_MODULE"] = "core.local_runtime"

import django
django.setup()
from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import Sum
from FarmaTEFApp.models import LoteInventario, MovimientoInventario
from FarmaTEFApp.movimientos import mover_stock

PREFIX = "SIM-METRICAS-044"
owner = get_user_model().objects.get(username="valita", is_active=True)


def cargar(apply):
    lots = LoteInventario.objects.filter(
        medicamento__creado_por=owner, medicamento__activo=True,
        medicamento__fuente_documental="Arsenal Farmacoterapéutico APS 2024–2026",
        es_simulado=True,
    ).select_related("medicamento").order_by("medicamento_id", "pk")
    seen = set()
    plan = []
    for lot in lots:
        if lot.medicamento_id in seen:
            continue
        seen.add(lot.medicamento_id)
        index = len(seen) - 1
        if index >= 36:
            break
        for reason, quantity in [
            ("venta" if index < 24 else "dispensacion", 2 + (index * 7) % 25),
            *([("ajuste", 1 + index % 3)] if index < 8 else []),
        ]:
            operation = uuid5(NAMESPACE_URL, f"{PREFIX}/{owner.pk}/{lot.pk}/{reason}")
            previous = MovimientoInventario.objects.filter(operacion=operation).first()
            if previous:
                if previous.actor_id != owner.pk or previous.lote_id != lot.pk or previous.motivo != reason:
                    raise RuntimeError("Operación existente inconsistente.")
                continue
            quantity = min(quantity, lot.unidades // 4)
            if quantity < 1:
                continue
            if apply:
                movement = mover_stock(owner, lot.pk, "salida", quantity, reason,
                                       PREFIX + " · Demostración ficticia del dashboard.", operation)
                assert movement.saldo_posterior == movement.saldo_anterior - quantity
            plan.append({"lote": lot.pk, "motivo": reason, "cantidad": quantity})
    return plan


if not args.apply:
    preview = cargar(False)
    print(json.dumps({"movimientos_propuestos": len(preview),
                      "unidades": sum(row["cantidad"] for row in preview)}, ensure_ascii=False))
    raise SystemExit

backup = None
if not args.database:
    directory = ROOT / ".test-artifacts" / "metricas044" / datetime.now(utc.utc).strftime("%Y%m%dT%H%M%SZ")
    directory.mkdir(parents=True, exist_ok=False)
    backup = directory / "respaldo.sqlite3"
    rehearsal = ROOT / ".test-artifacts" / f"metricas044-ensayo-{directory.name}.sqlite3"
    with sqlite3.connect(str(settings.DATABASES["default"]["NAME"])) as source:
        for destination in (backup, rehearsal):
            with sqlite3.connect(destination) as target:
                source.backup(target)
                assert target.execute("PRAGMA quick_check").fetchone()[0] == "ok"
    subprocess.run([sys.executable, str(Path(__file__).resolve()), "--database", str(rehearsal), "--apply"], check=True)

with transaction.atomic():
    plan = cargar(True)
    # Una segunda ejecución dentro de la transacción debe ser inocua.
    assert cargar(True) == []
    totals = list(MovimientoInventario.objects.filter(
        actor=owner, observacion__startswith=PREFIX,
    ).values("motivo").annotate(unidades=Sum("cantidad")).order_by("motivo"))
    assert all(lot.unidades >= 0 for lot in LoteInventario.objects.filter(
        medicamento__creado_por=owner, es_simulado=True,
    ))
result = {"movimientos_nuevos": len(plan), "totales_ficticios": totals,
          "respaldo": str(backup) if backup else None}
if backup:
    (backup.parent / "resultado.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(result, ensure_ascii=False))
