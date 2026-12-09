"""
PROSPECTOS — a quién ofrecerle el catálogo, y a quién ya se le escribió.

Una lista de locales, revendedoras y distribuidores (nombre, ciudad, provincia, WhatsApp, Instagram). Cada uno tiene
un botón que abre WhatsApp con el mensaje ya escrito y el link del catálogo: el mensaje SALE DEL TELÉFONO DE ELLA,
de a uno. La app no manda nada por su cuenta (un número que le escribe solo a cientos de desconocidos lo bloquean).

Se guarda en Redis por cuenta. Nada de esto es público.
"""
from __future__ import annotations

import asyncio
import re
import secrets
import time
from typing import Any, Dict, List

import httpx
from fastapi import APIRouter, Body, HTTPException, Request
from fastapi.responses import HTMLResponse

from imagenes_ia import _pfx, kv, session_sub_from_request, set_current_sub

router = APIRouter()
VERSION = "1.1.0"
PREF = "/prospectos"
API = PREF + "/api"
MAX = 3000
ESTADOS = ("nuevo", "escrito", "respondio", "interesado", "cliente", "no")
TIPOS = ("local", "revendedora", "distribuidor", "otro")
_LOCK = asyncio.Lock()
MSG_DEF = ("Hola {nombre}! Te escribo de LUMA Íntima, vendemos lencería por mayor (seamless, morley, "
           "modeladora y conjuntos). Te dejo el catálogo de la temporada por si te interesa sumar la línea: {catalogo}\n"
           "Lista de precios mayorista: {precios}\nCualquier consulta estoy por acá. Gracias!")


def _k() -> str:
    return _pfx() + "prospectos"


def _t(v: Any, tope: int) -> str:
    return re.sub(r"\s+", " ", str(v or "")).strip()[:tope]


def _tel(v: Any) -> str:
    """Un teléfono argentino como lo quiere wa.me: sólo dígitos, con 54 9 adelante y sin el 0 ni el 15."""
    d = re.sub(r"\D", "", str(v or ""))
    if not d:
        return ""
    d = d.lstrip("0")
    if d.startswith("549"):
        return d[:15]
    if d.startswith("54"):
        d = d[2:].lstrip("0")
    # 0351 15 1234567 → 351 1234567: el 15 va después de la característica (2 a 4 dígitos)
    m = re.match(r"^(\d{2,4})15(\d{6,8})$", d)
    if m and len(m.group(1)) + len(m.group(2)) == 10:
        d = m.group(1) + m.group(2)
    if d.startswith("9") and len(d) == 11:
        d = d[1:]
    return ("549" + d)[:15] if 8 <= len(d) <= 11 else ""


def _ig(v: Any) -> str:
    s = _t(v, 80)
    m = re.search(r"instagram\.com/([A-Za-z0-9_.]+)", s)
    return (m.group(1) if m else s.lstrip("@").split("?")[0].strip("/"))[:40] if s else ""


def _limpio(p: Dict[str, Any], viejo: Dict[str, Any] | None = None) -> Dict[str, Any]:
    v = viejo or {}
    g = lambda k, tope: _t(p[k], tope) if k in p else v.get(k, "")
    return {"id": v.get("id") or secrets.token_hex(5), "nombre": g("nombre", 80), "ciudad": g("ciudad", 60), "provincia": g("provincia", 40),
            "tel": _tel(p["tel"]) if "tel" in p else v.get("tel", ""), "ig": _ig(p["ig"]) if "ig" in p else v.get("ig", ""),
            "tipo": p.get("tipo") if p.get("tipo") in TIPOS else v.get("tipo", "local"),
            "estado": p.get("estado") if p.get("estado") in ESTADOS else v.get("estado", "nuevo"),
            "nota": g("nota", 300), "alta": v.get("alta") or time.strftime("%Y-%m-%d"),
            "escrito": (time.strftime("%Y-%m-%d") if p.get("estado") == "escrito" and v.get("estado") != "escrito" else v.get("escrito", ""))}


async def _todo() -> Dict[str, Any]:
    d = await kv.get(_k())
    d = d if isinstance(d, dict) else {}
    d.setdefault("lista", []); d.setdefault("mensaje", MSG_DEF); d.setdefault("catalogo", ""); d.setdefault("precios", "")
    return d


def _de_texto(txt: str) -> List[Dict[str, str]]:
    """Una lista pegada (de una planilla, de Maps, a mano): un contacto por renglón, campos separados por tab, ; o |.
    Orden: nombre, ciudad, provincia, teléfono, instagram. El teléfono y el @ también se reconocen estén donde estén."""
    out = []
    for ln in str(txt or "").splitlines():
        ln = ln.strip()
        if not ln:
            continue
        partes = [x.strip() for x in re.split(r"\t|;|\|", ln)] if re.search(r"\t|;|\|", ln) else [x.strip() for x in ln.split(",")]
        tel = ig = ""
        resto = []
        for x in partes:
            if not tel and len(re.sub(r"\D", "", x)) >= 8 and len(re.sub(r"[\d\s()+.\-]", "", x)) <= 2:
                tel = x
            elif not ig and (x.startswith("@") or "instagram.com/" in x):
                ig = x
            elif x:
                resto.append(x)
        if not resto:
            continue
        out.append({"nombre": resto[0], "ciudad": resto[1] if len(resto) > 1 else "", "provincia": resto[2] if len(resto) > 2 else "",
                    "tel": tel, "ig": ig, "nota": " · ".join(resto[3:])})
    return out


@router.get(API)
async def api_lista(request: Request) -> Dict[str, Any]:
    set_current_sub(session_sub_from_request(request))
    d = await _todo()
    try:      # el catálogo publicado más reciente, para ofrecer su link si todavía no eligió uno
        import catalogo_luma as _c
        idx = await kv.get(_c._k_idx()) or []
        for cid in (idx if isinstance(idx, list) else []):
            c = await kv.get(_c._k(cid if isinstance(cid, str) else (cid or {}).get("id", "")))
            if isinstance(c, dict) and c.get("token"):
                d["sugerido"] = f"/c/{c['token']}"
                break
    except Exception:
        pass
    return d


@router.post(API + "/config")
async def api_config(request: Request, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    set_current_sub(session_sub_from_request(request))
    async with _LOCK:
        d = await _todo()
        if "mensaje" in payload: d["mensaje"] = str(payload["mensaje"] or "")[:1200] or MSG_DEF
        if "catalogo" in payload: d["catalogo"] = _t(payload["catalogo"], 300)
        if "precios" in payload: d["precios"] = _t(payload["precios"], 300)
        await kv.set(_k(), d)
    return {"ok": True}


@router.post(API + "/agregar")
async def api_agregar(request: Request, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    """Suma uno (campos sueltos) o muchos (`texto`: una lista pegada). No repite el mismo teléfono ni el mismo Instagram."""
    set_current_sub(session_sub_from_request(request))
    nuevos = _de_texto(payload["texto"]) if payload.get("texto") else [payload]
    tipo = payload.get("tipo") if payload.get("tipo") in TIPOS else "local"
    async with _LOCK:
        d = await _todo(); L = d["lista"]
        tels, igs = {x["tel"] for x in L if x.get("tel")}, {x["ig"].lower() for x in L if x.get("ig")}
        sumados = repetidos = sin_nombre = 0
        for n in nuevos:
            p = _limpio({**n, "tipo": n.get("tipo") or tipo})
            if not p["nombre"]:
                sin_nombre += 1; continue
            if (p["tel"] and p["tel"] in tels) or (p["ig"] and p["ig"].lower() in igs):
                repetidos += 1; continue
            if len(L) >= MAX:
                raise HTTPException(400, f"La lista llegó al tope de {MAX} contactos.")
            L.append(p); sumados += 1
            if p["tel"]: tels.add(p["tel"])
            if p["ig"]: igs.add(p["ig"].lower())
        await kv.set(_k(), d)
    return {"ok": True, "sumados": sumados, "repetidos": repetidos, "sin_nombre": sin_nombre, "lista": L}


# ───────── Buscar locales en el mapa abierto (OpenStreetMap) ─────────
# Lo hace el SERVIDOR, provincia por provincia, y deja lo encontrado en memoria para que ella lo revise antes de sumarlo.
OSM_URLS = ("https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter")
PROVINCIAS = {"B": "Buenos Aires", "C": "CABA", "K": "Catamarca", "H": "Chaco", "U": "Chubut", "X": "Córdoba", "W": "Corrientes",
              "E": "Entre Ríos", "P": "Formosa", "Y": "Jujuy", "L": "La Pampa", "F": "La Rioja", "M": "Mendoza", "N": "Misiones",
              "Q": "Neuquén", "R": "Río Negro", "A": "Salta", "J": "San Juan", "D": "San Luis", "Z": "Santa Cruz", "S": "Santa Fe",
              "G": "Santiago del Estero", "V": "Tierra del Fuego", "T": "Tucumán"}
_BUSQ: Dict[str, Dict[str, Any]] = {}


def _osm_consulta(cod: str) -> str:
    return (f'[out:json][timeout:60];area["ISO3166-2"="AR-{cod}"]->.a;('
            'nwr["shop"="lingerie"](area.a);'
            'nwr["shop"="clothes"]["clothes"~"underwear|lingerie"](area.a);'
            'nwr["shop"]["name"~"Lencer|Corseter|Lingerie|Ropa Interior",i](area.a);'
            ');out center tags;')


def _osm_a_prospecto(el: Dict[str, Any], prov: str) -> Dict[str, Any] | None:
    t = el.get("tags") or {}
    nombre = _t(t.get("name"), 80)
    if not nombre:
        return None
    wa = t.get("contact:whatsapp") or t.get("whatsapp") or ""
    cel = t.get("contact:mobile") or t.get("mobile") or ""
    fijo = t.get("contact:phone") or t.get("phone") or ""
    crudo = str(wa or cel or fijo).split(";")[0]
    calle = _t(" ".join(x for x in (t.get("addr:street"), t.get("addr:housenumber")) if x), 80)
    ig = t.get("contact:instagram") or t.get("instagram") or ""
    web = _t(t.get("website") or t.get("contact:website"), 80)
    if not ig and "instagram.com/" in web:
        ig, web = web, ""
    nota = " · ".join(x for x in (calle, web, "" if (wa or cel or not fijo) else "el teléfono puede ser fijo") if x)
    return {"nombre": nombre, "ciudad": _t(t.get("addr:city") or t.get("addr:suburb") or t.get("addr:town"), 60), "provincia": prov,
            "tel": _tel(crudo), "ig": _ig(ig), "nota": nota, "tipo": "local"}


async def _osm_buscar(sub: str) -> None:
    b = _BUSQ[sub]
    vistos = set()
    try:
        async with httpx.AsyncClient(timeout=90, headers={"User-Agent": "catalogo-app/1.0"}) as cli:
            for cod, prov in PROVINCIAS.items():
                b["ahora"] = prov
                datos = None
                for intento in range(4):
                    try:
                        r = await cli.post(OSM_URLS[intento % len(OSM_URLS)], data={"data": _osm_consulta(cod)})
                        if r.status_code == 200:
                            datos = r.json(); break
                        b["ultimo_error"] = f"{prov}: el mapa respondió {r.status_code}"
                    except Exception as e:
                        b["ultimo_error"] = f"{prov}: {type(e).__name__}"
                    await asyncio.sleep(4 + 6 * intento)
                if datos is None:
                    b["fallaron"].append(prov)
                else:
                    for el in datos.get("elements") or []:
                        p = _osm_a_prospecto(el, prov)
                        clave = (p or {}).get("tel") or ((p or {}).get("nombre", "").lower(), (p or {}).get("ciudad", "").lower())
                        if p and clave not in vistos:
                            vistos.add(clave); b["hallados"].append(p)
                b["hechas"] += 1
                await asyncio.sleep(1.5)
    except Exception as e:
        b["ultimo_error"] = f"{type(e).__name__}: {e}"[:200]
    b["ahora"] = ""; b["listo"] = True
    print(f"[prospectos] búsqueda en el mapa: {len(b['hallados'])} locales · sin respuesta: {b['fallaron']}", flush=True)


def _busq_resumen(b: Dict[str, Any] | None) -> Dict[str, Any]:
    if not b:
        return {"hay": False}
    H = b["hallados"]
    por: Dict[str, int] = {}
    for x in H:
        por[x["provincia"]] = por.get(x["provincia"], 0) + 1
    return {"hay": True, "listo": b["listo"], "hechas": b["hechas"], "total_prov": len(PROVINCIAS), "ahora": b["ahora"], "fallaron": b["fallaron"],
            "ultimo_error": b.get("ultimo_error", ""), "hallados": len(H), "con_tel": sum(1 for x in H if x["tel"]),
            "con_ig": sum(1 for x in H if x["ig"] and not x["tel"]), "por_provincia": por, "muestra": H[:8]}


@router.post(API + "/buscar")
async def api_buscar(request: Request) -> Dict[str, Any]:
    """Arranca la búsqueda de locales de lencería y corsetería de todo el país en el mapa abierto. No suma nada todavía."""
    sub = session_sub_from_request(request) or ""
    b = _BUSQ.get(sub)
    if not b or b["listo"]:
        _BUSQ[sub] = {"listo": False, "hechas": 0, "ahora": "", "fallaron": [], "hallados": []}
        asyncio.create_task(_osm_buscar(sub))
    return _busq_resumen(_BUSQ[sub])


@router.get(API + "/buscar")
async def api_buscar_estado(request: Request) -> Dict[str, Any]:
    return _busq_resumen(_BUSQ.get(session_sub_from_request(request) or ""))


@router.post(API + "/buscar/sumar")
async def api_buscar_sumar(request: Request, payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
    """Pasa lo encontrado a la lista. Por defecto sólo los que tienen teléfono o Instagram; `todos` suma también el resto."""
    sub = session_sub_from_request(request) or ""
    set_current_sub(sub or None)
    b = _BUSQ.get(sub)
    if not b or not b["hallados"]:
        raise HTTPException(400, "No hay nada encontrado para sumar. Hacé la búsqueda primero.")
    elegidos = [x for x in b["hallados"] if payload.get("todos") or x["tel"] or x["ig"]]
    async with _LOCK:
        d = await _todo(); L = d["lista"]
        tels, igs = {x["tel"] for x in L if x.get("tel")}, {x["ig"].lower() for x in L if x.get("ig")}
        nombres = {(x["nombre"].lower(), x.get("ciudad", "").lower()) for x in L}
        sumados = repetidos = 0
        for n in elegidos:
            p = _limpio(n)
            if (p["tel"] and p["tel"] in tels) or (p["ig"] and p["ig"].lower() in igs) or (p["nombre"].lower(), p["ciudad"].lower()) in nombres:
                repetidos += 1; continue
            if len(L) >= MAX:
                break
            L.append(p); sumados += 1
            if p["tel"]: tels.add(p["tel"])
            if p["ig"]: igs.add(p["ig"].lower())
            nombres.add((p["nombre"].lower(), p["ciudad"].lower()))
        await kv.set(_k(), d)
    return {"ok": True, "sumados": sumados, "repetidos": repetidos, "sin_nombre": 0, "lista": L}


@router.post(API + "/{pid}")
async def api_editar(pid: str, request: Request, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    set_current_sub(session_sub_from_request(request))
    async with _LOCK:
        d = await _todo()
        for i, x in enumerate(d["lista"]):
            if x["id"] == pid:
                d["lista"][i] = _limpio(payload, x); await kv.set(_k(), d)
                return {"ok": True, "prospecto": d["lista"][i]}
    raise HTTPException(404, "No encuentro ese contacto.")


@router.delete(API + "/{pid}")
async def api_borrar(pid: str, request: Request) -> Dict[str, Any]:
    set_current_sub(session_sub_from_request(request))
    async with _LOCK:
        d = await _todo(); antes = len(d["lista"])
        d["lista"] = [x for x in d["lista"] if x["id"] != pid]
        await kv.set(_k(), d)
    return {"ok": True, "borrados": antes - len(d["lista"])}


@router.get(PREF, response_class=HTMLResponse)
async def pagina() -> HTMLResponse:
    return HTMLResponse(PAGINA.replace("%%API%%", API).replace("%%VERSION%%", VERSION))


PAGINA = r"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Prospectos · Studio Luma</title>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600&family=Playfair+Display:wght@500;600&display=swap" rel="stylesheet">
<style>
:root{--bg:#141318;--card:#1c1b22;--card-2:#26242d;--line:#3a3842;--ink:#eee;--ink-soft:#aaa;--oro:#e9c58b;--wa:#25d366}
*{box-sizing:border-box} body{margin:0;background:var(--bg);color:var(--ink);font-family:Jost,system-ui,sans-serif;font-size:14px}
main{max-width:1000px;margin:0 auto;padding:16px} h1{font-family:"Playfair Display",serif;font-size:24px;margin:4px 0} h2{font-size:16px;margin:0 0 8px}
a{color:var(--oro)} .hint{color:var(--ink-soft);font-size:12.5px} .mal{color:#f08080} .bien{color:#9fd49f}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin:12px 0}
button,.btn{background:var(--card-2);color:var(--ink);border:1px solid var(--line);border-radius:9px;padding:7px 12px;font:inherit;cursor:pointer;text-decoration:none;display:inline-block}
button.go{background:var(--oro);color:#1c1b22;border:0;font-weight:600} .wa{background:var(--wa);color:#06250f;border:0;font-weight:600} button.sm,.btn.sm{padding:4px 9px;font-size:12.5px}
input,textarea,select{width:100%;background:#141318;color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:8px;font:inherit}
label{display:block;font-size:12.5px;color:var(--ink-soft);margin:8px 0 3px}
.fila{display:flex;gap:8px;align-items:center;flex-wrap:wrap} .g2{display:grid;grid-template-columns:1fr 1fr;gap:10px} .g5{display:grid;grid-template-columns:2fr 1.3fr 1.2fr 1.3fr 1.2fr;gap:8px}
.p{display:grid;grid-template-columns:1fr auto;gap:8px;padding:10px 0;border-top:1px solid var(--line)} .p b{font-size:15px}
.chip{display:inline-block;border-radius:99px;padding:1px 9px;font-size:11.5px;border:1px solid var(--line);color:var(--ink-soft)}
.e-escrito{border-color:#6aa2e8;color:#9cc3f5}.e-respondio{border-color:#c9a2ee;color:#dcc1f7}.e-interesado{border-color:var(--oro);color:var(--oro)}.e-cliente{border-color:#6fd08a;color:#9fe3b2}.e-no{opacity:.5}
.acc{display:flex;gap:6px;align-items:center;flex-wrap:wrap;justify-content:flex-end} .acc select{width:auto;padding:5px 6px;font-size:12.5px}
@media(max-width:700px){.g2,.g5{grid-template-columns:1fr 1fr}.p{grid-template-columns:1fr}.acc{justify-content:flex-start}}
</style></head><body><main>
<div class="fila"><a href="/">◀ Fotos</a><a href="/catalogo">📖 Catálogo</a><span class="hint">Prospectos v%%VERSION%%</span></div>
<h1>📇 Prospectos</h1>
<p class="hint">A quién ofrecerle el catálogo. Cada contacto tiene un botón verde que abre tu WhatsApp con el mensaje ya escrito: vos sólo tocás enviar. La app no manda nada sola, y conviene ir de a tandas (20 o 30 por día): si le escribís de golpe a cientos de desconocidos con el mismo texto, WhatsApp puede bloquear el número.</p>
<div class="card"><h2>El mensaje</h2>
  <div class="g2"><div><label>Link del catálogo</label><input id="cat" placeholder="https://…/c/…"></div><div><label>Link de la lista de precios (opcional)</label><input id="pre" placeholder="https://…/c/…/precios"></div></div>
  <label>Texto. Se reemplaza solo: <code>{nombre}</code> · <code>{ciudad}</code> · <code>{catalogo}</code> · <code>{precios}</code></label>
  <textarea id="msg" rows="5"></textarea>
  <p class="hint" id="vista" style="white-space:pre-wrap;margin:8px 0 0"></p></div>
<div class="card"><h2>Sumar contactos</h2>
  <div class="g5"><input id="nNom" placeholder="Nombre del local"><input id="nCiu" placeholder="Ciudad"><input id="nPro" placeholder="Provincia"><input id="nTel" placeholder="WhatsApp" inputmode="tel"><input id="nIg" placeholder="@instagram"></div>
  <div class="fila" style="margin-top:8px"><select id="nTipo" style="width:auto"><option value="local">Local de lencería</option><option value="revendedora">Revendedora</option><option value="distribuidor">Distribuidor / mayorista</option><option value="otro">Otro</option></select><button class="go" id="mas">＋ Agregar</button><span class="hint" id="est"></span></div>
  <details style="margin-top:10px"><summary style="cursor:pointer">Pegar una lista entera</summary>
    <p class="hint">Un contacto por renglón: nombre, ciudad, provincia, teléfono, instagram (separados por coma, punto y coma o tab; el orden del teléfono y del @ no importa). Los repetidos no se cargan dos veces.</p>
    <textarea id="lote" rows="6" placeholder="Lencería Ana, Córdoba, Córdoba, 351 555-1234, @lenceria.ana&#10;Íntima Sur; Bariloche; Río Negro; 2944 15 551234"></textarea>
    <p><button id="cargar">Cargar la lista</button></p></details></div>
<div class="card"><h2>🔎 Buscar locales en el mapa</h2>
  <p class="hint">Busca locales de lencería y corsetería de las 24 provincias en el mapa abierto (OpenStreetMap). Tarda un par de minutos. Primero te muestra cuántos encontró; no suma nada hasta que vos lo digas.</p>
  <div class="fila"><button class="go" id="bBuscar">Buscar en toda la Argentina</button><span class="hint" id="bEst"></span></div>
  <div id="bRes" style="margin-top:8px"></div></div>
<div class="card"><div class="fila" style="justify-content:space-between"><h2 id="tit">Contactos</h2>
    <span class="fila"><input id="q" placeholder="Buscar…" style="width:160px"><select id="fE" style="width:auto"><option value="">Todos</option><option value="nuevo">Sin escribir</option><option value="escrito">Ya les escribí</option><option value="respondio">Respondieron</option><option value="interesado">Interesados</option><option value="cliente">Clientes</option><option value="no">No les interesa</option></select><select id="fP" style="width:auto"><option value="">Todas las provincias</option></select></span></div>
  <div id="lista"><p class="hint">Cargando…</p></div></div>
</main><script>
const API = "%%API%%"; const $ = q => document.querySelector(q);
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const EST = {nuevo: "Sin escribir", escrito: "Ya le escribí", respondio: "Respondió", interesado: "Interesado", cliente: "Cliente", no: "No le interesa"};
const TIPO = {local: "Local", revendedora: "Revendedora", distribuidor: "Distribuidor", otro: "Otro"};
let D = {lista: [], mensaje: "", catalogo: "", precios: ""}, tC = null;
async function api(u, op){ const r = await fetch(API + u, op); const j = await r.json().catch(() => ({})); if(!r.ok) throw new Error(j.detail || r.status); return j; }
const post = (u, b) => api(u, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(b || {})});
const abs = u => !u ? "" : /^https?:/.test(u) ? u : location.origin + u;
function texto(p){ return (D.mensaje || "").replace(/\{nombre\}/g, p.nombre || "").replace(/\{ciudad\}/g, p.ciudad || "").replace(/\{catalogo\}/g, abs(D.catalogo)).replace(/\{precios\}/g, abs(D.precios)).replace(/[ \t]+\n/g, "\n").trim(); }
function pintar(){
  const q = $("#q").value.toLowerCase(), fe = $("#fE").value, fp = $("#fP").value;
  const provs = [...new Set(D.lista.map(x => x.provincia).filter(Boolean))].sort();
  $("#fP").innerHTML = '<option value="">Todas las provincias</option>' + provs.map(x => `<option ${x === fp ? "selected" : ""}>${esc(x)}</option>`).join("");
  const L = D.lista.filter(x => (!fe || x.estado === fe) && (!fp || x.provincia === fp) && (!q || (x.nombre + " " + x.ciudad + " " + x.provincia + " " + x.ig + " " + x.nota).toLowerCase().includes(q)));
  const n = e => D.lista.filter(x => x.estado === e).length;
  $("#tit").textContent = `Contactos (${D.lista.length}) · ${n("nuevo")} sin escribir · ${n("escrito")} escritos · ${n("respondio") + n("interesado")} respondieron · ${n("cliente")} clientes`;
  $("#lista").innerHTML = L.length ? L.map(p => `<div class="p" data-id="${p.id}"><div><b>${esc(p.nombre)}</b> <span class="chip">${TIPO[p.tipo] || ""}</span> <span class="chip e-${p.estado}">${EST[p.estado]}${p.escrito && p.estado === "escrito" ? " · " + p.escrito.slice(5).split("-").reverse().join("/") : ""}</span>
      <div class="hint">${esc([p.ciudad, p.provincia].filter(Boolean).join(", "))}${p.tel ? " · +" + esc(p.tel) : ""}${p.ig ? ` · <a href="https://instagram.com/${esc(p.ig)}" target="_blank" rel="noopener">@${esc(p.ig)}</a>` : ""}</div>
      <input data-nota value="${esc(p.nota)}" placeholder="Nota (qué dijo, qué pidió…)" style="margin-top:5px;padding:5px 8px;font-size:12.5px"></div>
    <div class="acc">${p.tel ? `<a class="btn wa sm" data-wa href="https://wa.me/${p.tel}?text=${encodeURIComponent(texto(p))}" target="_blank" rel="noopener">WhatsApp ▸</a>` : `<span class="hint">sin WhatsApp</span>`}
      <button class="sm" data-copiar title="Copiar el mensaje (para pegarlo en Instagram)">⧉</button>
      <select data-estado>${Object.keys(EST).map(e => `<option value="${e}" ${e === p.estado ? "selected" : ""}>${EST[e]}</option>`).join("")}</select><button class="sm" data-borrar title="Borrar">🗑</button></div></div>`).join("")
    : `<p class="hint">${D.lista.length ? "Ninguno con ese filtro." : "Todavía no cargaste contactos. Sumalos arriba, de a uno o pegando una lista."}</p>`;
  const ej = D.lista[0] || {nombre: "Lencería Ana", ciudad: "Córdoba"}; $("#vista").textContent = "Así le llega a " + (ej.nombre || "…") + ":\n" + texto(ej);
}
async function cambiar(id, b){ const r = await post("/" + id, b); const i = D.lista.findIndex(x => x.id === id); if(i >= 0) D.lista[i] = r.prospecto; }
$("#lista").addEventListener("click", async e => { const f = e.target.closest(".p"); if(!f) return; const id = f.dataset.id, p = D.lista.find(x => x.id === id);
  if(e.target.closest("[data-wa]") && p.estado === "nuevo"){ setTimeout(async () => { await cambiar(id, {estado: "escrito"}); pintar(); }, 600); }      // al abrir WhatsApp queda como escrito
  if(e.target.closest("[data-copiar]")){ try{ await navigator.clipboard.writeText(texto(p)); e.target.textContent = "✓"; }catch(_){ prompt("Copiá el mensaje:", texto(p)); } }
  if(e.target.closest("[data-borrar]") && confirm("¿Borrar a " + p.nombre + "?")){ await api("/" + id, {method: "DELETE"}); D.lista = D.lista.filter(x => x.id !== id); pintar(); } });
$("#lista").addEventListener("change", async e => { const f = e.target.closest(".p"); if(!f) return;
  if(e.target.matches("[data-estado]")){ await cambiar(f.dataset.id, {estado: e.target.value}); pintar(); }
  if(e.target.matches("[data-nota]")) await cambiar(f.dataset.id, {nota: e.target.value}); });
["q", "fE", "fP"].forEach(i => $("#" + i).addEventListener("input", pintar));
const guardarCfg = () => { D.mensaje = $("#msg").value; D.catalogo = $("#cat").value.trim(); D.precios = $("#pre").value.trim(); pintar(); clearTimeout(tC); tC = setTimeout(() => post("/config", {mensaje: D.mensaje, catalogo: D.catalogo, precios: D.precios}).catch(() => {}), 700); };
["msg", "cat", "pre"].forEach(i => $("#" + i).addEventListener("input", guardarCfg));
const aviso = r => { $("#est").innerHTML = `<span class="bien">✓ ${r.sumados} agregado${r.sumados === 1 ? "" : "s"}</span>` + (r.repetidos ? ` · ${r.repetidos} ya estaba${r.repetidos === 1 ? "" : "n"}` : "") + (r.sin_nombre ? ` · ${r.sin_nombre} sin nombre` : ""); };
$("#mas").onclick = async () => { if(!$("#nNom").value.trim()) return $("#est").innerHTML = '<span class="mal">Poné al menos el nombre.</span>';
  try{ const r = await post("/agregar", {nombre: $("#nNom").value, ciudad: $("#nCiu").value, provincia: $("#nPro").value, tel: $("#nTel").value, ig: $("#nIg").value, tipo: $("#nTipo").value});
    D.lista = r.lista; aviso(r); ["nNom", "nCiu", "nTel", "nIg"].forEach(i => $("#" + i).value = ""); $("#nNom").focus(); pintar(); }catch(e){ $("#est").innerHTML = `<span class="mal">${esc(e.message)}</span>`; } };
$("#cargar").onclick = async () => { try{ const r = await post("/agregar", {texto: $("#lote").value, tipo: $("#nTipo").value}); D.lista = r.lista; aviso(r); if(r.sumados) $("#lote").value = ""; pintar(); }catch(e){ $("#est").innerHTML = `<span class="mal">${esc(e.message)}</span>`; } };
let tB = null;
function verBusq(b){ if(!b.hay) return;
  $("#bBuscar").disabled = !b.listo;
  $("#bEst").textContent = b.listo ? "" : `Buscando… ${b.hechas} de ${b.total_prov} provincias${b.ahora ? " (" + b.ahora + ")" : ""} · ${b.hallados} encontrados`;
  if(!b.listo){ $("#bRes").innerHTML = ""; return; }
  clearInterval(tB); tB = null;
  const sin = b.hallados - b.con_tel - b.con_ig;
  const provs = Object.entries(b.por_provincia).sort((a, c) => c[1] - a[1]).map(x => esc(x[0]) + " " + x[1]).join(" · ");
  $("#bRes").innerHTML = (b.hallados ? `<p><b>${b.hallados} locales encontrados</b>: ${b.con_tel} con teléfono, ${b.con_ig} sólo con Instagram, ${sin} sin ningún contacto.</p><p class="hint">${provs}</p>
    <div class="fila"><button class="go" id="bSumar">Sumar los ${b.con_tel + b.con_ig} con contacto</button>${sin ? `<button id="bSumarT">Sumar también los ${sin} sin contacto</button>` : ""}</div>`
    : `<p class="mal">No encontró ninguno.${b.ultimo_error ? " " + esc(b.ultimo_error) : ""}</p>`)
    + (b.fallaron.length ? `<p class="hint mal">Sin respuesta del mapa para: ${esc(b.fallaron.join(", "))}. Podés volver a buscar más tarde.</p>` : "");
  const sumar = todos => async () => { try{ const r = await post("/buscar/sumar", {todos}); D.lista = r.lista; pintar(); $("#bRes").insertAdjacentHTML("beforeend", `<p class="bien">✓ ${r.sumados} sumados a la lista${r.repetidos ? " · " + r.repetidos + " ya estaban" : ""}</p>`); }catch(e){ alert(e.message); } };
  if($("#bSumar")) $("#bSumar").onclick = sumar(false); if($("#bSumarT")) $("#bSumarT").onclick = sumar(true); }
const seguirBusq = () => { if(!tB) tB = setInterval(async () => { try{ verBusq(await api("/buscar")); }catch(_){} }, 3000); };
$("#bBuscar").onclick = async () => { try{ verBusq(await post("/buscar")); seguirBusq(); }catch(e){ $("#bEst").innerHTML = `<span class="mal">${esc(e.message)}</span>`; } };
api("/buscar").then(b => { verBusq(b); if(b.hay && !b.listo) seguirBusq(); }).catch(() => {});
(async () => { try{ D = await api(""); if(!D.catalogo && D.sugerido){ D.catalogo = D.sugerido; if(!D.precios) D.precios = D.sugerido + "/precios"; post("/config", {catalogo: D.catalogo, precios: D.precios}).catch(() => {}); }
    $("#msg").value = D.mensaje; $("#cat").value = abs(D.catalogo); $("#pre").value = abs(D.precios); pintar(); }catch(e){ $("#lista").innerHTML = `<p class="mal">${esc(e.message)}</p>`; } })();
</script></body></html>"""
