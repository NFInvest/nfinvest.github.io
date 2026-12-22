"""Genera datos/hoy.json: el quiz y el contenido del día de NFInvest.
FASE 1: usa datos de EJEMPLO. En la Fase 2 se cambian por fuentes reales."""
import json, random
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Hora de Colombia (UTC-5)
FECHA = datetime.now(timezone(timedelta(hours=-5))).strftime("%Y-%m-%d")

# 1) DATOS DE EJEMPLO (no son cifras reales)
INDICADORES = [
    {"nombre": "Inflación anual de EE. UU.", "actual": 3.0, "anterior": 3.2, "unidad": "%", "paso": 0.2,
     "sube": "Los precios suben más rápido: la Fed podría mantener las tasas altas.",
     "baja": "Los precios suben más lento: la Fed tiene más espacio para bajar tasas."},
    {"nombre": "Desempleo en EE. UU.", "actual": 4.2, "anterior": 4.1, "unidad": "%", "paso": 0.1,
     "sube": "Hay menos empleo: la economía se enfría un poco.",
     "baja": "Hay más empleo: la economía se ve fuerte."},
    {"nombre": "Tasa de la Fed", "actual": 4.50, "anterior": 4.75, "unidad": "%", "paso": 0.25,
     "sube": "Endeudarse sale más caro: se frena el consumo.",
     "baja": "Endeudarse sale más barato: se estimula el consumo."},
]
CALENDARIO = [{"fecha": "Ejemplo", "evento": "Aquí irá la agenda de la semana (Fase 2)."}]
TITULARES = [{"titulo": "Titular de ejemplo", "medio": "Medio de ejemplo", "url": "#", "fecha": FECHA}]

# 2) PLANTILLAS DE PREGUNTAS (edítalas: son solo texto)
def pregunta_comparar(i):
    if i["actual"] > i["anterior"]: ok, exp = 0, i["sube"]
    elif i["actual"] < i["anterior"]: ok, exp = 1, i["baja"]
    else: ok, exp = 2, "Sin cambios: el mercado sigue en modo espera."
    return {"p": f"¿{i['nombre']} subió o bajó frente al dato anterior?",
            "opciones": ["Subió", "Bajó", "Se quedó igual"], "correcta": ok, "explica": exp}

def pregunta_cifra(i, azar):
    fmt = lambda v: f"{v:.2f}".rstrip("0").rstrip(".") + i["unidad"]
    vals = {i["actual"]}
    k = 1
    while len(vals) < 4:
        vals.add(round(i["actual"] + azar.choice([-1, 1]) * i["paso"] * k, 2)); k += 1
    ops = [fmt(v) for v in sorted(vals)]
    azar.shuffle(ops)
    return {"p": f"¿Cuál fue el dato más reciente de «{i['nombre']}»?",
            "opciones": ops, "correcta": ops.index(fmt(i["actual"])),
            "explica": i["sube"] if i["actual"] > i["anterior"] else i["baja"]}

# 3) QUIZ DEL DÍA: igual para todos (se mezcla con la fecha como semilla)
azar = random.Random(FECHA)
quiz = [pregunta_comparar(i) for i in INDICADORES] + [pregunta_cifra(i, azar) for i in INDICADORES[:2]]

salida = {"fecha": FECHA, "ejemplo": True, "indicadores": INDICADORES,
          "calendario": CALENDARIO, "titulares": TITULARES, "quiz": quiz}
Path(__file__).parent.parent.joinpath("datos", "hoy.json").write_text(
    json.dumps(salida, ensure_ascii=False, indent=1), encoding="utf-8")
print("Listo:", FECHA, "-", len(quiz), "preguntas")
