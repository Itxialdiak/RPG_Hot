#!/usr/bin/env python3
"""Valida los paquetes de cartas (cartas/*.json) y los inyecta en doble-llave.html.

La plantilla (build/plantilla.html) conserva el hueco `const CARTAS = {/*CARTAS*/};`
para poder reconstruir la app cada vez que se toquen las cartas.
"""
import json, re, shutil, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
APP = RAIZ / "doble-llave.html"
PLANTILLA = RAIZ / "build" / "plantilla.html"
HUECO = "const CARTAS = {/*CARTAS*/};"

ESCENAS = {
    "carnaval/prohibicion": (["salon", "galeria", "biblioteca"], "alcoba"),
    "carnaval/encender": (["musica", "banquete", "banos"], "alcoba"),
    "fantasia/prohibicion": (["corro", "lago", "gruta"], "enramada"),
    "fantasia/encender": (["aire", "agua", "tierra"], "fuego"),
    "cotidiana/prohibicion": (["cocina", "salon", "apagon"], "dormitorio"),
    "cotidiana/encender": (["cocina", "bano", "apagon"], "dormitorio"),
}
# Los modos nuevos se añaden aquí a medida que existen sus cartas.
MODOS_NUEVOS = {
    "carnaval/explicito": (["ridotto", "aretino", "casino"], "alcoba"),
    "carnaval/rol": (["salon", "galeria", "biblioteca"], "alcoba"),
    "fantasia/explicito": (["hogueras", "mayo", "helechos"], "amanecer"),
    "fantasia/rol": (["corro", "lago", "gruta"], "enramada"),
    "cotidiana/explicito": (["entrada", "sofa", "ducha"], "dormitorio"),
    "cotidiana/rol": (["cocina", "salon", "apagon"], "dormitorio"),
    "cita/cita": (["preguntas", "gustos", "camino"], "cama"),
    "carnaval/piel": (["terciopelo", "logia", "aceites"], "alcoba"),
    "fantasia/piel": (["luciernagas", "arroyo", "musgo"], "nido"),
    "cotidiana/piel": (["sofa", "bano", "apagon"], "dormitorio"),
}
ESCENAS.update(MODOS_NUEVOS)
PAQUETES = sorted({am.replace("/", "-") for am in ESCENAS})
TURNOS = ("prohibicion", "explicito", "rol", "cita")   # se juegan por turnos: cartas con nivel (n), sin {R}

# Palabras que delatan masculino genérico o adjetivos que concuerdan con quien juega.
GENERO = re.compile(r"\b(juntos|juntas|abrazados|abrazadas|quietos|quietas?|quieto|desnud[oa]s?|vendad[oa]s?|tumbad[oa]s?|"
                    r"solos|solas|cada uno|cada una|vosotros|vosotras|ninguno|ninguna|el otro|la otra|los dos|las dos|"
                    r"todos|todas|list[oa]s?|atent[oa]s?|pegad[oa]s?|dispuest[oa]s?|cansad[oa]s?|encantad[oa]s?|"
                    r"tranquil[oa]s?|nervios[oa]s?|excitad[oa]s?|él|ella|ellos|ellas|chico|chica|hombre|mujer|"
                    r"novio|novia|marido|esposa|amante)\b", re.I)
# Excepciones revisadas a mano: el adjetivo concuerda con un sustantivo, no con una persona.
GENERO_OK = [
    "manos quietas", "dejar las manos quietas", "La Manos Quietas", "Las Manos Quietas",
    "las dos personas", "a la otra persona", "la otra persona", "boca pegada",
    "las dos manos", "las dos tuyas", "todos los detalles", "todas las luces", "cada uno de sus dedos",
    "cada una de sus líneas", "ninguna luz",
]
# Las ataduras consentidas sí caben (con su propio NO); lo que se vigila es el lenguaje de dominación.
SUMISION = re.compile(r"\b(mand[ao]s?|obedec\w*|orden[ae]s?|sumis\w*|domin(?!go)\w*|esposas|"
                      r"castig\w*|conquist\w*|caza\w*|presa|amo|ama|esclav\w*|rendirse|se rinde)\b", re.I)
EXPLICITO = re.compile(r"\b(pene|vagina|vulva|cl[ií]toris|pez[oó]n\w*|genital\w*|penetr\w*|orgasm\w*|corr[ea]rse|"
                       r"masturb\w*|sexo oral|co[ñn]o|polla|culo|nalgas|teta\w*|pecho desnudo)\b", re.I)
# Sin rodeos nombra las cosas (también sugiere la penetración), pero sin palabras soeces, sin anatomía con género
# y sin instrucciones de dónde ni cómo: eso último no lo detecta una expresión regular y se revisa a mano.
# A flor de piel: todo el cuerpo menos los genitales, sin penetración y sin buscar el orgasmo. Aquí no hay avisos:
# cualquier palabra de esta lista, o una etiqueta que toque los genitales, es un error. «Genitales» solo vale
# para dejarlos fuera («menos los genitales», «lejos de los genitales»…).
SUAVE = re.compile(r"\b(pene|vagina|vulva|cl[ií]toris|testículo\w*|pez[oó]n\w*|teta\w*|culo|nalgas?|pubis|ingles?|entrepierna|"
                   r"genital\w*|penetr\w*|orgasm\w*|corr[ea]rse|masturb\w*|sexo|oral|follar\w*|chupar\w*|mamada\w*|semen|eyacul\w*|"
                   r"excita\w*|erecci\w*|"
                   r"entre las piernas|zonas? íntimas?|interior de los muslos|cara interna del muslo|llegar al final|hasta el final)\b", re.I)
GENITALES_FUERA = re.compile(r"\b(menos|salvo|excepto|lejos de|sin tocar|ni)( en| de)? los genitales\b", re.I)
DUROS = {"intimo", "juguete", "solo", "borde"}


def con_piel(c):
    """La carta tal como sale a flor de piel: con su versión «piel», si la tiene."""
    return dict(c, **c["piel"]) if c.get("piel") else c


def avisos_piel(clave, c):
    """Errores de A flor de piel en una carta o un giro (texto y etiquetas)."""
    out = []
    x = GENITALES_FUERA.sub("", c.get("t", "") + " " + c.get("x", ""))
    for m in SUAVE.finditer(x):
        out.append(f"A FLOR DE PIEL {clave} {c.get('id')}: «{m.group(0)}»")
    for t in set(c.get("tags", [])) & DUROS:
        out.append(f"A FLOR DE PIEL {clave} {c.get('id')}: etiqueta «{t}»")
    if re.search(r"\bapetec", x):
        out.append(f"A FLOR DE PIEL {clave} {c.get('id')}: la regla de la casa evita «¿te apetece?»")
    return out


EXPLICITO_DURO = re.compile(r"\b(pene|vagina|vulva|cl[ií]toris|testículo\w*|genital\w*|corr[ea]rse|"
                            r"co[ñn]o|polla|culo|teta\w*|follar\w*|chupar\w*|mamada\w*|semen|eyacul\w*)\b", re.I)


def avisos_texto(clave, c):
    out = []
    x = c["t"] + " " + c["x"]
    vocab = EXPLICITO_DURO if ("/explicito/" in clave or clave.startswith("cita/")) else (SUAVE if "/piel/" in clave else EXPLICITO)
    for m in GENERO.finditer(x):
        trozo = x[max(0, m.start() - 12): m.end() + 12]
        if not any(ok.lower() in trozo.lower() for ok in GENERO_OK):
            out.append(f"GÉNERO  {clave} {c['id']}: «{m.group(0)}» … {trozo!r}")
    for m in SUMISION.finditer(x):
        out.append(f"SUMISIÓN {clave} {c['id']}: «{m.group(0)}»")
    for m in vocab.finditer(x):
        out.append(f"EXPLÍCITO {clave} {c['id']}: «{m.group(0)}»")
    return out


def main():
    if not PLANTILLA.exists():
        src = APP.read_text(encoding="utf-8")
        if HUECO not in src:
            sys.exit("Ni plantilla ni hueco en la app: no sé dónde inyectar.")
        PLANTILLA.write_text(src, encoding="utf-8")
    plantilla = PLANTILLA.read_text(encoding="utf-8")
    assert plantilla.count(HUECO) == 1, "La plantilla debe tener exactamente un hueco."

    etiquetas = set(re.findall(r'\{id:"([a-z]+)", n:"', plantilla[plantilla.find("const ETIQUETAS"):plantilla.find("const SENALES")]))
    global DESEOS_CITA
    bloque = plantilla[plantilla.find("  deseos: ["):]
    DESEOS_CITA = set(re.findall(r'\{id:"([a-z]+)", x:"', bloque[:bloque.find("  ],")]))
    cartas, errores, avisos, resumen = {}, [], [], []
    for nombre in PAQUETES:
        datos = json.loads((RAIZ / "cartas" / f"{nombre}.json").read_text(encoding="utf-8"))
        for k, v in datos.items():
            if k in cartas:
                errores.append(f"Clave repetida entre paquetes: {k}")
            cartas[k] = v

    for am, (mazos, final) in ESCENAS.items():
        modo = am.split("/")[1]
        ids = {}
        for esc in mazos + [final]:
            k = f"{am}/{esc}"
            lista = cartas.get(k)
            if lista is None:
                errores.append(f"Falta el mazo {k}")
                continue
            esperado = ((6, 12) if am == "cita/cita" else (6, 9)) if esc == final else (8, 10)
            normales = [c for c in lista if not c.get("solopiel")]
            if not esperado[0] <= len(normales) <= esperado[1]:
                errores.append(f"{k}: {len(normales)} cartas (esperaba entre {esperado[0]} y {esperado[1]})")
            if am == "cita/cita":
                # la cita a flor de piel: cada carta con su versión «piel», sin las que tocan los genitales
                blandas = [con_piel(c) for c in lista if not c.get("nopiel")]
                blandas = [c for c in blandas if not set(c["tags"]) & DUROS]
                if not esperado[0] <= len(blandas) <= esperado[1]:
                    errores.append(f"{k}: {len(blandas)} cartas a flor de piel (esperaba entre {esperado[0]} y {esperado[1]})")
                for c in lista:
                    if set(c.get("piel") or {}) - {"x", "t", "tags"}:
                        errores.append(f"{k} {c['id']}: «piel» solo admite x, t y tags")
                    for tg in (c.get("piel") or {}).get("tags", []):
                        if tg not in etiquetas:
                            errores.append(f"{k} {c['id']}: etiqueta desconocida «{tg}» en «piel»")
                    if c.get("piel") or c.get("solopiel"):
                        errores += avisos_piel(k, con_piel(c))
                resumen.append(f"{k:32} a flor de piel: {len(blandas)} cartas, {sum(1 for c in lista if c.get('piel'))} con su versión propia")
            elif any(c.get(x) for c in lista for x in ("piel", "solopiel", "nopiel")):
                errores.append(f"{k}: «piel», «solopiel» y «nopiel» solo existen en la cita (el modo A flor de piel tiene sus propias cartas)")
            for c in lista:
                for campo in ("id", "t", "tags", "x"):
                    if campo not in c:
                        errores.append(f"{k} {c.get('id')}: falta «{campo}»")
                if "d" in c and (am != "cita/cita" or esc != final or c["d"] not in DESEOS_CITA):
                    errores.append(f"{k} {c['id']}: deseo «{c['d']}» fuera del final de la cita o desconocido")
                if c["id"] in ids:
                    errores.append(f"{am}: id repetido {c['id']} ({ids[c['id']]} y {esc})")
                ids[c["id"]] = esc
                for t in c["tags"]:
                    if t not in etiquetas:
                        errores.append(f"{k} {c['id']}: etiqueta desconocida «{t}»")
                if len(set(c["tags"])) != len(c["tags"]):
                    errores.append(f"{k} {c['id']}: etiqueta duplicada")
                if modo in TURNOS:
                    if "{R}" in c["x"]:
                        errores.append(f"{k} {c['id']}: {{R}} en un modo por turnos")
                    if c.get("n") not in (1, 2, 3, 4):
                        errores.append(f"{k} {c['id']}: n inválido")
                    if esc == final and c.get("n") != 4:
                        errores.append(f"{k} {c['id']}: el final debe ser n4")
                else:
                    if c.get("temp") not in ("seda", "brasa"):
                        errores.append(f"{k} {c['id']}: temp inválida")
                if len(c["x"]) > 330:
                    avisos.append(f"LARGA    {k} {c['id']}: {len(c['x'])} caracteres")
                if modo == "piel":
                    errores += avisos_piel(k, c)
                    avisos += [a for a in avisos_texto(k, c) if not a.startswith("EXPLÍCITO")]
                else:
                    avisos += avisos_texto(k, c)
            if modo in ("encender", "piel") and lista:
                seda = sum(c.get("temp") == "seda" for c in lista)
                brasa = len(lista) - seda
                minimo = 3 if esc == final else 4
                if seda < minimo or brasa < minimo or abs(seda - brasa) > 1:
                    errores.append(f"{k}: {seda} Seda / {brasa} Brasa (desequilibrado)")
            sobreviven = [c["id"] for c in lista if not {"desnudez", "intimo"} & set(c["tags"])]
            resumen.append(f"{k:32} {len(lista)} cartas · sin Desnudez ni Zonas íntimas quedan {len(sobreviven)}: {', '.join(sobreviven)}")

    # Giros de la historia (opcionales, en las escenas con mazo de los modos con cartas)
    giros = {}
    for f in sorted((RAIZ / "cartas").glob("*-giros.json")):
        for k, v in json.loads(f.read_text(encoding="utf-8")).items():
            am, esc = k.rsplit("/", 1)
            if am not in ESCENAS or esc not in ESCENAS[am][0]:
                errores.append(f"Giros en una escena sin mazo: {k}")
                continue
            ids = set()
            for g in v:
                for campo in ("id", "t", "tags", "x"):
                    if campo not in g:
                        errores.append(f"giro {k} {g.get('id')}: falta «{campo}»")
                if g["id"] in ids:
                    errores.append(f"giro {k}: id repetido {g['id']}")
                ids.add(g["id"])
                for t in g["tags"]:
                    if t not in etiquetas:
                        errores.append(f"giro {k} {g['id']}: etiqueta desconocida «{t}»")
                if "{R}" in g["x"]:
                    errores.append(f"giro {k} {g['id']}: {{R}} en un giro")
                if len(g["x"]) > 330:
                    avisos.append(f"LARGO    giro {k} {g['id']}: {len(g['x'])} caracteres")
                if "/piel/" in k:
                    errores += avisos_piel(f"giro {k}", g)
                    avisos += [a for a in avisos_texto(k, g) if not a.startswith("EXPLÍCITO")]
                else:
                    avisos += avisos_texto(k, g)
            giros[k] = v
    if giros:
        resumen.append(f"Giros de la historia: {sum(len(v) for v in giros.values())} en {len(giros)} escenas")

    # El trío (La tercera llave): cartas para tres, con a quién va cada una y qué parejas toca
    trio = {}
    ESC_TRIO = {"juguetona": (["cocina", "ducha", "hamaca"], "cama"), "explicita": (["salon", "ducha", "alfombra"], "cama"),
                "piel": (["porche", "patio", "cojines"], "cama")}
    PARES = {"R", "T", "RT", "S1D", "S2D", "S1S2"}
    for ver, (mazos, final) in ESC_TRIO.items():
        datos = json.loads((RAIZ / "cartas" / f"trio-{ver}.json").read_text(encoding="utf-8"))
        ids = set()
        for esc in mazos + [final]:
            k = f"trio/{ver}/{esc}"
            lista = datos.get(k)
            if lista is None:
                errores.append(f"Falta el mazo {k}"); continue
            esperado = (6, 9) if esc == final else (8, 10)
            if not esperado[0] <= len(lista) <= esperado[1]:
                errores.append(f"{k}: {len(lista)} cartas (esperaba entre {esperado[0]} y {esperado[1]})")
            for c in lista:
                for campo in ("id", "t", "n", "tags", "x", "con"):
                    if campo not in c:
                        errores.append(f"{k} {c.get('id')}: falta «{campo}»")
                if c["id"] in ids:
                    errores.append(f"{k}: id repetido {c['id']}")
                ids.add(c["id"])
                if c.get("n") not in (1, 2, 3, 4) or (esc == final and c.get("n") != 4):
                    errores.append(f"{k} {c['id']}: n inválido")
                for t in c["tags"]:
                    if t not in etiquetas:
                        errores.append(f"{k} {c['id']}: etiqueta desconocida «{t}»")
                con = c.get("con", {})
                if set(con) - PARES or any(v not in (1, 2) for v in con.values()):
                    errores.append(f"{k} {c['id']}: «con» inválido {con}")
                texto = c["t"] + " " + c["x"]
                absoluta = any(f"{{{x}}}" in texto for x in ("S1", "S2", "D"))
                relativa = "{R}" in texto or "{T}" in texto
                if absoluta and (relativa or not set(c.get("cfg", [])) <= {"ffm", "mmf"} or not c.get("cfg") or set(con) & {"R", "T", "RT"}):
                    errores.append(f"{k} {c['id']}: {{S1}}/{{S2}}/{{D}} solo en tríos mixtos y sin {{R}}/{{T}}")
                if not absoluta and set(con) & {"S1D", "S2D", "S1S2"}:
                    errores.append(f"{k} {c['id']}: parejas fijas sin {{S1}}/{{S2}}/{{D}} en el texto")
                grupo = set(con) == {"R", "T", "RT"}   # cartas para las tres personas a la vez
                for par, ph in ((("R", "{R}"), ("T", "{T}"), ("RT", "{R}")) if not grupo else ()):
                    if par in con and ph not in texto:
                        errores.append(f"{k} {c['id']}: toca «{par}» pero el texto no nombra {ph}")
                if len(c["x"]) > 330:
                    avisos.append(f"LARGA    {k} {c['id']}: {len(c['x'])} caracteres")
                limpio = dict(c, t=re.sub(r"\{\w+\}", "", c["t"]), x=re.sub(r"\{\w+\}", "", c["x"]))
                if ver == "piel":
                    errores += avisos_piel(k, limpio)
                    if any(v > 1 for v in con.values()):
                        errores.append(f"{k} {c['id']}: a flor de piel ninguna carta pasa de besos y caricias (con = 1)")
                    avisos += [a for a in avisos_texto(k, limpio) if not a.startswith("EXPLÍCITO")]
                else:
                    avisos += avisos_texto(f"trio/{'explicito' if ver == 'explicita' else ver}/{esc}", limpio)
            trio[k] = lista
            sobreviven = sum(1 for c in lista if not {"desnudez", "intimo"} & set(c["tags"]))
            resumen.append(f"{k:32} {len(lista)} cartas · {sum(1 for c in lista if c.get('cfg'))} solo para tríos mixtos · sin Desnudez ni Zonas íntimas quedan {sobreviven}")
        sobran = set(datos) - {f"trio/{ver}/{e}" for e in mazos + [final]}
        for k in sorted(sobran):
            errores.append(f"Mazo del trío sin habitación: {k}")

    sobrantes = set(cartas) - {f"{am}/{e}" for am, (m, f) in ESCENAS.items() for e in m + [f]}
    for k in sorted(sobrantes):
        errores.append(f"Mazo sin escena: {k}")

    print("\n".join(resumen))
    if avisos:
        print("\nAvisos para revisar a mano:")
        print("\n".join(avisos))
    if errores:
        print("\nERRORES:")
        print("\n".join(errores))
        sys.exit(1)

    # La escapada: base + 12 combinaciones, validadas aparte
    import escapada as esc
    datos_esc, err_esc, avisos_esc, resumen_esc = esc.cargar(completo=True)
    if err_esc:
        print("\nERRORES EN LA ESCAPADA:"); print("\n".join(err_esc)); sys.exit(1)
    print("\n" + "\n".join(resumen_esc))

    lineas = ["const CARTAS = {"]
    claves = list(cartas)
    for i, k in enumerate(claves):
        lineas.append(f'  {json.dumps(k, ensure_ascii=False)}: [')
        for j, c in enumerate(cartas[k]):
            fin = "," if j < len(cartas[k]) - 1 else ""
            lineas.append("    " + json.dumps(c, ensure_ascii=False, separators=(",", ":")) + fin)
        lineas.append("  ]" + ("," if i < len(claves) - 1 else ""))
    lineas.append("};")
    salida = plantilla.replace(HUECO, "\n".join(lineas))
    HUECO_T = "const TRIO_CARTAS = {/*TRIO*/};"
    if HUECO_T in salida:
        cuerpo = ",\n".join(f'  {json.dumps(k, ensure_ascii=False)}: [\n' + ",\n".join("    " + json.dumps(c, ensure_ascii=False, separators=(",", ":")) for c in v) + "\n  ]" for k, v in trio.items())
        salida = salida.replace(HUECO_T, "const TRIO_CARTAS = {\n" + cuerpo + "\n};")
    HUECO_G = "const GIROS = {/*GIROS*/};"
    if HUECO_G in salida:
        cuerpo = ",\n".join(f'  {json.dumps(k, ensure_ascii=False)}: [\n' + ",\n".join("    " + json.dumps(g, ensure_ascii=False, separators=(",", ":")) for g in v) + "\n  ]" for k, v in giros.items())
        salida = salida.replace(HUECO_G, "const GIROS = {\n" + cuerpo + "\n};")
    HUECO_ESC = "const ESCAPADA = {/*ESCAPADA*/};"
    if HUECO_ESC in salida:
        def una_por_linea(lista, sangria):
            return "[\n" + ",\n".join(sangria + json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in lista) + "\n" + sangria[:-2] + "]"
        cuerpo = {k: v for k, v in datos_esc.items() if k not in ("propuestas", "combos")}
        partes = [f"  {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}" for k, v in cuerpo.items()]
        partes.append('  "propuestas": ' + una_por_linea(datos_esc["propuestas"], "    "))
        combos = []
        for k, c in datos_esc["combos"].items():
            resto = {kk: vv for kk, vv in c.items() if kk != "propuestas"}
            txt = json.dumps(resto, ensure_ascii=False)[:-1] + ', "propuestas": ' + una_por_linea(c["propuestas"], "      ") + "}"
            combos.append(f"    {json.dumps(k)}: {txt}")
        partes.append('  "combos": {\n' + ",\n".join(combos) + "\n  }")
        salida = salida.replace(HUECO_ESC, "const ESCAPADA = {\n" + ",\n".join(partes) + "\n};")
    # La música: catálogo de musica/catalogo.json (los archivos los trae herramientas/musica.mjs)
    HUECO_MU = "const MUSICA = {/*MUSICA*/};"
    if HUECO_MU in salida:
        cat = json.loads((RAIZ / "musica" / "catalogo.json").read_text(encoding="utf-8"))
        err_mu = []
        for lid, l in cat["listas"].items():
            for pid in l["pistas"]:
                if pid not in cat["pistas"]:
                    err_mu.append(f"Lista {lid}: pista desconocida {pid}")
        bloque = plantilla[plantilla.find("const LISTAS_ESCENA"):plantilla.find("for(const am in LISTAS_ESCENA)")]
        for lid in sorted(set(re.findall(r"'([a-z]+)'", bloque))):
            if lid not in cat["listas"]:
                err_mu.append(f"Escena con una lista que no existe en el catálogo: {lid}")
        if err_mu:
            print("\nERRORES EN LA MÚSICA:"); print("\n".join(err_mu)); sys.exit(1)
        mu = {"licencia": cat["licencia"], "listas": cat["listas"],
              "pistas": {k: {"t": v["t"], "a": v["a"], "dur": v["dur"], "pagina": v["pagina"]} for k, v in cat["pistas"].items()}}
        salida = salida.replace(HUECO_MU, "const MUSICA = " + json.dumps(mu, ensure_ascii=False, separators=(",", ":")) + ";")
        minutos = sum(v["dur"] for v in cat["pistas"].values()) / 60
        print(f"\nMúsica: {len(cat['pistas'])} pistas en {len(cat['listas'])} listas ({minutos:.0f} minutos).")
    # Las librerías del QR (dos móviles): jsQR (Apache-2.0) y qrcode-generator (MIT), en build/vendor
    HUECO_QR = "<script>/*VENDOR_QR*/</script>"
    if HUECO_QR in salida:
        ven = RAIZ / "build" / "vendor"
        js = ("/* jsQR 1.4.0 · Cosmo Wolfe · Apache-2.0 (build/vendor/LICENSE-jsQR.txt) */\n" + (ven / "jsQR.min.js").read_text(encoding="utf-8") +
              "\n/* qrcode-generator 2.0.4 · Kazuhiko Arase · MIT. «QR Code» es marca registrada de DENSO WAVE */\n" + (ven / "qrcode.min.js").read_text(encoding="utf-8"))
        if "</script" in js:
            sys.exit("Una librería del QR contiene «</script»: no se puede incrustar tal cual.")
        salida = salida.replace(HUECO_QR, "<script>" + js + "</script>")
    APP.write_text(salida, encoding="utf-8")
    total = sum(len(v) for v in cartas.values())
    print(f"\nInyectadas {total} cartas en {APP.name}.")


if __name__ == "__main__":
    main()
