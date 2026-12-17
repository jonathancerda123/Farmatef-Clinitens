"""Reubicación explícita del catálogo APS existente; no modifica stock ni muebles."""
import json
from cargar_arsenal_demo import ROOT, FUENTE, catalogo


def repartir(apply=False):
    from django.contrib.auth import get_user_model
    from django.db import transaction
    from FarmaTEFApp.models import Medicamento, SalaFarmacia
    from FarmaTEFApp.sala import asignar_ubicacion
    from FarmaTEFApp.geometria_sala import compartimentos
    with transaction.atomic():
        owner = get_user_model().objects.select_for_update().get(username='admin', is_superuser=True, is_active=True)
        sala = SalaFarmacia.objects.select_for_update().get(propietario=owner)
        muebles = list(sala.muebles.filter(tipo='sliding').order_by('pk'))
        if len(muebles) != 4 or any(m.filas != 7 for m in muebles):
            raise ValueError('Se requieren cuatro estantes de siete filas.')
        meds = {m.nombre:m for m in Medicamento.objects.filter(creado_por=owner, fuente_documental=FUENTE).select_related('ubicacion_farmacia')}
        rows = catalogo()
        if set(meds) != {name for name, _ in rows}:
            raise ValueError('Catálogo distinto; no se modificó nada.')
        resumen=[]
        for j,mueble in enumerate(muebles):
            start = min(j*91,363)
            tramo=rows[start:min(start+91,363)]
            slots=compartimentos(mueble)
            resumen.append({'estante':mueble.nombre,'cantidad':len(tramo),'desde':tramo[0][0],'hasta':tramo[-1][0]})
            for i,(name,_) in enumerate(tramo):
                med=meds[name];slot=slots[i*len(slots)//len(tramo)]
                old=getattr(med,'ubicacion_farmacia',None)
                if apply and (not old or (old.mueble_id,old.compartimento)!=(mueble.pk,slot)):
                    asignar_ubicacion(owner,owner,med.pk,mueble.pk,slot,sala.version)
                    sala.version+=1
        return {'aplicado':apply,'estantes':resumen}


if __name__=='__main__':
    import os,sys,django
    sys.path.insert(0,str(ROOT))
    if os.environ.get('DJANGO_SETTINGS_MODULE','core.render_demo_settings')!='core.render_demo_settings':
        raise RuntimeError('Solo demo Render.')
    os.environ['DJANGO_SETTINGS_MODULE']='core.render_demo_settings'
    django.setup()
    print('REPARTO_APS '+json.dumps(repartir('--apply' in sys.argv),ensure_ascii=False),flush=True)
