"""Opciones ficticias para que la solicitud se resuelva a partir de la consigna."""


OPCIONES_SIM = (
    {"id": "sim-catalogo-a", "examen": "Panel de práctica SIM A", "muestra": "Muestra educativa A", "tubo": "Tubo SIM A"},
    {"id": "sim-catalogo-b", "examen": "Panel de práctica SIM B", "muestra": "Muestra educativa B", "tubo": "Tubo SIM B"},
    {"id": "sim-catalogo-c", "examen": "Panel de práctica SIM C", "muestra": "Muestra educativa C", "tubo": "Tubo SIM C"},
)


def catalogo_del_caso(caso):
    return {
        str(examen["id"]): examen
        for examen in (*OPCIONES_SIM, *(caso.ordenes_laboratorio or []))
        if all(examen.get(campo) for campo in ("id", "examen", "muestra", "tubo"))
    }


def clave_tubo(muestra, tubo):
    return muestra.strip().casefold(), tubo.strip().casefold()


def evaluar_pauta(pauta, examenes, catalogo):
    if not pauta or not set(pauta["examenes"]).issubset(catalogo):
        return {}
    seleccionados = {str(examen["id"]) for examen in examenes}
    esperados = set(pauta["examenes"])
    tubos_elegidos = list(dict.fromkeys(clave_tubo(examen["muestra"], examen["tubo"]) for examen in examenes))
    tubos_esperados = [clave_tubo(tubo["muestra"], tubo["tubo"]) for tubo in pauta["tubos"]]
    return {
        "examenes_correctos": seleccionados == esperados,
        "orden_correcto": tubos_elegidos == tubos_esperados,
        "faltantes": [catalogo[identificador]["examen"] for identificador in pauta["examenes"] if identificador not in seleccionados],
        "adicionales": [examen["examen"] for examen in examenes if str(examen["id"]) not in esperados],
        "orden_esperado": [f'{tubo["tubo"]} · {tubo["muestra"]}' for tubo in pauta["tubos"]],
    }
