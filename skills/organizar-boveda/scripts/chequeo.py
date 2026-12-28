"""Chequeo de la bóveda. SOLO LEE: no escribe, mueve ni borra nada.

    python chequeo.py                    resumen con los hallazgos
    python chequeo.py --todo             sin recortar las listas
    python chequeo.py --repos            además, el estado de git de cada repo
    python chequeo.py --config ARCHIVO   usa otra configuración

La bóveda y los nombres de carpetas salen de segundo-cerebro.json. Lo que está en null, o todavía no existe, se saltea.
"""
import argparse, collections, json, os, re, subprocess, sys

sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser()
ap.add_argument("--todo", action="store_true")
ap.add_argument("--repos", action="store_true")
ap.add_argument("--config")
A = ap.parse_args()

candidatos = [A.config] if A.config else [".claude/segundo-cerebro.json", os.path.expanduser("~/.claude/segundo-cerebro.json")]
ruta_cfg = next((c for c in candidatos if os.path.isfile(c)), None)
if not ruta_cfg:
    sys.exit("Falta la configuración: " + " o ".join(candidatos))
try:
    C = json.load(open(ruta_cfg, encoding="utf-8-sig"))
except json.JSONDecodeError as e:
    sys.exit(f"{ruta_cfg} no es un JSON válido ({e}). En Windows, escribí las rutas con /, no con \\.")
B = os.path.abspath(os.path.expanduser(C.get("boveda") or ""))
if not C.get("boveda") or not os.path.isdir(B):
    sys.exit(f"La carpeta de la bóveda no existe: {C.get('boveda') or '(vacía)'}. Corregí «boveda» en {ruta_cfg}")

carpetas = C.get("carpetas") or {}
ESTUDIO, PROYECTOS, IDEAS, REGLAS, PAPELERA = (carpetas.get(k) for k in ("estudio", "proyectos", "ideas", "reglas", "papelera"))
s_est, s_proy = C.get("secciones_estudio") or {}, C.get("secciones_proyecto") or {}
NIVEL = 3 if C.get("estudio_por_anio") else 2      # Estudio/Año/Materia o Estudio/Materia
SECCIONES = {v for v in s_est.values() if v}
DE_PROYECTO = [v for v in s_proy.values() if v]
DOC = s_proy.get("documentacion")
OCULTAS_PROY = [s_proy[k] for k in ("repo", "desarrollo") if s_proy.get(k)]
REPOS_EST = s_est.get("repos")
FUERA = {x for x in [PAPELERA, REPOS_EST, *OCULTAS_PROY] if x}      # Obsidian no los ve
INDICES, FRONTMATTER = C.get("indices", True), C.get("frontmatter", True)
NO_TOCAR = [x.strip("/") for x in C.get("no_tocar") or []]
SALTEAR = {"node_modules", "venv", "__pycache__"}
TIPOS = {"apunte", "resumen", "practica", "teoria", "examen", "flashcards", "moc", "repo-doc", "cerebro", "idea", "proyecto", "referencia"}
ESTADOS = {"idea": {"cruda", "madurando", "lista-para-proyecto", "descartada"}, "proyecto": {"activo", "pausado", "cerrado"}}
ESTADOS["cerebro"] = ESTADOS["proyecto"]
COMUN = {"borrador", "revisada", "para-examen"}

archivos, repos = [], []
for d, ds, fs in os.walk(B):
    r = os.path.relpath(d, B).replace("\\", "/")
    if ".git" in ds or ".git" in fs: repos.append(r)
    ds[:] = [x for x in ds if x not in SALTEAR and not x.startswith(".")]
    archivos += [f if r == "." else f"{r}/{f}" for f in fs]


def dirs(p):
    q = f"{B}/{p}"
    return sorted(x for x in os.listdir(q) if os.path.isdir(f"{q}/{x}") and not x.startswith(".")) if p and os.path.isdir(q) else []


def oculto(f): return any(p in FUERA for p in f.split("/")[:-1])
def base(f): return f.rsplit("/", 1)[-1]
def es_moc(f): return base(f).startswith("_MOC")
def carpeta(f): return f.rsplit("/", 1)[0] if "/" in f else ""
def intocable(f): return any(f == n or f.startswith(n + "/") for n in NO_TOCAR)


visibles = [f for f in archivos if not oculto(f)]
raices = {f for f in visibles if "/" not in f and es_moc(f)}      # el índice raíz no sube a ninguno
materias = [f"{ESTUDIO}/{a}/{m}" for a in dirs(ESTUDIO) for m in dirs(f"{ESTUDIO}/{a}")] if NIVEL == 3 else [f"{ESTUDIO}/{m}" for m in dirs(ESTUDIO)]
subproyectos = {f"{PROYECTOS}/{p}/{s}" for p in dirs(PROYECTOS) for s in dirs(f"{PROYECTOS}/{p}") if DOC and DOC in dirs(f"{PROYECTOS}/{p}/{s}")}
# En una carpeta de prácticas con su propio CLAUDE.md, manda ese archivo.
con_reglas = {carpeta(f) for f in visibles if s_est.get("practicas") and f"/{s_est['practicas']}/" in f and base(f) == "CLAUDE.md"}
def exceptuada(f): return base(f) == "CLAUDE.md" or intocable(f) or bool(REGLAS and f.startswith(f"{REGLAS}/Plantillas/"))
md = [f for f in visibles if f.endswith(".md") and not exceptuada(f)]


def rama(f):
    """Lo que se puede enlazar entre sí: la materia, el proyecto o el área."""
    p = f.split("/")[:-1]
    return tuple(p[:{ESTUDIO: NIVEL, PROYECTOS: 2}.get(p[0], 1)]) if p else ()


por_nombre, por_ruta = collections.defaultdict(list), {f.lower(): f for f in visibles}
for f in visibles:
    por_nombre[base(f).lower()].append(f)
    if f.endswith(".md"): por_nombre[base(f)[:-3].lower()].append(f)
ocultos = {base(f).lower() for f in archivos if oculto(f)} | {"claude.md"}


def destino(t, origen):
    t = re.split(r"[|#^]", t)[0].rstrip("\\").strip().replace("\\", "/")
    if not t: return origen
    k = t.lower().lstrip("/")
    for c in (k, k + ".md"):
        if c in por_ruta: return por_ruta[c]
    if "/" in k:
        rel = os.path.normpath(os.path.join(os.path.dirname(origen), t)).replace("\\", "/").lower()
        for c in (k, k + ".md", rel, rel + ".md"):
            m = [v for q, v in por_ruta.items() if q == c or q.endswith("/" + c)]
            if m: return m[0]
    elif k in por_nombre:
        return next((x for x in por_nombre[k] if rama(x) == rama(origen)), por_nombre[k][0])
    b = base(k)
    return "OCULTO" if b in ocultos or b + ".md" in ocultos else None


H = collections.OrderedDict((k, []) for k in ("Estructura", "Enlaces rotos", "Enlaces prohibidos", "Sin frontmatter", "Sin ⬆️ a su índice",
                                              "Fuera de su índice", "Tipo o estado fuera de las reglas", "Mapa y filtros"))
entra = collections.defaultdict(set)
for f in md:
    t = open(f"{B}/{f}", encoding="utf-8", errors="replace").read().lstrip("\ufeff")
    propio = carpeta(f) in con_reglas
    m = re.match(r"---\r?\n(.*?)\r?\n---\s*(\r?\n|$)", t, re.S)
    if not m:
        if FRONTMATTER and not propio: H["Sin frontmatter"].append(f)
    elif FRONTMATTER:
        def v(k):
            x = re.search(rf"^{k}:[ \t]*([^#\r\n]*)", m[1], re.M)
            return x[1].strip().strip("\"'") if x else ""
        tipo, estado = v("tipo"), v("estado")
        if tipo not in TIPOS or estado not in ESTADOS.get(tipo, COMUN):
            H["Tipo o estado fuera de las reglas"].append(f"{f}  (tipo: {tipo or '—'}, estado: {estado or '—'})")
    if INDICES and "⬆" not in t and not propio and f not in raices: H["Sin ⬆️ a su índice"].append(f)
    cuerpo = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", t, flags=re.S))
    for l in re.findall(r"\[\[([^\]\n]+?)\]\]", cuerpo):
        x = destino(l, f)
        if x is None: H["Enlaces rotos"].append(f"{f}  →  {l}"); continue
        if x == "OCULTO": H["Enlaces prohibidos"].append(f"{f}  →  {l}  (carpeta excluida)"); continue
        if x == f: continue
        # También vale un sub-índice: una nota con el tag «indice» o llamada «Repo - …».
        if es_moc(f) or re.search(r"^\s*- indice$", t[:600], re.M) or base(f).startswith("Repo - "): entra[x].add(f)
        # Un índice puede enlazar al de arriba o al de abajo aunque cambie la rama.
        a, b = carpeta(f), carpeta(x)
        vecinos = es_moc(f) and es_moc(x) and (not a or not b or a.startswith(b + "/") or b.startswith(a + "/"))
        if C.get("enlaces_entre_ramas") or rama(f) == rama(x) or vecinos: continue
        H["Enlaces prohibidos"].append(f"{f}  →  {l}")

H["Fuera de su índice"] += [f for f in md if INDICES and f not in raices and not entra[f]]

E = H["Estructura"]
E += [f"suelto en la raíz: {f}" for f in archivos if "/" not in f and f not in raices and f != "CLAUDE.md" and not f.startswith(".")]
unidades = []
for p in dirs(PROYECTOS):
    u = f"{PROYECTOS}/{p}"; subs = [s for s in subproyectos if s.startswith(u + "/")]
    unidades += subs or [u]
    if subs: E += [f"{u}: carpeta de más: {x}" for x in dirs(u) if x != DOC and f"{u}/{x}" not in subs]
unidades = [u for u in unidades if not intocable(u)]
if DE_PROYECTO:
    for u in unidades:
        E += [f"{u}: falta {x}/" for x in DE_PROYECTO if x not in dirs(u)] + [f"{u}: carpeta de más: {x}" for x in dirs(u) if x not in DE_PROYECTO]
if INDICES: E += [f"{u}: falta el índice (_MOC)" for u in unidades + [m for m in materias if not intocable(m)] if not any(es_moc(x) for x in os.listdir(f"{B}/{u}"))]
if SECCIONES:
    E += [f"{u}: carpeta de más: {x}" for u in materias if not intocable(u) for x in dirs(u) if x not in SECCIONES]

M = H["Mapa y filtros"]
ruta_mapa = f"{B}/{REGLAS}/Mapa.md"
if REGLAS and os.path.isfile(ruta_mapa):
    mapa = open(ruta_mapa, encoding="utf-8").read()
    areas = [x for x in [ESTUDIO, PROYECTOS, IDEAS, *(C.get("otras_areas") or [])] if x]
    citadas = {c.rstrip("/") for c in re.findall(r"`((?:" + "|".join(map(re.escape, areas)) + r")(?:/[^`<>*]*)?)`", mapa)} if areas else set()
    M += [f"el mapa cita algo que no existe: {c}" for c in sorted(citadas) if not os.path.exists(f"{B}/{c}")]
    M += [f"no figura en el mapa: {u}" for u in materias + [f"{PROYECTOS}/{p}" for p in dirs(PROYECTOS)] + sorted(subproyectos) if u not in citadas]
else:
    M.append(f"no encuentro el mapa: {REGLAS or '(sin carpeta de reglas)'}/Mapa.md")
app = f"{B}/.obsidian/app.json"
if os.path.isfile(app):
    filtros = json.load(open(app, encoding="utf-8")).get("userIgnoreFilters") or []
    M += [f"filtro de Obsidian sin carpeta: {x}" for x in filtros if not x.startswith("/") and not os.path.exists(f"{B}/{x}")]
    deben = [f"{u}/{x}/" for u in unidades for x in OCULTAS_PROY if x in dirs(u)] + [f"{u}/{REPOS_EST}/" for u in materias if REPOS_EST in dirs(u)]
    if PAPELERA and os.path.isdir(f"{B}/{PAPELERA}"): deben.append(f"{PAPELERA}/")
    M += [f"falta excluir de Obsidian: {x}" for x in deben if x not in filtros]
else:
    M.append("la carpeta todavía no se abrió como bóveda en Obsidian (no hay .obsidian/app.json)")

print(f"Bóveda: {B}\n{len(md)} notas revisadas\n")
for k, v_ in H.items():
    print(f"{'✅' if not v_ else '⚠️ '} {k}: {len(v_)}")
    for x in v_ if A.todo else v_[:12]: print("     ", x)
    if not A.todo and len(v_) > 12: print(f"      … y {len(v_) - 12} más (--todo)")
if A.repos:
    print("\nRepos")
    for r in repos:
        if PAPELERA and r.startswith(PAPELERA): continue
        s = subprocess.run(["git", "--no-optional-locks", "-C", f"{B}/{r}", "status", "-sb"], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout.splitlines()
        print(f"  {r}: {s[0][3:] if s else '?'} · {max(len(s) - 1, 0)} sin commitear")
