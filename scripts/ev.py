"""Cálculo del EV a 24 meses, señales, lista de vigilancia y cartera. Lo usa scripts/cardmarket.py.

Entradas: datos/cardmarket/seguimiento.json (productos y escenarios) y datos/cartera.json (compras de Ale).
Salidas:  watchlist.md, cartera.md y datos/ev_historico.csv. Los .md se regeneran: no se editan a mano.
"""
import csv, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HIST_EV = os.path.join(ROOT, "datos", "ev_historico.csv")
CAMPOS = ["fecha", "juego", "idProduct", "idioma", "nombre", "tipo", "C", "ev_anual", "ev_prudente", "peor", "senal"]

LISTON = 0.15         # rentabilidad anual neta mínima
CERCA = 0.10          # a partir de aquí, "cerca"
CAIDA_7D = -0.03      # si cae más que esto en 7 días, se espera (principios.md §2)
TRASPASO = 0.05       # prueba de prudencia: 5 puntos de probabilidad del mejor escenario al peor
COSTE_VENTA, COSTE_VENTA_BARATA, UMBRAL_BARATA = 0.08, 0.15, 100
RIESGO_ESTADO = 0.07  # cartas sin gradear
IDIOMAS = ("EN", "ES", "JP", "ZH")  # los únicos que compra Ale

COMPRAR, ESPERAR, CERCA_S, NO, SIN = "🟢 comprar", "🟠 pasa, pero cae: esperar", "🟡 cerca", "🔴 no", "⚪ sin escenarios"


def idioma(p):
    """Idioma al que se refiere el EV. Lleva * si el precio de Cardmarket mezcla (o puede mezclar) idiomas: por
    regla general, solo el sellado de Riftbound tiene un producto por idioma. "mezcla_idiomas" marca las excepciones."""
    if p.get("idioma") not in IDIOMAS:
        raise ValueError(f"{p['nombre']}: falta el idioma o no es uno de {IDIOMAS}")
    mezcla = p.get("mezcla_idiomas", not (p["juego"] == "riftbound" and p["tipo"] == "sellado"))
    return p["idioma"] + ("*" if mezcla and not p.get("precio_manual_eur") else "")


def anual(ev24):
    return max(1 + ev24, 0) ** 0.5 - 1


def salida_neta(esc, tipo, gradeada=False):
    """Valor esperado de venta, ya sin costes ni riesgo de estado. esc = [[prob, precio, motivo], ...]"""
    bruto = sum(e[0] * e[1] for e in esc)
    coste = COSTE_VENTA_BARATA if tipo == "carta" and bruto < UMBRAL_BARATA else COSTE_VENTA
    return bruto * (1 - coste) * (1 - RIESGO_ESTADO if tipo == "carta" and not gradeada else 1)


def prudente(esc):
    esc = [list(e) for e in sorted(esc, key=lambda e: -e[1])]
    mueve = min(TRASPASO, esc[0][0])
    esc[0][0] -= mueve
    esc[-1][0] += mueve
    return esc


def evaluar(p, clases, q, d7):
    """p = producto del seguimiento, q = precios de Cardmarket, d7 = variación a 7 días (o None)."""
    if p.get("precio_manual_eur"):  # precio real de ese idioma: el de Cardmarket no sirve, ni su variación
        q, d7 = {"trend": p["precio_manual_eur"]}, None
    trend, low = q.get("trend"), q.get("low")
    r = {**p, "idioma_txt": idioma(p), "trend": trend, "low": low, "d7": d7, "senal": SIN}
    base = clases.get(p.get("clase"), {})
    esc = p.get("esc") or base.get("esc")
    r["confianza"] = p.get("confianza") or base.get("confianza", "baja")
    if not esc or not trend:
        return r
    if abs(sum(e[0] for e in esc) - 1) > 1e-6:
        raise ValueError(f"{p['nombre']}: las probabilidades no suman 100 %")
    tipo, grad, envio = p["tipo"], p.get("gradeada", False), p.get("envio", base.get("envio", 5))
    # Si el low está por encima del trend, no se puede comprar a trend: la entrada real es el low.
    c = max(trend, low or 0) + envio
    neto, neto_p = salida_neta(esc, tipo, grad), salida_neta(prudente(esc), tipo, grad)
    malo = min(esc, key=lambda e: e[1])
    r.update(esc=esc, C=c, ev24=neto / c - 1, ev=anual(neto / c - 1), ev_p=anual(neto_p / c - 1),
             peor=salida_neta([[1, malo[1]]], tipo, grad) / c - 1,
             maximo=neto_p / (1 + LISTON) ** 2)
    if r["ev_p"] >= LISTON:
        r["senal"] = ESPERAR if d7 is not None and d7 < CAIDA_7D else COMPRAR
    else:
        r["senal"] = CERCA_S if r["ev"] >= CERCA else NO
    return r


def evaluar_todo(seg, datos, hace7):
    out = []
    for p in seg["productos"]:
        q = datos[p["juego"]][0].get(p["idProduct"], {})
        antes = hace7.get((p["juego"], p["idProduct"]))
        d7 = q["trend"] / antes - 1 if q.get("trend") and antes else None
        out.append(evaluar(p, seg["clases"], q, d7))
    return sorted(out, key=lambda r: -r.get("ev", -9))


def guardar_y_comparar(fecha, res):
    """Guarda los EV del día y devuelve los cambios de señal respecto a la guía anterior."""
    filas = []
    if os.path.exists(HIST_EV):
        with open(HIST_EV, encoding="utf-8") as fh:
            filas = [f for f in csv.DictReader(fh) if f["fecha"] != str(fecha)]
    previas = [f["fecha"] for f in filas if f["fecha"] < str(fecha)]
    ant = {(f["juego"], f["idProduct"], f["idioma"]): f for f in filas if previas and f["fecha"] == max(previas)}
    cambios = []
    for r in res:
        if "ev" not in r:
            continue
        a = ant.get((r["juego"], str(r["idProduct"]), r["idioma"]))
        if ant and (a["senal"] != r["senal"] if a else r["senal"] != NO):
            cambios.append(f"{r['nombre']} ({r['tipo']}, {r['idioma_txt']}): {a['senal'] if a else 'nuevo'} → {r['senal']} (EV {_pct(r['ev'], 1)}/año)")
        filas.append({"fecha": str(fecha), "juego": r["juego"], "idProduct": r["idProduct"], "idioma": r["idioma"], "nombre": r["nombre"],
                      "tipo": r["tipo"], "C": round(r["C"], 2), "ev_anual": round(r["ev"], 4),
                      "ev_prudente": round(r["ev_p"], 4), "peor": round(r["peor"], 4), "senal": r["senal"]})
    with open(HIST_EV, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=CAMPOS)
        w.writeheader()
        w.writerows(filas)
    return cambios, bool(ant)


def _pct(x, dec=0):
    return "-" if x is None else f"{x * 100:+.{dec}f} %".replace(".", ",")


def _eur(x):
    return "-" if not x else f"{x:,.2f} €".translate(str.maketrans(",.", ".,"))


def escribir_watchlist(fecha, res, cambios, comparable, ruta):
    L = [f"# Lista de vigilancia ({fecha})", "",
         "_La genera `scripts/cardmarket.py`: no se edita a mano. Los productos, los escenarios y las notas están en "
         "`datos/cardmarket/seguimiento.json`._", "",
         f"- **🟢 comprar**: pasa el +{LISTON * 100:.0f} %/año incluso en la versión prudente (5 puntos de probabilidad del mejor "
         "escenario al peor) y no cae más de un 3 % en 7 días.",
         "- **Entrada**: trend (o low, si está por encima) + envío. **Comprar hasta**: precio máximo con envío que mantiene el 🟢.",
         "- **Idioma**: el EV es para la versión en ese idioma (EN = inglés, ES = español, JP = japonés, ZH = chino). Con **\\***, el "
         "precio de Cardmarket mezcla o puede mezclar idiomas, y el de la versión indicada puede ser otro: comprobar el precio real en ese idioma antes de comprar.", ""]
    L += ["## Cambios de señal", ""]
    L += [f"- {c}" for c in cambios] or ["- Ninguno." if comparable else "- Primer día con este cálculo: no hay con qué comparar."]
    for tipo, titulo in (("carta", "Cartas"), ("sellado", "Sellado")):
        L += ["", f"## {titulo}", "",
              "| Producto | Idioma | Entrada | Δ7d | EV anual | EV prudente | Peor caso | Comprar hasta | Señal | Confianza | Nota |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in res:
            if r["tipo"] == tipo and "ev" in r:
                L.append(f"| {r['nombre']} ({r['juego']}, {r['idProduct']}) | {r['idioma_txt']} | {_eur(r['C'])} | {_pct(r['d7'])} | {_pct(r['ev'], 1)} | "
                         f"{_pct(r['ev_p'], 1)} | {_pct(r['peor'])} | {_eur(r['maximo'])} | {r['senal']} | {r['confianza']} | {r.get('nota', '')} |")
    L += ["", "## Solo seguimiento de precio (sin escenarios)", "", "| Producto | Idioma | Low | Trend | Δ7d | Nota |", "|---|---|---|---|---|---|"]
    L += [f"| {r['nombre']} ({r['juego']}, {r['idProduct']}) | {r['idioma_txt']} | {_eur(r['low'])} | {_eur(r['trend'])} | {_pct(r['d7'])} | {r.get('nota', '')} |"
          for r in res if "ev" not in r]
    with open(ruta, "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")


def escribir_cartera(fecha, compras, datos, ruta):
    L = [f"# Cartera de Ale ({fecha})", "",
         "_La genera `scripts/cardmarket.py` a partir de `datos/cartera.json`. Para añadir una compra o una venta, basta con decírselo a Claude._", ""]
    vivas = [c for c in compras if not c.get("venta_neta_eur")]
    if not compras:
        L.append("Todavía no hay compras registradas.")
    if vivas:
        L += ["| Producto | Uds. | Fecha | Coste total | Valor hoy | Neto si vendes hoy | Resultado |", "|---|---|---|---|---|---|---|"]
        coste_t, neto_t, sin_precio, grupos = 0, 0, 0, {}
        for c in vivas:
            coste = c["coste_total_eur"]
            unit = c.get("valor_manual_eur") or datos[c["juego"]][0].get(c["idProduct"], {}).get("trend")
            fila = f"| {c['nombre']} ({c['juego']}) | {c['unidades']} | {c['fecha']} | {_eur(coste)} | "
            if not unit:
                sin_precio += 1
                L.append(fila + "sin precio | - | - |")
                continue
            valor = unit * c["unidades"]
            neto = valor * (1 - COSTE_VENTA)
            coste_t, neto_t = coste_t + coste, neto_t + neto
            g = f"{c['juego'].capitalize()}, {c['tipo']}"
            grupos[g] = grupos.get(g, 0) + valor
            L.append(fila + f"{_eur(valor)} | {_eur(neto)} | {_pct(neto / coste - 1, 1)} |")
        if coste_t:
            total = sum(grupos.values())
            L += ["", f"**Total**: has pagado {_eur(coste_t)}; vendiendo hoy te quedarían {_eur(neto_t)} ({_pct(neto_t / coste_t - 1, 1)}).", "",
                  "**Reparto**: " + " · ".join(f"{g} {v / total * 100:.0f} %" for g, v in sorted(grupos.items(), key=lambda x: -x[1])) + "."]
        if sin_precio:
            L += ["", f"{sin_precio} compra(s) sin precio en Cardmarket: no cuentan en el total."]
    cerradas = [c for c in compras if c.get("venta_neta_eur")]
    if cerradas:
        L += ["", "## Ventas cerradas", "", "| Producto | Coste total | Venta neta | Resultado |", "|---|---|---|---|"]
        L += [f"| {c['nombre']} | {_eur(c['coste_total_eur'])} | {_eur(c['venta_neta_eur'])} | {_pct(c['venta_neta_eur'] / c['coste_total_eur'] - 1, 1)} |"
              for c in cerradas]
    with open(ruta, "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
