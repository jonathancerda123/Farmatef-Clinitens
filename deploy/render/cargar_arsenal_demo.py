"""Carga aditiva explícita para admin en la demo; no forma parte del arranque normal."""
import argparse
import json
import os
import sys
import unicodedata
from datetime import timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
FUENTE = "Arsenal Farmacoterapéutico APS 2024–2026"
PREFIX = "SIM-APS-R261217-"


def orden(text):
    return "".join(c for c in unicodedata.normalize("NFD", text.casefold())
                   if not unicodedata.combining(c))


def catalogo():
    rows = json.loads((ROOT / "FarmaTEFApp/data/arsenal_aps_2024_2026.json").read_text(encoding="utf-8"))
    rows.sort(key=lambda r: (orden(r["nombre"]), orden(r["concentracion"]), orden(r["forma"])))
    names = [f"{r['nombre'].title()} - {r['concentracion']} - {r['forma'].title()}" for r in rows]
    if len(rows) != 363 or len(set(names)) != 363 or max(map(len, names)) > 160:
        raise ValueError("Catálogo fuente inesperado; no se modificó nada.")
    return list(zip(names, rows))


def cargar(*, apply=False):
    from django.contrib.auth import get_user_model
    from django.db import transaction
    from django.utils import timezone
    from FarmaTEFApp.models import Medicamento, LoteInventario, SalaFarmacia, MovimientoInventario
    from FarmaTEFApp.movimientos import registrar_alta
    from FarmaTEFApp.sala import asignar_ubicacion
    from FarmaTEFApp.geometria_sala import compartimentos

    rows = catalogo()
    with transaction.atomic():
        owner = get_user_model().objects.select_for_update().get(username="admin", is_active=True, is_superuser=True)
        sala = SalaFarmacia.objects.select_for_update().get(propietario=owner)
        muebles = list(sala.muebles.all())
        if len(muebles) != 1 or muebles[0].tipo != "sliding" or muebles[0].filas != 7:
            raise ValueError("La sala difiere del estante revisado; abortar para revisar distribución.")
        mueble = muebles[0]
        slots = compartimentos(mueble)
        existing = Medicamento.objects.filter(creado_por=owner, fuente_documental=FUENTE)
        if existing.exists():
            if (set(existing.values_list("nombre", flat=True)) != {name for name, _ in rows}
                    or LoteInventario.objects.filter(medicamento__in=existing, numero_lote__startswith=PREFIX).count() != 363
                    or existing.filter(ubicacion_farmacia__mueble=mueble).count() != 363
                    or MovimientoInventario.objects.filter(lote__medicamento__in=existing, lote__numero_lote__startswith=PREFIX, motivo="ingreso").count() != 363):
                raise ValueError("Carga previa parcial o ajena; requiere revisión, sin escrituras.")
            return {"estado": "ya_cargado", "presentaciones": 363}
        otros = Medicamento.objects.filter(creado_por=owner).exclude(nombre="PRUEBA Render ubicación 17-12")
        if otros.exists():
            raise ValueError("Inventario cambió desde la revisión; no se sobrescribe ni se duplica.")
        summary = {"estado": "aplicado" if apply else "vista_previa", "presentaciones": 363,
                   "lotes": 363, "ubicaciones": 363, "compartimentos": len(slots),
                   "unidades": sum(20 + (i * 17) % 221 for i in range(363)),
                   "precio_min": 100, "precio_max": 20000,
                   "primero": rows[0][0], "ultimo": rows[-1][0]}
        if not apply:
            return summary
        today = timezone.localdate()
        for i, (name, row) in enumerate(rows):
            medicine = Medicamento(
                nombre=name, precio=100 * (1 + (i * 37) % 200), principio_activo=row["nombre"],
                concentracion=row["concentracion"], forma_farmaceutica=row["forma"],
                clasificacion=row["clasificacion"], fuente_documental=FUENTE,
                observaciones=(row["observaciones"] + " | Precio, stock, lote y ubicación ficticios para simulación.").strip(" |"),
                stock_minimo=10, dias_alerta_vencimiento=90, creado_por=owner,
            )
            medicine.full_clean()
            medicine.save()
            lote = LoteInventario(medicamento=medicine, numero_lote=f"{PREFIX}{i+1:03d}",
                                  vence_el=today + timedelta(days=180 + (i * 43) % 550),
                                  unidades=20 + (i * 17) % 221, registrado_por=owner, es_simulado=True)
            registrar_alta(lote, owner)
            # Tramos alfabéticos contiguos: 10–11 presentaciones por compartimento.
            slot = slots[i * len(slots) // len(rows)]
            asignar_ubicacion(owner, owner, medicine.pk, mueble.pk, slot, sala.version)
            sala.version += 1
        return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if os.environ.get("DJANGO_SETTINGS_MODULE", "core.render_demo_settings") != "core.render_demo_settings":
        raise RuntimeError("Ejecutar únicamente en la demo Render.")
    os.environ["DJANGO_SETTINGS_MODULE"] = "core.render_demo_settings"
    import django
    django.setup()
    from django.conf import settings
    if settings.SETTINGS_MODULE != "core.render_demo_settings":
        raise RuntimeError("Configuración no permitida.")
    print("ARSENAL_DEMO " + json.dumps(cargar(apply=args.apply), ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
