"""
================================================================================
CATÁLOGO — el catálogo digital para el celular, que se hojea como un libro
================================================================================
Se arma en /catalogo (menú aparte):

- LA PORTADA: una foto elegida por la usuaria, con su título y su leyenda.
- CADA PRODUCTO es una doble página: a la IZQUIERDA tres fotos pegadas como figuritas, con el
  artículo, el nombre y los talles en que viene; a la DERECHA la foto grupal a página entera.
- EL VISOR pasa las hojas como un libro (deslizando, tocando los bordes o con las flechas). En el
  celular parado se ve una página por vez; acostado o en la compu, el libro abierto de a dos.
- COMPARTIR: "Publicar" le da un link (/c/…) que se abre SIN iniciar sesión, para mandarlo a las
  clientas. Sólo entra quien tiene el link; se despublica cuando quiera y el link deja de andar.

Todo se guarda en Redis (el servidor no tiene disco fijo): el catálogo y cada foto, ya achicada.
"""
from __future__ import annotations

import asyncio
import base64
import json
import re
import secrets
import time
from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Body, HTTPException, Request
from fastapi.responses import HTMLResponse, Response

from imagenes_ia import _compress_ref, _pfx, kv, session_sub_from_request, set_current_sub

router = APIRouter()
VERSION = "1.15.0"
FORMATOS = ("4:5", "9:16")       # el de las hojas; 4:5 (como las fotos) es el de siempre
ESTILOS = ("figuritas", "editorial", "trio", "plena")      # cómo se arma la página izquierda de cada producto
PREF = "/catalogo"
API = PREF + "/api"
PUB = "/c"                       # el link público (abierto en main._OPEN_PREFIXES)
MAX_CATALOGOS, MAX_PRODUCTOS = 30, 80
_ID = re.compile(r"[0-9a-f]{6,32}")


def _k(cid: str) -> str:
    return _pfx() + f"catalogo:{cid}"


def _k_idx() -> str:
    return _pfx() + "catalogos"


def _k_img(cid: str, iid: str) -> str:
    return _pfx() + f"catalogo:{cid}:img:{iid}"


def _k_pub(token: str) -> str:
    return f"catalogo_pub:{token}"           # global: lleva a (cuenta, catálogo)


_LOCKS: Dict[str, asyncio.Lock] = {}


async def _cat(cid: str) -> Dict[str, Any]:
    if not _ID.fullmatch(cid or ""):
        raise HTTPException(404, "No encuentro ese catálogo.")
    c = await kv.get(_k(cid))
    if not isinstance(c, dict):
        raise HTTPException(404, "No encuentro ese catálogo.")
    return c


def _t(v: Any, tope: int) -> str:
    return re.sub(r"\s+", " ", str(v or "")).strip()[:tope]


def _iid(v: Any, validas: set) -> str:
    v = str(v or "")
    return v if v in validas else ""


def _lay_limpio(v: Any) -> Optional[Dict[str, Dict[str, float]]]:
    """El acomodo a mano de una página: dónde va, de qué tamaño y con qué giro cada cosa (título, datos y cada foto).
    Todo en fracciones de la página, así vale igual en cualquier pantalla."""
    if not isinstance(v, dict):
        return None
    out: Dict[str, Dict[str, float]] = {}
    topes = {"x": (-0.5, 1.2), "y": (-0.5, 1.2), "w": (0.08, 1.5), "s": (0.4, 3.0), "r": (-180.0, 180.0), "z": (1.0, 99.0)}
    for k in ("cab", "dat", "f0", "f1", "f2"):
        e = v.get(k)
        if not isinstance(e, dict):
            continue
        d = {}
        for campo, (lo, hi) in topes.items():
            try:
                if e.get(campo) is not None:
                    d[campo] = round(max(lo, min(hi, float(e[campo]))), 4)
            except (TypeError, ValueError):
                pass
        if "x" in d and "y" in d and "w" in d:
            out[k] = d
    bg = v.get("bg")
    if out and isinstance(bg, dict):      # el fondo de ESA página: color (vacío = el de las fotos) y cuánto grano
        f: Dict[str, Any] = {}
        c = str(bg.get("c") or "").strip().lower()
        if re.fullmatch(r"#[0-9a-f]{6}", c):
            f["c"] = c
        try:
            if bg.get("g") is not None:
                f["g"] = round(max(0.0, min(1.0, float(bg["g"]))), 3)
        except (TypeError, ValueError):
            pass
        img = str(bg.get("img") or "")
        if re.fullmatch(r"[0-9a-f]{12}", img):      # un fondo propio (una imagen subida al catálogo)
            f["img"] = img
            f["osc"] = bool(bg.get("osc"))           # si es oscura, las letras van en blanco
        if f:
            out["bg"] = f       # type: ignore[assignment]
    if out and v.get("fmt") in FORMATOS:      # en qué formato de hoja se acomodó (el visor lo convierte si cambia)
        out["fmt"] = v["fmt"]                 # type: ignore[assignment]
    return out or None


def _pct(v: Any) -> float:
    """El ajuste de la lista de precios, en % (5 = +5%). Vacío o inválido = 0."""
    try:
        return round(max(-90.0, min(500.0, float(str(v).replace(",", ".").replace("%", "").strip() or 0))), 2)
    except (TypeError, ValueError):
        return 0.0


def _publico(c: Dict[str, Any]) -> Dict[str, Any]:
    """Lo que ve quien abre el catálogo: nada de la cuenta, sólo el contenido."""
    return {"nombre": c.get("nombre", ""), "portada": c.get("portada") or {},
            "productos": [{k: p.get(k) for k in ("articulo", "nombre", "talles", "colores", "precio", "figus", "grupal", "estilo", "lay")}
                          for p in c.get("productos") or []],
            "contacto": c.get("contacto", ""), "fondo": c.get("fondo") or "auto",
            "fondo_img": c.get("fondo_img") or "", "fondo_osc": bool(c.get("fondo_osc")),
            "intercalar": c.get("intercalar", True) is not False,
            "formato": c.get("formato") if c.get("formato") in FORMATOS else "4:5",
            "lista": c.get("lista") if isinstance(c.get("lista"), dict) else {}}


# ─────────────────────────────────────────────────────────────────────────────
# ARMADO (con sesión)
# ─────────────────────────────────────────────────────────────────────────────

@router.get(API + "/lista")
async def api_lista(request: Request) -> Dict[str, Any]:
    set_current_sub(session_sub_from_request(request))
    out = []
    for cid in (await kv.get(_k_idx())) or []:
        c = await kv.get(_k(cid))
        if isinstance(c, dict):
            out.append({"id": cid, "nombre": c.get("nombre"), "productos": len(c.get("productos") or []),
                        "publicado": bool(c.get("token")), "actualizado": c.get("actualizado", "")})
    return {"catalogos": out}


@router.post(API + "/nuevo")
async def api_nuevo(request: Request, payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
    set_current_sub(session_sub_from_request(request))
    idx = (await kv.get(_k_idx())) or []
    if len(idx) >= MAX_CATALOGOS:
        raise HTTPException(400, f"Hasta {MAX_CATALOGOS} catálogos: borrá alguno.")
    cid = secrets.token_hex(5)
    c = {"id": cid, "nombre": _t(payload.get("nombre"), 80) or "Catálogo nuevo",
         "portada": {"img": "", "titulo": "", "leyenda": ""}, "productos": [], "imgs": [], "contacto": "",
         "token": "", "creado": time.strftime("%Y-%m-%d %H:%M"), "actualizado": time.strftime("%Y-%m-%d %H:%M")}
    await kv.set(_k(cid), c)
    await kv.set(_k_idx(), [cid] + idx)
    return {"catalogo": c}


@router.get(API + "/{cid}")
async def api_get(cid: str, request: Request) -> Dict[str, Any]:
    set_current_sub(session_sub_from_request(request))
    return {"catalogo": await _cat(cid)}


@router.post(API + "/{cid}")
async def api_guardar(cid: str, request: Request, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    """Guarda los textos y qué foto va en cada lugar. Las fotos que ya no se usan se borran."""
    set_current_sub(session_sub_from_request(request))
    async with _LOCKS.setdefault(cid, asyncio.Lock()):
        c = await _cat(cid)
        validas = set(c.get("imgs") or [])
        if "nombre" in payload:
            c["nombre"] = _t(payload.get("nombre"), 80) or c["nombre"]
        if "contacto" in payload:
            c["contacto"] = _t(payload.get("contacto"), 120)
        if "fondo" in payload:      # el papel de las páginas: "auto" (el fondo de las fotos de cada producto), "papel" o un color
            f = str(payload.get("fondo") or "").strip().lower()
            c["fondo"] = f if (f in ("auto", "papel") or re.fullmatch(r"#[0-9a-f]{6}", f)) else "auto"
        if "fondo_img" in payload:      # UNA imagen de fondo para todas las páginas de producto
            c["fondo_img"] = _iid(payload.get("fondo_img"), validas)
            c["fondo_osc"] = bool(payload.get("fondo_osc")) if c["fondo_img"] else False
        if isinstance(payload.get("lista"), dict):      # la cabecera y el pie de la lista de precios
            li = payload["lista"]
            tit = li.get("titulos") if isinstance(li.get("titulos"), dict) else {}
            c["lista"] = {"titulo": _t(li.get("titulo"), 60), "vigencia": _t(li.get("vigencia"), 80), "nota": _t(li.get("nota"), 400),
                          "logo": _iid(li.get("logo"), validas), "ajuste": _pct(li.get("ajuste")),
                          "titulos": {str(k)[:8]: _t(v2, 60) for k, v2 in list(tit.items())[:20] if _t(v2, 60)}}
        if payload.get("formato") in FORMATOS:
            c["formato"] = payload["formato"]
        if "intercalar" in payload:     # la grupal una vez a la derecha y otra a la izquierda
            c["intercalar"] = bool(payload.get("intercalar"))
        if isinstance(payload.get("portada"), dict):
            p = payload["portada"]
            c["portada"] = {"img": _iid(p.get("img"), validas), "titulo": _t(p.get("titulo"), 60),
                            "leyenda": _t(p.get("leyenda"), 160),
                            "tono": "oscuro" if p.get("tono") == "oscuro" else "claro"}
        if isinstance(payload.get("productos"), list):
            prods = []
            for p in payload["productos"][:MAX_PRODUCTOS]:
                if not isinstance(p, dict):
                    continue
                figus = [_iid(x, validas) for x in (list(p.get("figus") or []) + ["", "", ""])[:3]]
                prods.append({"id": str(p.get("id")) if _ID.fullmatch(str(p.get("id") or "")) else secrets.token_hex(4),
                              "articulo": _t(p.get("articulo"), 40), "nombre": _t(p.get("nombre"), 80),
                              "talles": _t(p.get("talles"), 120), "colores": _t(p.get("colores"), 120),
                              "precio": _t(p.get("precio"), 40), "figus": figus,
                              "estilo": p.get("estilo") if p.get("estilo") in ESTILOS else "figuritas",
                              "grupal": _iid(p.get("grupal"), validas)})
                _l = _lay_limpio(p.get("lay"))
                if _l and prods[-1]["estilo"] != "plena":
                    if (_l.get("bg") or {}).get("img") not in validas:
                        (_l.get("bg") or {}).pop("img", None)
                    prods[-1]["lay"] = _l
            c["productos"] = prods
        usadas = {c["portada"].get("img")} | {x for p in c["productos"] for x in p["figus"] + [p["grupal"]]}
        usadas |= {((p.get("lay") or {}).get("bg") or {}).get("img") for p in c["productos"]}      # los fondos propios
        usadas.add(c.get("fondo_img"))
        usadas.add((c.get("lista") or {}).get("logo"))
        for iid in validas - usadas:
            await kv.delete(_k_img(cid, iid))
        c["imgs"] = sorted(validas & usadas)
        c["actualizado"] = time.strftime("%Y-%m-%d %H:%M")
        await kv.set(_k(cid), c)
    return {"catalogo": c}


# ─────────────────────────────────────────────────────────────────────────────
# 📦 STOCK: lo que entró (el pedido a fábrica), los pedidos confirmados y lo que va quedando
# Va en una clave aparte del catálogo: guardar el catálogo desde el editor no lo pisa.
# ─────────────────────────────────────────────────────────────────────────────
MAX_PEDIDOS = 2000


def _k_stock(cid: str) -> str:
    return _pfx() + f"catalogo:{cid}:stock"


def _entero(v: Any, tope: int = 10_000_000) -> int:
    try:
        return max(0, min(tope, int(float(str(v).replace(",", ".").strip() or 0))))
    except (TypeError, ValueError):
        return 0


def _numero(v: Any) -> float:
    try:
        return round(max(0.0, min(1e12, float(v))), 2)
    except (TypeError, ValueError):
        return 0.0


async def _stock(cid: str) -> Dict[str, Any]:
    d = await kv.get(_k_stock(cid))
    d = d if isinstance(d, dict) else {}
    d.setdefault("entrada", {}); d.setdefault("pedidos", []); d.setdefault("ultimo_nro", 0); d.setdefault("bulto", {})
    if d.get("bulto_en") not in ("doc", "un"):
        d["bulto_en"] = "doc"
    return d


async def _con_ids(cid: str, c: Dict[str, Any]) -> None:
    """El stock se anota por el id del producto. Un catálogo viejo puede tener productos sin id: se les pone."""
    falta = [p for p in c.get("productos") or [] if not _ID.fullmatch(str(p.get("id") or ""))]
    if falta:
        for p in falta:
            p["id"] = secrets.token_hex(4)
        await kv.set(_k(cid), c)


def _stock_vista(d: Dict[str, Any]) -> Dict[str, Any]:
    vendido: Dict[str, int] = {}
    for pe in d["pedidos"]:
        for it in pe.get("items") or []:
            vendido[it["pid"]] = vendido.get(it["pid"], 0) + int(it.get("cant") or 0)
    return {"entrada": d["entrada"], "vendido": vendido, "pedidos": d["pedidos"], "proximo_nro": int(d.get("ultimo_nro") or 0) + 1,
            "bulto": d.get("bulto") or {}, "bulto_en": d.get("bulto_en") or "doc"}


@router.get(API + "/{cid}/stock")
async def api_stock(cid: str, request: Request) -> Dict[str, Any]:
    set_current_sub(session_sub_from_request(request))
    async with _LOCKS.setdefault(cid, asyncio.Lock()):
        c = await _cat(cid)
        await _con_ids(cid, c)
        return {"catalogo": c, "stock": _stock_vista(await _stock(cid))}


@router.post(API + "/{cid}/stock/entrada")
async def api_stock_entrada(cid: str, request: Request, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    """Anota cuánto ENTRÓ de uno o varios artículos: {"entradas": {id_producto: cantidad}}. `sumar` lo agrega a lo que había."""
    set_current_sub(session_sub_from_request(request))
    async with _LOCKS.setdefault(cid, asyncio.Lock()):
        c = await _cat(cid)
        ids = {str(p.get("id")) for p in c.get("productos") or []}
        d = await _stock(cid)
        ent = payload.get("entradas") if isinstance(payload.get("entradas"), dict) else {}
        for pid, cant in ent.items():
            if pid in ids:
                d["entrada"][pid] = _entero(cant) + (int(d["entrada"].get(pid) or 0) if payload.get("sumar") else 0)
        await kv.set(_k_stock(cid), d)
    return {"ok": True, "stock": _stock_vista(d)}


@router.post(API + "/{cid}/stock/bulto")
async def api_stock_bulto(cid: str, request: Request, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    """Cuánto trae el BULTO de cada artículo ({"bultos": {id_producto: cantidad}}) y en qué se cuenta (`en`: "doc" o "un")."""
    set_current_sub(session_sub_from_request(request))
    async with _LOCKS.setdefault(cid, asyncio.Lock()):
        c = await _cat(cid)
        ids = {str(p.get("id")) for p in c.get("productos") or []}
        d = await _stock(cid)
        for pid, n in (payload.get("bultos") if isinstance(payload.get("bultos"), dict) else {}).items():
            if pid in ids and _entero(n, 100000) > 0:
                d["bulto"][pid] = _entero(n, 100000)
        if payload.get("en") in ("doc", "un"):
            d["bulto_en"] = payload["en"]
        await kv.set(_k_stock(cid), d)
    return {"ok": True, "stock": _stock_vista(d)}


@router.post(API + "/{cid}/stock/pedido")
async def api_stock_pedido(cid: str, request: Request, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    """CONFIRMA un pedido: queda guardado y sus cantidades se descuentan de lo que queda. Con `id` de uno ya
    confirmado lo reemplaza (se corrigió el pedido), sin descontar dos veces."""
    set_current_sub(session_sub_from_request(request))
    async with _LOCKS.setdefault(cid, asyncio.Lock()):
        c = await _cat(cid)
        await _con_ids(cid, c)
        prods = {str(p["id"]): p for p in c.get("productos") or []}
        items = []
        for it in (payload.get("items") if isinstance(payload.get("items"), list) else [])[:MAX_PRODUCTOS]:
            pid, cant = str((it or {}).get("pid") or ""), _entero((it or {}).get("cant"))
            if pid in prods and cant > 0:
                p = prods[pid]
                items.append({"pid": pid, "cant": cant, "pu": _numero(it.get("pu")), "det": _t(it.get("det"), 200),
                              "articulo": p.get("articulo", ""), "nombre": p.get("nombre", "")})
        if not items:
            raise HTTPException(400, "El pedido no tiene ninguna cantidad cargada.")
        d = await _stock(cid)
        viejo = next((x for x in d["pedidos"] if x.get("id") == payload.get("id")), None) if payload.get("id") else None
        if not viejo and len(d["pedidos"]) >= MAX_PEDIDOS:
            raise HTTPException(400, "Hay demasiados pedidos guardados en este catálogo.")
        nro = _t(payload.get("nro"), 20)
        if not nro:
            d["ultimo_nro"] = int(d.get("ultimo_nro") or 0) + 1
            nro = f"{d['ultimo_nro']:04d}"
        elif nro.isdigit():
            d["ultimo_nro"] = max(int(d.get("ultimo_nro") or 0), int(nro))
        pe = {"id": viejo["id"] if viejo else secrets.token_hex(5), "nro": nro, "tipo": _t(payload.get("tipo"), 30) or "Nota de pedido",
              "fecha": _t(payload.get("fecha"), 10) or time.strftime("%Y-%m-%d"), "cliente": _t(payload.get("cliente"), 80),
              "cuit": _t(payload.get("cuit"), 30), "dir": _t(payload.get("dir"), 120), "tel": _t(payload.get("tel"), 40),
              "envio": _t(payload.get("envio"), 80), "pago": _t(payload.get("pago"), 80), "obs": _t(payload.get("obs"), 400),
              "desc": max(0.0, min(100.0, _numero(payload.get("desc")))), "items": items,
              "confirmado": (viejo or {}).get("confirmado") or time.strftime("%Y-%m-%d %H:%M")}
        sub = sum(x["cant"] * x["pu"] for x in items)
        pe["unidades"] = sum(x["cant"] for x in items); pe["total"] = round(sub * (1 - pe["desc"] / 100), 2)
        if viejo:
            d["pedidos"][d["pedidos"].index(viejo)] = pe
        else:
            d["pedidos"].append(pe)
        await kv.set(_k_stock(cid), d)
    return {"ok": True, "pedido": pe, "actualizado": bool(viejo), "stock": _stock_vista(d)}


@router.post(API + "/{cid}/stock/pedido/{peid}/anular")
async def api_stock_anular(cid: str, peid: str, request: Request) -> Dict[str, Any]:
    """Anula un pedido confirmado: se borra y sus cantidades vuelven a estar disponibles."""
    set_current_sub(session_sub_from_request(request))
    async with _LOCKS.setdefault(cid, asyncio.Lock()):
        await _cat(cid)
        d = await _stock(cid)
        antes = len(d["pedidos"])
        d["pedidos"] = [x for x in d["pedidos"] if x.get("id") != peid]
        if len(d["pedidos"]) == antes:
            raise HTTPException(404, "No encuentro ese pedido.")
        await kv.set(_k_stock(cid), d)
    return {"ok": True, "stock": _stock_vista(d)}


@router.post(API + "/{cid}/precio")
async def api_precio(cid: str, request: Request, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    """Cambia el precio de UN producto (desde la lista de precios), sin tocar nada más del catálogo."""
    set_current_sub(session_sub_from_request(request))
    async with _LOCKS.setdefault(cid, asyncio.Lock()):
        c = await _cat(cid)
        try:
            pr = c["productos"][int(payload.get("i"))]
        except (TypeError, ValueError, IndexError):
            raise HTTPException(404, "No encuentro ese producto.")
        pr["precio"] = _t(payload.get("precio"), 40)
        c["actualizado"] = time.strftime("%Y-%m-%d %H:%M")
        await kv.set(_k(cid), c)
    return {"ok": True, "precio": pr["precio"]}


def _precio_por(txt: str, factor: float, redondeo: int = 0) -> str:
    """Un precio escrito ("$26,520.00", "$19.800", "12480") multiplicado por `factor`, devuelto con el MISMO formato.
    `redondeo` (10, 100, 1000) lo lleva al múltiplo más cercano. Lo que no es un número queda igual."""
    m = re.match(r"^(\D*)([\d.,]+)(.*)$", str(txt or "").strip())
    if not m:
        return str(txt or "")
    num = m.group(2); uc, up = num.rfind(","), num.rfind("."); dec = mil = ""
    if uc >= 0 and up >= 0:
        dec = "," if uc > up else "."; mil = "." if dec == "," else ","
    elif uc >= 0 or up >= 0:
        sep = "," if uc >= 0 else "."
        if len(num) - 1 - num.rfind(sep) == 3: mil = sep
        else: dec = sep
    nd = (len(num) - 1 - num.rfind(dec)) if dec else 0
    try:
        val = float((num.replace(mil, "") if mil else num).replace(dec, ".") if dec else (num.replace(mil, "") if mil else num))
    except ValueError:
        return str(txt or "")
    nuevo = val * factor
    if redondeo and redondeo > 0:
        nuevo = round(nuevo / redondeo) * redondeo
    ent, _, fr = f"{nuevo:.{nd}f}".partition(".")
    if mil:
        ent = re.sub(r"\B(?=(\d{3})+(?!\d))", mil, ent)
    return m.group(1) + ent + ((dec or ".") + fr if nd else "") + m.group(3)


@router.post(API + "/{cid}/precios_pct")
async def api_precios_pct(cid: str, request: Request, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    """Aumenta o baja TODOS los precios cargados un porcentaje (5 = +5%, -10 = -10%), o deshace el último cambio.
    Antes de tocar nada guarda cómo estaban, para poder volver."""
    set_current_sub(session_sub_from_request(request))
    async with _LOCKS.setdefault(cid, asyncio.Lock()):
        c = await _cat(cid); prods = c.get("productos") or []
        if payload.get("deshacer"):
            prev = c.get("precios_previos")
            if not isinstance(prev, list) or len(prev) != len(prods):
                raise HTTPException(400, "No hay un cambio de precios para deshacer (o cambió la cantidad de productos).")
            for pr, v in zip(prods, prev): pr["precio"] = str(v)
            c.pop("precios_previos", None); cambiados = len(prods)
        else:
            pct = _pct(payload.get("pct"))
            if not pct:
                raise HTTPException(400, "Escribí el porcentaje (por ejemplo 5).")
            try: red = int(payload.get("redondeo") or 0)
            except (TypeError, ValueError): red = 0
            c["precios_previos"] = [str(pr.get("precio") or "") for pr in prods]; cambiados = 0
            for pr in prods:
                if str(pr.get("precio") or "").strip():
                    nuevo = _t(_precio_por(pr["precio"], 1 + pct / 100, red if red in (10, 100, 1000) else 0), 40)
                    cambiados += nuevo != pr["precio"]; pr["precio"] = nuevo
        c["actualizado"] = time.strftime("%Y-%m-%d %H:%M"); await kv.set(_k(cid), c)
    return {"ok": True, "cambiados": cambiados, "precios": [pr.get("precio", "") for pr in prods], "hay_previos": bool(c.get("precios_previos"))}


@router.post(API + "/{cid}/lay")
async def api_lay(cid: str, request: Request, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    """Guarda (o borra, con lay vacío) el acomodo a mano de la página de UN producto."""
    set_current_sub(session_sub_from_request(request))
    async with _LOCKS.setdefault(cid, asyncio.Lock()):
        c = await _cat(cid)
        try:
            pr = c["productos"][int(payload.get("i"))]
        except (TypeError, ValueError, IndexError):
            raise HTTPException(404, "No encuentro ese producto.")
        lay = _lay_limpio(payload.get("lay"))
        if lay and (lay.get("bg") or {}).get("img") not in (c.get("imgs") or []):
            (lay.get("bg") or {}).pop("img", None)
        if lay:
            pr["lay"] = lay
        else:
            pr.pop("lay", None)
        c["actualizado"] = time.strftime("%Y-%m-%d %H:%M")
        await kv.set(_k(cid), c)
    return {"ok": True, "lay": lay}


# ── 🤖 ACOMODAR TODO CON IA ──
# Plantillas de figuritas probadas a mano (todo en fracciones de la página; una foto de ancho w ocupa w de alto
# porque la hoja y las fotos son 4:5). Ninguna tapa el título ni los talles, y las fotos se pisan lo mínimo.
# "tapa" dice qué parte de cada lugar queda debajo de otra foto: con eso la IA decide qué foto va en cada lugar.
_T = lambda q, t, f: {"id": q, "que": t[0], "f": f, "tapa": t[1]}
PLANTILLAS: Dict[str, Dict[str, Any]] = {
    "4:5": {
        "cab": {"x": .07, "y": .05, "w": .86, "s": 1, "z": 1}, "dat": {"x": .07, "y": .815, "w": .86, "s": 1, "z": 1},
        3: [
            _T("escalera", ("dos arriba y una adelante en el centro, más abajo",
                            ["la esquina de abajo a la derecha", "la esquina de abajo a la izquierda", "nada (va adelante)"]),
               [{"x": .03, "y": .185, "w": .40, "r": -4, "z": 2}, {"x": .57, "y": .20, "w": .40, "r": 3.5, "z": 3}, {"x": .30, "y": .395, "w": .40, "r": -1.5, "z": 4}]),
            _T("protagonista_izq", ("una grande a la izquierda y dos chicas en columna a la derecha",
                                    ["nada (es la protagonista, la más grande)", "una franja fina abajo", "nada"]),
               [{"x": .03, "y": .19, "w": .52, "r": -2.5, "z": 2}, {"x": .64, "y": .19, "w": .33, "r": 3.5, "z": 3}, {"x": .61, "y": .455, "w": .33, "r": -2, "z": 4}]),
            _T("protagonista_der", ("una grande a la derecha y dos chicas en columna a la izquierda",
                                    ["nada (es la protagonista, la más grande)", "una franja fina abajo", "nada"]),
               [{"x": .45, "y": .19, "w": .52, "r": 2.5, "z": 2}, {"x": .03, "y": .19, "w": .33, "r": -3.5, "z": 3}, {"x": .06, "y": .455, "w": .33, "r": 2, "z": 4}]),
            _T("fila", ("las tres en fila, parejas, sin pisarse", ["nada", "nada", "nada"]),
               [{"x": .02, "y": .34, "w": .32, "r": -3, "z": 2}, {"x": .34, "y": .29, "w": .32, "r": 1.5, "z": 3}, {"x": .66, "y": .36, "w": .32, "r": -2, "z": 4}]),
        ],
        2: [
            _T("par", ("dos grandes, una más arriba que la otra, sin pisarse", ["nada", "nada"]),
               [{"x": .035, "y": .195, "w": .46, "r": -3, "z": 2}, {"x": .505, "y": .31, "w": .46, "r": 3, "z": 3}]),
            _T("par_inverso", ("dos grandes, la de la derecha más arriba", ["nada", "nada"]),
               [{"x": .035, "y": .31, "w": .46, "r": 3, "z": 2}, {"x": .505, "y": .195, "w": .46, "r": -3, "z": 3}]),
        ],
        1: [_T("sola", ("una sola, grande y centrada", ["nada"]), [{"x": .215, "y": .19, "w": .57, "r": -2, "z": 2}])],
    },
    # Hoja 9:16 (la del celular): es más alta, así que las fotos van más grandes y bajan en zigzag o en dos pisos.
    # Acá una foto de ancho w ocupa w × 0,703 del alto de la hoja.
    "9:16": {
        "cab": {"x": .07, "y": .035, "w": .86, "s": 1, "z": 1}, "dat": {"x": .07, "y": .875, "w": .86, "s": 1, "z": 1},
        3: [
            _T("zigzag", ("tres grandes bajando en zigzag: izquierda, derecha, izquierda; casi no se pisan", ["nada", "nada", "nada"]),
               [{"x": .04, "y": .135, "w": .47, "r": -3, "z": 2}, {"x": .49, "y": .33, "w": .47, "r": 3, "z": 3}, {"x": .05, "y": .525, "w": .47, "r": -2, "z": 4}]),
            _T("zigzag_inverso", ("tres grandes bajando en zigzag: derecha, izquierda, derecha", ["nada", "nada", "nada"]),
               [{"x": .49, "y": .135, "w": .47, "r": 3, "z": 2}, {"x": .04, "y": .33, "w": .47, "r": -3, "z": 3}, {"x": .48, "y": .525, "w": .47, "r": 2, "z": 4}]),
            _T("protagonista_arriba", ("una muy grande arriba y dos chicas abajo, lado a lado",
                                       ["una franja fina abajo (es la protagonista, la más grande)", "nada", "nada"]),
               [{"x": .13, "y": .13, "w": .74, "r": -1.5, "z": 2}, {"x": .08, "y": .605, "w": .37, "r": -3, "z": 3}, {"x": .55, "y": .62, "w": .37, "r": 3, "z": 4}]),
            _T("protagonista_abajo", ("dos chicas arriba, lado a lado, y una muy grande abajo",
                                      ["nada (es la protagonista, la más grande)", "una franja fina abajo", "una franja fina abajo"]),
               [{"x": .14, "y": .355, "w": .72, "r": 1.5, "z": 4}, {"x": .08, "y": .135, "w": .37, "r": -3, "z": 2}, {"x": .55, "y": .15, "w": .37, "r": 3, "z": 3}]),
        ],
        2: [
            _T("par", ("dos muy grandes en diagonal, la de abajo a la derecha", ["la esquina de abajo a la derecha, apenas", "nada"]),
               [{"x": .05, "y": .14, "w": .58, "r": -3, "z": 2}, {"x": .37, "y": .465, "w": .58, "r": 3, "z": 3}]),
            _T("par_inverso", ("dos muy grandes en diagonal, la de abajo a la izquierda", ["la esquina de abajo a la izquierda, apenas", "nada"]),
               [{"x": .37, "y": .14, "w": .58, "r": 3, "z": 2}, {"x": .05, "y": .465, "w": .58, "r": -3, "z": 3}]),
        ],
        1: [_T("sola", ("una sola, bien grande y centrada", ["nada"]), [{"x": .09, "y": .19, "w": .82, "r": -2, "z": 2}])],
    },
}
_SYS_ACOMODO = (
    "Sos la diseñadora editorial del catálogo de una marca de ropa interior. Para la página de UN producto recibís sus "
    "fotos (rotuladas FOTO 0, FOTO 1, FOTO 2) y una lista de PLANTILLAS de collage de figuritas. Cada plantilla tiene "
    "lugares, y de cada lugar se dice qué parte queda tapada por otra foto. Tu trabajo: elegir la plantilla y qué foto va "
    "en cada lugar para que la página quede linda y vendedora. Reglas: 1) NUNCA una cara ni la prenda del producto quedan "
    "en la parte tapada de su lugar; 2) si hay un lugar protagonista, ahí va la foto que mejor muestra la prenda; "
    "3) no repitas la plantilla de la página anterior si otra queda igual de bien. "
    'Devolvé {"plantilla": "<id>", "orden": [<nº de foto para el lugar 0>, <para el lugar 1>, ...], "porque": "<una frase>"}.')


def _lay_de_plantilla(pl: Dict[str, Any], orden: List[int], bg: Any, fmt: str = "4:5") -> Dict[str, Any]:
    lay: Dict[str, Any] = {"cab": dict(PLANTILLAS[fmt]["cab"]), "dat": dict(PLANTILLAS[fmt]["dat"]), "fmt": fmt}
    for lugar, foto in enumerate(orden):
        lay[f"f{foto}"] = dict(pl["f"][lugar])
    if isinstance(bg, dict) and bg:
        lay["bg"] = bg
    return lay


@router.post(API + "/{cid}/acomodar_ia")
async def api_acomodar_ia(cid: str, request: Request) -> Dict[str, Any]:
    """Pasa TODO el catálogo a figuritas y acomoda cada página: la IA mira las fotos de cada producto y elige la
    plantilla y qué foto va en cada lugar. Si la IA no está o falla en una página, esa página rota de plantilla."""
    set_current_sub(session_sub_from_request(request))
    import claude_director as _claude
    c = await _cat(cid)
    prods = c.get("productos") or []
    fmt = c.get("formato") if c.get("formato") in FORMATOS else "4:5"
    costo, por_ia, anterior = 0.0, 0, ""
    for k, pr in enumerate(prods):          # de a una: cada página sabe cuál fue la plantilla de la anterior
        fotos = [f for f in (pr.get("figus") or []) if f]
        n = len(fotos)
        if not n:
            pr.pop("lay", None); pr["estilo"] = "figuritas"
            continue
        # las fotos van compactadas (sin huecos) para que "f0, f1, f2" coincidan con lo que dibuja el visor
        pr["figus"] = (fotos + ["", "", ""])[:3]
        ops = PLANTILLAS[fmt][n]
        pl, orden = ops[k % len(ops)], list(range(n))
        if n > 1 and _claude.disponible():
            try:
                partes: List[Dict[str, Any]] = []
                for j, iid in enumerate(fotos):
                    b64 = await kv.get(_k_img(cid, iid))
                    if not b64:
                        raise ValueError("falta una foto")
                    partes += [{"type": "text", "text": f"FOTO {j}:"},
                               {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg",
                                                            "data": _compress_ref(base64.b64decode(b64), max_dim=512, q=80)}}]
                partes.append({"type": "text", "text": "PLANTILLAS:\n" + "\n".join(
                    f'- "{o["id"]}": {o["que"]}. ' + " · ".join(f"lugar {q}: queda tapada {t}" for q, t in enumerate(o["tapa"]))
                    for o in ops) + (f'\nLa página anterior usó "{anterior}".' if anterior else "")})
                d, usd = await _claude.pedir_json(_SYS_ACOMODO, partes, max_tokens=1200, esfuerzo="low")
                costo += float(usd or 0)
                elegida = next((o for o in ops if o["id"] == d.get("plantilla")), None)
                ord_ia = [int(x) for x in (d.get("orden") or [])]
                if elegida and sorted(ord_ia) == list(range(n)):
                    pl, orden = elegida, ord_ia
                    por_ia += 1
            except Exception as e:
                print(f"[catalogo] acomodar con IA, producto {k + 1}: {type(e).__name__}: {str(e)[:160]}")
        anterior = pl["id"]
        pr["estilo"] = "figuritas"
        pr["lay"] = _lay_limpio(_lay_de_plantilla(pl, orden, (pr.get("lay") or {}).get("bg"), fmt))
    async with _LOCKS.setdefault(cid, asyncio.Lock()):
        actual = await _cat(cid)
        actual["productos"] = prods
        actual["actualizado"] = time.strftime("%Y-%m-%d %H:%M")
        await kv.set(_k(cid), actual)
    try:
        if costo:
            import imagenes_ia as _IA
            await _IA.budget_record("catalogo_ia", "", costo, 1, note=f"Catálogo: acomodar {len(prods)} páginas con IA")
    except Exception:
        pass
    return {"catalogo": actual, "paginas": len(prods), "con_ia": por_ia, "costo": round(costo, 3)}


@router.post(API + "/{cid}/img")
async def api_subir(cid: str, request: Request, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    """Una foto (data URL). Se achica a 1600 px y se guarda; devuelve su id para ponerla en una página."""
    set_current_sub(session_sub_from_request(request))
    m = re.match(r"data:image/[a-zA-Z+.-]+;base64,(.+)$", str(payload.get("img") or ""), re.S)
    if not m:
        raise HTTPException(400, "Eso no es una imagen.")
    try:
        crudo = base64.b64decode(m.group(1))
        if payload.get("logo"):
            # Un LOGO: se le recorta el margen vacío (suele venir en un lienzo grande) y va sobre blanco, que en la
            # hoja se vuelve transparente. Así entra bien en la cabecera sin que ella tenga que prepararlo.
            import io as _io
            from PIL import Image as _Im, ImageChops as _Ch
            im = _Im.open(_io.BytesIO(crudo)).convert("RGBA")
            bl = _Im.new("RGBA", im.size, (255, 255, 255, 255)); bl.alpha_composite(im); bl = bl.convert("RGB")
            caja = _Ch.difference(bl, _Im.new("RGB", bl.size, (255, 255, 255))).convert("L").point(lambda q: 255 if q > 18 else 0).getbbox()
            if caja:
                m = int(max(bl.size) * .02)
                bl = bl.crop((max(0, caja[0] - m), max(0, caja[1] - m), min(bl.width, caja[2] + m), min(bl.height, caja[3] + m)))
            bl.thumbnail((1000, 1000)); b2 = _io.BytesIO(); bl.save(b2, "JPEG", quality=92)
            chico = base64.b64encode(b2.getvalue()).decode()
        else:
            chico = _compress_ref(crudo, max_dim=1600, q=88)
    except Exception:
        raise HTTPException(400, "No pude leer esa imagen.")
    if len(crudo) > 25_000_000:
        raise HTTPException(413, "La imagen pesa demasiado.")
    async with _LOCKS.setdefault(cid, asyncio.Lock()):
        c = await _cat(cid)
        if len(c.get("imgs") or []) >= MAX_PRODUCTOS * 4 + 4:
            raise HTTPException(400, "Este catálogo ya tiene demasiadas fotos.")
        iid = secrets.token_hex(6)
        await kv.set(_k_img(cid, iid), chico)
        c["imgs"] = list(c.get("imgs") or []) + [iid]
        await kv.set(_k(cid), c)
    return {"iid": iid}


async def _jpg(cid: str, iid: str) -> Response:
    if not _ID.fullmatch(iid or ""):
        raise HTTPException(404, "No está esa foto.")
    b = await kv.get(_k_img(cid, iid))
    if not b:
        raise HTTPException(404, "No está esa foto.")
    return Response(base64.b64decode(b), media_type="image/jpeg", headers={"Cache-Control": "private, max-age=86400"})


@router.get(API + "/{cid}/img/{iid}.jpg")
async def api_img(cid: str, iid: str, request: Request) -> Response:
    set_current_sub(session_sub_from_request(request))
    await _cat(cid)
    return await _jpg(cid, iid)


@router.post(API + "/{cid}/publicar")
async def api_publicar(cid: str, request: Request, payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
    """Prende o apaga el link público. Al apagarlo, el link viejo deja de andar para siempre."""
    sub = session_sub_from_request(request)
    set_current_sub(sub)
    async with _LOCKS.setdefault(cid, asyncio.Lock()):
        c = await _cat(cid)
        if payload.get("on") is False:
            if c.get("token"):
                await kv.delete(_k_pub(c["token"]))
            c["token"] = ""
        elif not c.get("token"):
            c["token"] = secrets.token_urlsafe(12)
            await kv.set(_k_pub(c["token"]), {"sub": sub, "cid": cid})
        await kv.set(_k(cid), c)
    return {"catalogo": c}


@router.delete(API + "/{cid}")
async def api_borrar(cid: str, request: Request) -> Dict[str, Any]:
    set_current_sub(session_sub_from_request(request))
    c = await _cat(cid)
    for iid in c.get("imgs") or []:
        await kv.delete(_k_img(cid, iid))
    if c.get("token"):
        await kv.delete(_k_pub(c["token"]))
    await kv.delete(_k(cid))
    await kv.delete(_k_stock(cid))
    await kv.set(_k_idx(), [x for x in ((await kv.get(_k_idx())) or []) if x != cid])
    return {"ok": True}


# ─────────────────────────────────────────────────────────────────────────────
# EL LINK PÚBLICO (sin sesión): sólo lee, y sólo ese catálogo
# ─────────────────────────────────────────────────────────────────────────────

async def _de_token(token: str) -> Dict[str, Any]:
    if not re.fullmatch(r"[A-Za-z0-9_-]{10,40}", token or ""):
        raise HTTPException(404, "Este catálogo no existe o ya no está publicado.")
    ref = await kv.get(_k_pub(token))
    if not isinstance(ref, dict) or not ref.get("sub") or not ref.get("cid"):
        raise HTTPException(404, "Este catálogo no existe o ya no está publicado.")
    set_current_sub(ref["sub"])
    c = await kv.get(_k(ref["cid"]))
    if not isinstance(c, dict) or c.get("token") != token:
        raise HTTPException(404, "Este catálogo no existe o ya no está publicado.")
    return c


@router.get(PUB + "/{token}", response_class=HTMLResponse)
async def pub_ver(token: str) -> HTMLResponse:
    c = await _de_token(token)
    return HTMLResponse(VISOR.replace("%%DATA%%", f"{PUB}/{token}/data").replace("%%IMG%%", f"{PUB}/{token}/img/")
                        .replace("%%TITULO%%", _html(c.get("nombre") or "Catálogo")).replace("%%VOLVER%%", ""))


@router.get(PUB + "/{token}/precios", response_class=HTMLResponse)
async def pub_precios(token: str) -> HTMLResponse:
    c = await _de_token(token)
    return HTMLResponse(PRECIOS.replace("%%DATA%%", f"{PUB}/{token}/data").replace("%%API%%", "").replace("%%IMG%%", f"{PUB}/{token}/img/").replace("%%CAT%%", f"{PUB}/{token}")
                        .replace("%%TITULO%%", _html("Lista de precios · " + (c.get("nombre") or ""))).replace("%%VOLVER%%", ""))


@router.get(PUB + "/{token}/pedido", response_class=HTMLResponse)
async def pub_pedido(token: str) -> HTMLResponse:
    c = await _de_token(token)
    return HTMLResponse(PEDIDO.replace("%%DATA%%", f"{PUB}/{token}/data").replace("%%IMG%%", f"{PUB}/{token}/img/").replace("%%CAT%%", f"{PUB}/{token}")
                        .replace("%%TITULO%%", _html("Nota de pedido · " + (c.get("nombre") or ""))).replace("%%VOLVER%%", "").replace("%%PROPIA%%", ""))


@router.get(PUB + "/{token}/data")
async def pub_data(token: str) -> Dict[str, Any]:
    return {"catalogo": _publico(await _de_token(token))}


@router.get(PUB + "/{token}/img/{iid}.jpg")
async def pub_img(token: str, iid: str) -> Response:
    c = await _de_token(token)
    if iid not in (c.get("imgs") or []):
        raise HTTPException(404, "No está esa foto.")
    return await _jpg(c["id"], iid)


def _html(t: str) -> str:
    return (t or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


# ─────────────────────────────────────────────────────────────────────────────
# PANTALLAS
# ─────────────────────────────────────────────────────────────────────────────

@router.get(PREF, response_class=HTMLResponse)
async def pagina() -> HTMLResponse:
    return HTMLResponse(EDITOR.replace("%%API%%", API).replace("%%PREF%%", PREF).replace("%%PUB%%", PUB)
                        .replace("%%VERSION%%", VERSION))


@router.get(PREF + "/precios", response_class=HTMLResponse)
async def pagina_precios(id: str = "") -> HTMLResponse:
    if not _ID.fullmatch(id or ""):
        raise HTTPException(404, "No encuentro ese catálogo.")
    return HTMLResponse(PRECIOS.replace("%%DATA%%", f"{API}/{id}").replace("%%API%%", f"{API}/{id}").replace("%%IMG%%", f"{API}/{id}/img/").replace("%%CAT%%", f"{PREF}/ver?id={id}")
                        .replace("%%TITULO%%", "Lista de precios").replace("%%VOLVER%%", f"{PREF}?id={id}"))


@router.get(PREF + "/pedido", response_class=HTMLResponse)
async def pagina_pedido(id: str = "") -> HTMLResponse:
    if not _ID.fullmatch(id or ""):
        raise HTTPException(404, "No encuentro ese catálogo.")
    return HTMLResponse(PEDIDO.replace("%%DATA%%", f"{API}/{id}").replace("%%IMG%%", f"{API}/{id}/img/").replace("%%CAT%%", f"{PREF}/ver?id={id}")
                        .replace("%%TITULO%%", "Nota de pedido").replace("%%VOLVER%%", f"{PREF}?id={id}").replace("%%PROPIA%%", f"{API}/{id}"))


@router.get(PREF + "/stock", response_class=HTMLResponse)
async def pagina_stock(id: str = "") -> HTMLResponse:
    if not _ID.fullmatch(id or ""):
        raise HTTPException(404, "No encuentro ese catálogo.")
    return HTMLResponse(STOCK.replace("%%API%%", f"{API}/{id}").replace("%%IMG%%", f"{API}/{id}/img/").replace("%%PED%%", f"{PREF}/pedido?id={id}")
                        .replace("%%VOLVER%%", f"{PREF}?id={id}"))


@router.get(PREF + "/ver", response_class=HTMLResponse)
async def pagina_ver(id: str = "") -> HTMLResponse:
    if not _ID.fullmatch(id or ""):
        raise HTTPException(404, "No encuentro ese catálogo.")
    return HTMLResponse(VISOR.replace("%%DATA%%", f"{API}/{id}").replace("%%IMG%%", f"{API}/{id}/img/")
                        .replace("%%TITULO%%", "Catálogo").replace("%%VOLVER%%", f"{PREF}?id={id}"))


# 💲 LA LISTA DE PRECIOS: sale sola de los productos del catálogo (artículo, nombre, talles, colores) y lleva un
# precio por artículo. Con sesión, cada precio y la cabecera se editan ahí mismo; con el link público sólo se lee.
PRECIOS = r"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%%TITULO%%</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,500&display=swap" rel="stylesheet">
<style>
:root{--caja:rgba(233,197,139,.24);--papel:#F6F1E9;--tinta:#1c1917;--suave:#8a7f74;--raya:rgba(28,25,23,.16);--serif:"Cormorant Garamond",Georgia,serif;--sans:Montserrat,system-ui,sans-serif}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact} html,body{margin:0;background:#211d1b;color:var(--tinta);font-family:var(--sans);font-size:14px}
#barra{position:sticky;top:0;z-index:5;background:#1c1917;color:#fff;display:flex;gap:8px;align-items:center;justify-content:center;flex-wrap:wrap;padding:9px 10px}
#barra a,#barra button{background:rgba(255,255,255,.13);color:#fff;border:0;border-radius:99px;padding:8px 14px;font:500 13px var(--sans);cursor:pointer;text-decoration:none;white-space:nowrap}
#barra button.ok{background:#e9c58b;color:#1c1917} #est{font-size:12.5px;color:#e8d9d2;min-width:70px}
#hoja{background:var(--papel);max-width:820px;margin:18px auto 40px;padding:56px 54px 44px;box-shadow:0 14px 40px rgba(0,0,0,.4)}
header{text-align:center;margin-bottom:34px}
.marca{font-weight:300;font-size:34px;letter-spacing:.34em;margin-right:-.34em;text-transform:uppercase;line-height:1.15}
.sub{display:flex;align-items:center;justify-content:center;gap:16px;font-size:11.5px;font-weight:500;letter-spacing:.34em;text-transform:uppercase;margin-top:12px}
.sub::before,.sub::after{content:"";width:64px;height:1px;background:currentColor;opacity:.75}
.logo{display:block;margin:0 auto 2px;max-width:210px;max-height:160px;mix-blend-mode:multiply}
tr.lin td{padding:30px 0 7px;border-bottom:0;text-align:left!important}
.lin .lt{font-weight:500;font-size:13px;letter-spacing:.3em;text-transform:uppercase} .lin .lt b{font-weight:600} .lin .ed{text-align:left}
.vig{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--suave);margin-top:12px}
table{width:100%;border-collapse:collapse}
th{font-size:9.5px;font-weight:600;letter-spacing:.24em;text-transform:uppercase;color:var(--suave);text-align:left;padding:0 10px 9px 0;border-bottom:1px solid var(--tinta)}
th:last-child,td:last-child{text-align:right;padding-right:0}
td{padding:11px 10px 11px 0;border-bottom:1px solid var(--raya);vertical-align:baseline}
tr{break-inside:avoid;page-break-inside:avoid}
.art{font-size:11px;font-weight:600;letter-spacing:.16em;white-space:nowrap;padding-right:22px}
th:first-child{padding-right:22px}
.caja{display:inline-block;background:var(--caja);border-radius:6px;padding:1px 8px;min-width:118px;text-align:right}
.lin .lt .caja{display:block;text-align:left;padding:5px 10px;min-width:0}
.nom{font-family:var(--serif);font-weight:500;font-size:20px;line-height:1.1} .det{font-size:10.5px;letter-spacing:.05em;color:var(--suave);margin-top:3px}
.tal{font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;white-space:nowrap} .col{font-size:10.5px;color:var(--suave);margin-top:2px}
.pre{font-family:var(--serif);font-weight:600;font-size:22px;white-space:nowrap}
.pre input{font:inherit;color:inherit;width:118px;text-align:right;background:rgba(233,197,139,.22);border:1px dashed rgba(28,25,23,.35);border-radius:6px;padding:1px 6px}
.ed{font:inherit;color:inherit;letter-spacing:inherit;text-transform:inherit;text-align:center;background:rgba(233,197,139,.22);border:1px dashed rgba(28,25,23,.35);border-radius:6px;padding:2px 8px;width:100%}
footer{margin-top:30px;text-align:center;font-size:10.5px;letter-spacing:.08em;line-height:1.75;color:#4a433d;white-space:pre-line}
footer textarea{white-space:pre-wrap;min-height:74px;resize:vertical;line-height:1.6}
.cont{margin-top:16px;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--tinta)}
#msg{color:#e8d9d2;text-align:center;padding:40px}
@media(max-width:640px){#hoja{margin:0;padding:34px 18px 30px;box-shadow:none}.marca{font-size:25px}.nom{font-size:17px}.pre{font-size:19px}.pre input{width:94px}
  th.c3,td.c3{display:none}.movil{display:block} td{padding:10px 8px 10px 0}}
@media(min-width:641px){.movil{display:none}}
@page{size:A4;margin:0}
@media print{html,body{background:var(--papel)}#barra{display:none!important}#hoja{margin:0;max-width:none;box-shadow:none;padding:15mm 15mm 0}
  /* MARGEN ARRIBA Y ABAJO EN TODAS LAS HOJAS: el encabezado y el pie de la tabla se repiten en cada hoja, y llevan el aire */
  header{margin-bottom:2mm} thead th{padding-top:14mm} tfoot td{height:13mm;padding:0;border:0}
  .ed{background:none;border:0;padding:0} .solo-ed{display:none!important}
  .pre input{display:none!important} .pre .solo-imp{display:inline-block!important} .lin .ed{background:var(--caja);padding:5px 10px}
  .ed:placeholder-shown,.vig:has(.ed:placeholder-shown){display:none!important}      /* lo que quedó sin completar no se imprime (ni su texto de ejemplo) */
  .pre input::placeholder{color:transparent} footer textarea{display:none!important} .solo-imp{display:block!important}}
.bp{font:500 12.5px var(--sans);padding:6px 12px;border-radius:99px;border:1px solid rgba(28,25,23,.4);background:#fff;cursor:pointer} #subir{background:#1c1917;color:#fff} .solo-imp{display:none} .aj{font-family:var(--sans);font-size:11px;font-weight:500;color:#8a5a2b;margin-top:2px}
tr.lin{break-after:avoid;page-break-after:avoid} th{white-space:nowrap}
/* cada LÍNEA entera en la misma hoja: si no entra en lo que queda, pasa completa a la siguiente (salvo que sea más larga que una hoja) */
tbody.grupo{break-inside:avoid;page-break-inside:avoid} tfoot td{border:0;padding:0;height:0}
tr.lin:first-child td{padding-top:30px} tbody.grupo:first-of-type tr.lin td{padding-top:26px}
</style></head><body>
<div id="barra" style="display:none"><a id="volver" style="display:none">◀ Editar</a><a id="alcat">📖 Ver el catálogo</a><a id="alped">🧾 Nota de pedido</a><button id="pdf" class="ok">⬇ PDF</button><button id="link" style="display:none">🔗 Copiar link</button><span id="est"></span></div>
<div id="hoja"><div id="msg">Abriendo la lista…</div></div>
<script>
const IMG = "%%IMG%%", DATA = "%%DATA%%", API = "%%API%%", CAT = "%%CAT%%", VOLVER = "%%VOLVER%%", ED = !!API;
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const $ = q => document.querySelector(q); let C = null, tG = null;
const est = (t, mal) => { $("#est").textContent = t; $("#est").style.color = mal ? "#f08080" : "#b9e0b9"; };
const post = async (u, b) => { const r = await fetch(API + u, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(b)}); const j = await r.json().catch(() => ({})); if(!r.ok) throw new Error(j.detail || "No se pudo guardar."); return j; };
// LAS LÍNEAS: por la centena del artículo (610 → línea 600) y, aparte, todo lo que se llame "Conjunto…".
// Los títulos de fábrica son los de la marca; cualquiera se cambia escribiendo encima (queda guardado).
const LINEAS = {"6": "Línea 600 · Seamless", "7": "Línea 700 · Morley", "8": "Línea 800 · Modeladora", "9": "Línea 900 · Segunda piel", "conj": "Conjuntos", "otros": "Otros artículos"};
const lineaDe = p => { if(/\bconjuntos?\b/i.test(p.nombre || "")) return "conj"; const m = /\d+/.exec(p.articulo || ""), n = m ? +m[0] : 0; return n >= 100 ? String(Math.floor(n / 100)) : "otros"; };
// EL AJUSTE DE LA LISTA (+5%, por ejemplo): los precios cargados no se tocan; la lista muestra cada uno con el
// ajuste aplicado, escrito igual que el original ($26,520.00 → $27,846.00 · $19.800 → $20.790).
function ajustar(txt, pct){
  const m = /^(\D*)([\d.,]+)(.*)$/.exec(String(txt || "").trim()); if(!m || !pct) return txt;
  const num = m[2], uc = num.lastIndexOf(","), up = num.lastIndexOf("."); let dec = "", mil = "";
  if(uc >= 0 && up >= 0){ dec = uc > up ? "," : "."; mil = dec === "," ? "." : ","; }
  else { const sep = uc >= 0 ? "," : up >= 0 ? "." : "", cola = sep ? num.length - 1 - num.lastIndexOf(sep) : 0;
    if(sep && (cola !== 3 || num.split(sep).length > 2 && false)) dec = sep; else mil = sep; if(sep && cola === 3) { mil = sep; dec = ""; } }
  const nd = dec ? num.length - 1 - num.lastIndexOf(dec) : 0;
  const val = parseFloat(num.split(mil || "\u0000").join("").replace(dec || "\u0000", ".")); if(!isFinite(val)) return txt;
  const nuevo = val * (1 + pct / 100), fijo = nuevo.toFixed(nd), [ent, fr] = fijo.split(".");
  const conMil = mil ? ent.replace(/\B(?=(\d{3})+(?!\d))/g, mil) : ent;
  return m[1] + conMil + (nd ? (dec || ".") + fr : "") + m[3];
}
const tituloDe = k => ((C.lista || {}).titulos || {})[k] || LINEAS[k] || `Línea ${k}00`;
const ordenDe = k => k === "conj" ? 1e6 : k === "otros" ? 1e7 : +k;
function pintar(){
  const L = C.lista || {}, marca = L.titulo || C.portada.titulo || C.nombre || "", ps = C.productos.map((p, i) => ({p, i})).filter(x => ED || x.p.precio || x.p.nombre || x.p.articulo);
  const grupos = {}; ps.forEach(x => (grupos[lineaDe(x.p)] = grupos[lineaDe(x.p)] || []).push(x));
  const claves = Object.keys(grupos).sort((a, b) => ordenDe(a) - ordenDe(b)), conTitulos = !(claves.length === 1 && claves[0] === "otros");
  const cabeza = k => `<tr class="lin"><td colspan="4"><div class="lt">${ED ? `<input class="ed" data-t="${k}" value="${esc(tituloDe(k))}" aria-label="Título de la línea">` : `<span class="caja">${esc(tituloDe(k))}</span>`}</div></td></tr>`;
  const aj = +(L.ajuste || 0);
  const fila = ({p, i}) => { const nom = String(p.nombre || "").trim(), ic = nom.indexOf(","), tit = ic > 3 ? nom.slice(0, ic).trim() : nom, det = ic > 3 ? nom.slice(ic + 1).trim() : "";
    const tal = String(p.talles || "").split(/[,·\/|;]+|\s{2,}/).map(x => x.trim()).filter(Boolean).join(" · ");
    return `<tr><td class="art">${esc(p.articulo || "")}</td><td><div class="nom">${esc(tit)}</div>${det ? `<div class="det">${esc(det.charAt(0).toUpperCase() + det.slice(1))}</div>` : ""}
        <div class="movil"><div class="tal" style="margin-top:4px;white-space:normal">${esc(tal)}</div>${p.colores ? `<div class="col">${esc(p.colores)}</div>` : ""}</div></td>
      <td class="c3"><div class="tal">${esc(tal)}</div>${p.colores ? `<div class="col">${esc(p.colores)}</div>` : ""}</td>
      <td class="pre">${ED ? `<input data-i="${i}" value="${esc(p.precio || "")}" placeholder="$" inputmode="decimal" aria-label="Precio de ${esc(tit)}"><div class="solo-ed aj" data-aj="${i}">${aj && p.precio ? "→ " + esc(ajustar(p.precio, aj)) : ""}</div><span class="solo-imp caja" data-ajp="${i}">${esc(p.precio ? ajustar(p.precio, aj) : "—")}</span>` : `<span class="caja">${esc(p.precio ? ajustar(p.precio, aj) : "—")}</span>`}</td></tr>`; };
  $("#hoja").innerHTML = `<header>${L.logo ? `<img class="logo" src="${IMG}${L.logo}.jpg" alt="${esc(marca)}">` : ""}
      ${ED ? `<div class="solo-ed" style="margin:6px 0 12px"><button id="logoB" style="font:500 12px var(--sans);padding:6px 12px;border-radius:99px;border:1px dashed rgba(28,25,23,.45);background:rgba(233,197,139,.22);cursor:pointer">🖼 ${L.logo ? "Cambiar el logo" : "Subir el logo"}</button>${L.logo ? ` <button id="logoX" style="font:500 12px var(--sans);padding:6px 12px;border-radius:99px;border:1px dashed rgba(28,25,23,.45);background:none;cursor:pointer">Quitar</button>` : ""}<input type="file" id="logoF" accept="image/*" style="display:none"></div>` : ""}
      ${L.logo && !ED ? "" : `<div class="marca" ${L.logo ? 'style="display:none"' : ""}>${ED ? `<input class="ed" data-l="titulo" value="${esc(L.titulo || "")}" placeholder="${esc(marca || "Nombre de la marca")}">` : esc(marca)}</div>`}
      <div class="sub"><span>Lista de precios</span></div>
      ${ED ? `<div class="vig"><input class="ed" data-l="vigencia" value="${esc(L.vigencia || "")}" placeholder="+ tocá acá para escribir la vigencia (opcional)"></div>
        <div class="solo-ed" style="margin-top:14px;font-size:13px;display:flex;gap:8px;align-items:center;justify-content:center;flex-wrap:wrap">
          <b>Cambiar todos los precios:</b> <input id="pct" type="number" min="0" step="0.5" placeholder="5" style="width:70px;text-align:center;font:inherit;background:rgba(233,197,139,.22);border:1px dashed rgba(28,25,23,.35);border-radius:6px;padding:4px"> %
          <select id="red" style="font:inherit;padding:4px;border-radius:6px;border:1px solid rgba(28,25,23,.3);background:#fff"><option value="0">sin redondear</option><option value="10">redondear a $10</option><option value="100">redondear a $100</option><option value="1000">redondear a $1.000</option></select>
          <button class="bp" id="subir">⬆ Aumentar</button><button class="bp" id="bajar">⬇ Bajar</button><button class="bp" id="deshacer" style="display:none">↩ Deshacer el último cambio</button></div>
        ${aj ? `<div class="solo-ed" style="margin-top:8px;font-size:12px;color:#8a5a2b">Esta lista tiene además un ajuste de ${aj}% que sólo se ve (flecha). <button class="bp" id="quitaAj">Quitarlo</button></div>` : ""}` : (L.vigencia ? `<div class="vig">${esc(L.vigencia)}</div>` : "")}</header>
    ${ps.length ? `<table><thead><tr><th>Art.</th><th>Producto</th><th class="c3">Talles · colores</th><th>Precio</th></tr></thead><tfoot><tr><td colspan="4"></td></tr></tfoot>${claves.map(k => `<tbody class="grupo">${(conTitulos ? cabeza(k) : "") + grupos[k].map(fila).join("")}</tbody>`).join("")}</table>` : `<p style="text-align:center;color:var(--suave)">Todavía no hay productos en este catálogo.</p>`}
    <footer>${ED ? `<textarea class="ed" data-l="nota" placeholder="+ tocá acá para escribir las condiciones (opcional)">${esc(L.nota || "")}</textarea><div class="solo-imp" id="notaImp">${esc(L.nota || "")}</div>` : esc(L.nota || "")}
      ${C.contacto ? `<div class="cont">${esc(C.contacto)}</div>` : ""}</footer>
    ${ED ? `<p class="solo-ed" style="text-align:center;font-size:12px;color:var(--suave);margin:18px 0 0">Los cuadros dorados se editan acá mismo y se guardan solos. Los productos, talles y colores salen del catálogo.</p>` : ""}`;
  if(!ED) return;
  document.querySelectorAll(".pre input").forEach(x => { x.oninput = () => { const i = +x.dataset.i; C.productos[i].precio = x.value; est("…"); clearTimeout(x._t);
    x._t = setTimeout(async () => { try{ await post("/precio", {i, precio: x.value}); est("✓ guardado"); }catch(e){ est(e.message, true); } }, 600); };
    x.onkeydown = e => { if(e.key === "Enter"){ const t = [...document.querySelectorAll(".pre input")], n = t[t.indexOf(x) + 1]; if(n){ n.focus(); n.select(); } } }; });
  const guardarLista = () => { est("…"); clearTimeout(tG); tG = setTimeout(async () => { try{ await post("", {lista: C.lista}); est("✓ guardado"); }catch(e){ est(e.message, true); } }, 700); };
  document.querySelectorAll("[data-t]").forEach(x => x.oninput = () => { C.lista = C.lista || {}; C.lista.titulos = C.lista.titulos || {}; C.lista.titulos[x.dataset.t] = x.value; guardarLista(); });
  $("#logoB").onclick = () => $("#logoF").click();
  $("#logoF").onchange = async () => { const f = $("#logoF").files[0]; if(!f) return; est("Subiendo el logo…");
    try{ const img = await new Promise((ok, mal) => { const r = new FileReader(); r.onload = () => ok(r.result); r.onerror = () => mal(new Error("No pude leer esa imagen.")); r.readAsDataURL(f); });
      const r = await post("/img", {img, logo: true}); C.lista = C.lista || {}; C.lista.logo = r.iid; await post("", {lista: C.lista}); est("✓ guardado"); pintar(); }
    catch(e){ est(e.message, true); } };
  if($("#logoX")) $("#logoX").onclick = async () => { C.lista.logo = ""; try{ await post("", {lista: C.lista}); est("✓ guardado"); }catch(e){ est(e.message, true); } pintar(); };
  const pintarAj = i => { const a = +((C.lista || {}).ajuste || 0), pr = C.productos[i].precio, d = document.querySelector(`[data-aj="${i}"]`), sp = document.querySelector(`[data-ajp="${i}"]`);
    if(d) d.textContent = a && pr ? "→ " + ajustar(pr, a) : ""; if(sp) sp.textContent = pr ? ajustar(pr, a) : "—"; };
  document.querySelectorAll(".pre input").forEach(x => x.addEventListener("input", () => pintarAj(+x.dataset.i)));
  const cambiar = async (signo) => { const pct = Math.abs(parseFloat($("#pct").value) || 0); if(!pct) return alert("Escribí el porcentaje, por ejemplo 5.");
    if(!confirm(`${signo > 0 ? "AUMENTAR" : "BAJAR"} ${pct}% todos los precios cargados. Cambia los precios de verdad (lista y catálogo). Se puede deshacer. ¿Seguimos?`)) return;
    try{ const r = await post("/precios_pct", {pct: signo * pct, redondeo: +$("#red").value}); r.precios.forEach((x, i) => C.productos[i].precio = x); C._previos = r.hay_previos; pintar(); est(`✓ ${r.cambiados} precios ${signo > 0 ? "aumentados" : "bajados"} ${pct}%`); }catch(e){ est(e.message, true); } };
  $("#subir").onclick = () => cambiar(1); $("#bajar").onclick = () => cambiar(-1);
  if(C._previos) $("#deshacer").style.display = "";
  $("#deshacer").onclick = async () => { try{ const r = await post("/precios_pct", {deshacer: true}); r.precios.forEach((x, i) => C.productos[i].precio = x); C._previos = false; pintar(); est("✓ precios como estaban"); }catch(e){ est(e.message, true); } };
  if($("#quitaAj")) $("#quitaAj").onclick = () => { C.lista.ajuste = 0; guardarLista(); pintar(); };
  document.querySelectorAll("[data-l]").forEach(x => x.oninput = () => { C.lista = C.lista || {}; C.lista[x.dataset.l] = x.value; if(x.dataset.l === "nota" && $("#notaImp")) $("#notaImp").textContent = x.value; est("…"); clearTimeout(tG);
    tG = setTimeout(async () => { try{ await post("", {lista: C.lista}); est("✓ guardado"); }catch(e){ est(e.message, true); } }, 700); });
}
$("#pdf").onclick = () => window.print();
(async () => { try{ const r = await fetch(DATA), j = await r.json(); if(!r.ok) throw new Error(j.detail || "No se pudo abrir.");
    C = j.catalogo; C.portada = C.portada || {}; C.productos = C.productos || []; C._previos = Array.isArray(C.precios_previos) && C.precios_previos.length > 0; $("#barra").style.display = "flex"; $("#alcat").href = CAT; $("#alped").href = location.pathname.replace(/precios$/, "pedido") + location.search;
    if(VOLVER){ $("#volver").style.display = ""; $("#volver").href = VOLVER; }
    if(ED && C.token){ const u = location.origin + "/c/" + C.token + "/precios"; $("#link").style.display = ""; $("#link").onclick = async () => { try{ await navigator.clipboard.writeText(u); est("✓ link copiado"); }catch(e){ prompt("Copiá el link:", u); } }; }
    pintar(); }catch(e){ $("#msg").textContent = e.message; } })();
</script></body></html>"""


# 🧾 NOTA DE PEDIDO / REMITO: los productos del catálogo con su precio; se cargan las cantidades y saca los totales.
# No guarda nada en el servidor: el borrador queda en el navegador de quien lo llena. Sirve con sesión (la arma ella)
# y con el link público (la llena el cliente y la manda por WhatsApp o en PDF). Sólo se imprimen los renglones con cantidad.
PEDIDO = r"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%%TITULO%%</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,500&display=swap" rel="stylesheet">
<style>
:root{--caja:rgba(233,197,139,.24);--papel:#F6F1E9;--tinta:#1c1917;--suave:#8a7f74;--raya:rgba(28,25,23,.16);--serif:"Cormorant Garamond",Georgia,serif;--sans:Montserrat,system-ui,sans-serif}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact} html,body{margin:0;background:#211d1b;color:var(--tinta);font-family:var(--sans);font-size:14px}
#barra{position:sticky;top:0;z-index:5;background:#1c1917;color:#fff;display:flex;gap:8px;align-items:center;justify-content:center;flex-wrap:wrap;padding:9px 10px}
#barra a,#barra button,#barra select{background:rgba(255,255,255,.13);color:#fff;border:0;border-radius:99px;padding:8px 14px;font:500 13px var(--sans);cursor:pointer;text-decoration:none;white-space:nowrap}
#barra select option{color:#1c1917} #barra button.ok{background:#e9c58b;color:#1c1917} #barra button.wa{background:#25d366;color:#06250f} #est{font-size:12.5px;color:#b9e0b9}
#hoja{background:var(--papel);max-width:860px;margin:18px auto 40px;padding:50px 48px 40px;box-shadow:0 14px 40px rgba(0,0,0,.4)}
.cab{display:flex;justify-content:space-between;align-items:flex-start;gap:20px;border-bottom:1px solid var(--tinta);padding-bottom:18px}
.logo{max-width:210px;max-height:150px;mix-blend-mode:multiply;display:block} .marca{font-weight:300;font-size:28px;letter-spacing:.3em;text-transform:uppercase}
.doc{text-align:right} .doc h1{margin:0 0 8px;font:500 15px var(--sans);letter-spacing:.3em;text-transform:uppercase}
.dato{display:flex;gap:8px;align-items:center;justify-content:flex-end;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--suave);margin-top:5px}
.ed{font:inherit;color:var(--tinta);background:var(--caja);border:1px dashed rgba(28,25,23,.35);border-radius:6px;padding:4px 8px;letter-spacing:normal;text-transform:none}
.cli{display:grid;grid-template-columns:1.4fr 1fr;gap:8px 18px;margin:18px 0 6px} .cli label{display:block;font-size:9.5px;font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:var(--suave);margin-bottom:3px} .cli .ed{width:100%;font-size:14px}
table{width:100%;border-collapse:collapse;margin-top:10px}
th{font-size:9.5px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--suave);text-align:left;padding:14px 8px 8px 0;border-bottom:1px solid var(--tinta);white-space:nowrap}
td{padding:9px 8px 9px 0;border-bottom:1px solid var(--raya);vertical-align:middle} tr{break-inside:avoid;page-break-inside:avoid}
th.n,td.n{text-align:right;padding-right:0;white-space:nowrap} th.c,td.c{text-align:center}
tr.lin td{padding:22px 0 6px;border-bottom:0} .lt{display:block;background:var(--caja);border-radius:6px;padding:5px 10px;font-weight:500;font-size:12px;letter-spacing:.28em;text-transform:uppercase}
tr.lin{break-after:avoid;page-break-after:avoid}
.art{font-size:11px;font-weight:600;letter-spacing:.14em;white-space:nowrap} .nom{font-family:var(--serif);font-weight:500;font-size:18px;line-height:1.1}
.sub2{font-size:10.5px;color:var(--suave);margin-top:2px} .det{width:100%;font-size:12px;margin-top:5px}
.cant{width:66px;text-align:center;font-size:15px;font-weight:600} .pu{font-family:var(--serif);font-size:18px} .st{font-family:var(--serif);font-weight:600;font-size:19px}
.tot{margin:20px 0 0 auto;width:330px;max-width:100%} .tot div{display:flex;justify-content:space-between;align-items:center;padding:5px 0;font-size:13px}
.tot .gr{border-top:1px solid var(--tinta);margin-top:6px;padding-top:10px;font:600 24px var(--serif)} .tot .gr span:first-child{font:600 11px var(--sans);letter-spacing:.26em;text-transform:uppercase}
.obs{margin-top:22px} .obs textarea{width:100%;min-height:60px;resize:vertical;font-size:13px;line-height:1.5} .obs label{display:block;font-size:9.5px;font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:var(--suave);margin-bottom:4px}
.firmas{display:none;justify-content:space-between;gap:40px;margin-top:26mm} .firmas div{flex:1;border-top:1px solid var(--tinta);padding-top:6px;text-align:center;font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:var(--suave)}
.pie{margin-top:22px;text-align:center;font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:#4a433d}
.ayuda{text-align:center;font-size:12px;color:var(--suave);margin:16px 0 0} .imp{display:none} #msg{color:#8a7f74;text-align:center;padding:40px}
@media(max-width:640px){#hoja{margin:0;padding:26px 14px;box-shadow:none}.cab{flex-direction:column}.doc{text-align:left}.dato{justify-content:flex-start}.cli{grid-template-columns:1fr}
  th.pu0,td.pu0{display:none}.cant{width:54px}.nom{font-size:16px}.st{font-size:16px}}
@page{size:A4;margin:12mm 0}
@media print{html,body,#hoja{background:#fff}#barra,.ayuda,.no-imp{display:none!important}#hoja{margin:0;max-width:none;box-shadow:none;padding:4mm 14mm 0}
  .ed{background:none;border:0;padding:0} .ed:placeholder-shown{visibility:hidden} tr.vacio,tbody.vacio{display:none} .imp{display:block} .det.ed:placeholder-shown,.obs:has(textarea:placeholder-shown){display:none}
  textarea{display:none!important} .cant{width:auto} .firmas.si{display:flex} th.pu0,td.pu0{display:table-cell}}
</style></head><body>
<div id="barra" style="display:none"><a id="volver" style="display:none">◀ Editar</a><a id="alcat">📖 Catálogo</a>
  <select id="tipo" aria-label="Tipo de documento"><option value="Nota de pedido">Nota de pedido</option><option value="Remito">Remito</option><option value="Presupuesto">Presupuesto</option></select>
  <button id="pdf" class="ok">⬇ PDF</button><button id="wa" class="wa">WhatsApp ▸</button><button id="link" style="display:none">🔗 Link para el cliente</button><button id="conf" class="ok" style="display:none">✅ Confirmar pedido</button><a id="alstock" style="display:none">📦 Stock</a><button id="vaciar">Vaciar</button><span id="est"></span></div>
<div id="hoja"><div id="msg">Abriendo…</div></div>
<script>
const IMG = "%%IMG%%", DATA = "%%DATA%%", CAT = "%%CAT%%", VOLVER = "%%VOLVER%%", APIC = "%%PROPIA%%", PROPIA = !!APIC;
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const $ = q => document.querySelector(q); let C = null, P = {}, CLAVE = "", ST = null;
const LINEAS = {"6": "Línea 600 · Seamless", "7": "Línea 700 · Morley", "8": "Línea 800 · Modeladora", "9": "Línea 900 · Segunda piel", "conj": "Conjuntos", "otros": "Otros artículos"};
const lineaDe = p => { if(/\bconjuntos?\b/i.test(p.nombre || "")) return "conj"; const m = /\d+/.exec(p.articulo || ""), n = m ? +m[0] : 0; return n >= 100 ? String(Math.floor(n / 100)) : "otros"; };
const ordenDe = k => k === "conj" ? 1e6 : k === "otros" ? 1e7 : +k;
// "$26,520.00" · "$19.800" · "19800,50" → número. Un solo separador con 3 cifras detrás es de miles.
function num(txt){ const m = /[\d.,]+/.exec(String(txt || "")); if(!m) return 0; let n = m[0].replace(/[.,]+$/, ""); const uc = n.lastIndexOf(","), up = n.lastIndexOf("."); let dec = "";
  if(uc >= 0 && up >= 0) dec = uc > up ? "," : "."; else { const sep = uc >= 0 ? "," : up >= 0 ? "." : ""; if(sep && (n.length - 1 - n.lastIndexOf(sep) !== 3)) dec = sep; }
  const mil = dec === "," ? "." : dec === "." ? "," : (uc >= 0 ? "," : "."); n = n.split(mil).join(""); if(dec) n = n.replace(dec, "."); const v = parseFloat(n); return isFinite(v) ? v : 0; }
const plata = v => "$ " + v.toLocaleString("es-AR", {minimumFractionDigits: v % 1 ? 2 : 0, maximumFractionDigits: 2});
const hoy = () => { const d = new Date(); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); };
const fechaLinda = f => f ? f.split("-").reverse().join("/") : "";
const guardar = () => { try{ localStorage.setItem(CLAVE, JSON.stringify(P)); }catch(_){} };
const precioDe = (p, i) => { const k = (P.pu || {})[i]; return k != null && k !== "" ? num(k) : num(p.precio) * (1 + (+((C.lista || {}).ajuste || 0)) / 100); };
function cuentas(){ let un = 0, sub = 0; C.productos.forEach((p, i) => { const c = +((P.cant || {})[i] || 0); if(c > 0){ un += c; sub += c * precioDe(p, i); } });
  const d = Math.min(100, Math.max(0, parseFloat(P.desc) || 0)); return {un, sub, d, desc: sub * d / 100, total: sub * (1 - d / 100)}; }
// LO QUE QUEDA de cada artículo: entró − pedidos confirmados (sin contar este mismo pedido si ya estaba confirmado).
const quedaDe = i => { if(!ST) return null; const id = C.productos[i].id, e = ST.entrada[id]; if(e == null) return null;
  const propio = ((ST.pedidos.find(x => x.id === P.confirmado) || {}).items || []).filter(x => x.pid === id).reduce((a, x) => a + x.cant, 0); return e - (ST.vendido[id] || 0) + propio; };
function pintarQueda(){ C.productos.forEach((p, i) => { const d = document.querySelector(`[data-q="${i}"]`); if(!d) return; const q = quedaDe(i), c = +((P.cant || {})[i] || 0);
  if(q == null){ d.textContent = ""; return; } const falta = c > q; d.style.color = falta ? "#c0392b" : q - c <= 0 ? "#b9770e" : "#2e7d4f";
  d.textContent = falta ? `⚠ Quedan ${q}: faltan ${c - q}` : c ? `Quedan ${q} → después de este pedido ${q - c}` : `Quedan ${q}`; });
  if($("#conf")) $("#conf").textContent = P.confirmado && ST && ST.pedidos.some(x => x.id === P.confirmado) ? "✅ Guardar cambios del pedido" : "✅ Confirmar pedido"; }
function totales(){ const t = cuentas(); pintarQueda();
  C.productos.forEach((p, i) => { const c = +((P.cant || {})[i] || 0), tr = document.querySelector(`tr[data-i="${i}"]`); if(!tr) return; tr.classList.toggle("vacio", !(c > 0)); tr.querySelector(".st").textContent = c > 0 ? plata(c * precioDe(p, i)) : "—"; tr.querySelector(".imp").textContent = c > 0 ? c : ""; });
  document.querySelectorAll("tbody.grupo").forEach(g => g.classList.toggle("vacio", !g.querySelector("tr[data-i]:not(.vacio)")));
  $("#tUn").textContent = t.un; $("#tSub").textContent = plata(t.sub); $("#tDesc").textContent = t.d ? "− " + plata(t.desc) : "—"; $("#tTot").textContent = plata(t.total); $("#fDesc").style.display = t.d ? "" : "none"; $("#dImp").textContent = t.d ? " (" + t.d + "%)" : ""; }
function pintar(){
  const L = C.lista || {}, marca = L.titulo || C.portada.titulo || C.nombre || "", ps = C.productos.map((p, i) => ({p, i})).filter(x => x.p.nombre || x.p.articulo);
  const grupos = {}; ps.forEach(x => (grupos[lineaDe(x.p)] = grupos[lineaDe(x.p)] || []).push(x));
  const claves = Object.keys(grupos).sort((a, b) => ordenDe(a) - ordenDe(b)), conTit = !(claves.length === 1 && claves[0] === "otros");
  const tit = k => (L.titulos || {})[k] || LINEAS[k] || `Línea ${k}00`;
  const fila = ({p, i}) => { const nom = String(p.nombre || "").trim(), ic = nom.indexOf(","), t = ic > 3 ? nom.slice(0, ic).trim() : nom;
    const tal = String(p.talles || "").split(/[,·\/|;]+|\s{2,}/).map(x => x.trim()).filter(Boolean).join(" · "), pu = precioDe(p, i);
    return `<tr data-i="${i}"><td class="art">${esc(p.articulo || "")}</td><td><div class="nom">${esc(t)}</div><div class="sub2 no-imp">${esc([tal, p.colores].filter(Boolean).join(" — "))}</div><div class="sub2 no-imp" data-q="${i}" style="font-weight:600"></div>
        <input class="ed det" data-det="${i}" value="${esc((P.det || {})[i] || "")}" placeholder="Talles y colores (ej: 3 M negro, 3 L nude)"></td>
      <td class="c"><input class="ed cant no-imp" data-c="${i}" type="number" min="0" step="1" inputmode="numeric" value="${esc((P.cant || {})[i] || "")}" placeholder="0" aria-label="Cantidad de ${esc(t)}"><span class="imp cant"></span></td>
      <td class="n pu pu0">${PROPIA ? `<input class="ed no-imp" data-pu="${i}" value="${esc((P.pu || {})[i] != null && (P.pu || {})[i] !== "" ? (P.pu || {})[i] : (pu ? plata(pu) : ""))}" style="width:104px;text-align:right" aria-label="Precio unitario"><span class="imp" data-pui="${i}">${pu ? plata(pu) : "—"}</span>` : (pu ? plata(pu) : "—")}</td>
      <td class="n st">—</td></tr>`; };
  $("#hoja").innerHTML = `<div class="cab"><div>${L.logo ? `<img class="logo" src="${IMG}${L.logo}.jpg" alt="${esc(marca)}">` : `<div class="marca">${esc(marca)}</div>`}
        ${PROPIA ? `<div class="no-imp" style="margin-top:8px"><button id="logoB" class="ed" style="cursor:pointer;font-size:12px">🖼 ${L.logo ? "Cambiar el logo" : "Subir el logo"}</button>${L.logo ? ` <button id="logoX" class="ed" style="cursor:pointer;font-size:12px;background:none">Quitar</button>` : ""}<input type="file" id="logoF" accept="image/*" style="display:none"></div>` : ""}</div>
      <div class="doc"><h1 id="docT">${esc(P.tipo)}</h1>
        <div class="dato">N° <input class="ed" data-p="nro" value="${esc(P.nro || "")}" placeholder="0001" style="width:90px;text-align:right"></div>
        <div class="dato">Fecha <input class="ed no-imp" data-p="fecha" type="date" value="${esc(P.fecha)}"><span class="imp" id="fImp" style="color:var(--tinta)">${fechaLinda(P.fecha)}</span></div></div></div>
    <div class="cli"><div><label>Cliente</label><input class="ed" data-p="cliente" value="${esc(P.cliente || "")}" placeholder="Nombre o razón social"></div><div><label>CUIT / DNI</label><input class="ed" data-p="cuit" value="${esc(P.cuit || "")}" placeholder=" "></div>
      <div><label>Dirección y localidad</label><input class="ed" data-p="dir" value="${esc(P.dir || "")}" placeholder=" "></div><div><label>Teléfono</label><input class="ed" data-p="tel" value="${esc(P.tel || "")}" placeholder=" "></div>
      <div><label>Envío / transporte</label><input class="ed" data-p="envio" value="${esc(P.envio || "")}" placeholder=" "></div><div><label>Forma de pago</label><input class="ed" data-p="pago" value="${esc(P.pago || "")}" placeholder=" "></div></div>
    ${ps.length ? `<table><thead><tr><th>Art.</th><th>Producto</th><th class="c">Cant.</th><th class="n pu0">Precio u.</th><th class="n">Subtotal</th></tr></thead>
      ${claves.map(k => `<tbody class="grupo">${conTit ? `<tr class="lin"><td colspan="5"><span class="lt">${esc(tit(k))}</span></td></tr>` : ""}${grupos[k].map(fila).join("")}</tbody>`).join("")}</table>` : `<p style="text-align:center;color:var(--suave)">Este catálogo todavía no tiene productos.</p>`}
    <div class="tot"><div><span>Unidades</span><b id="tUn">0</b></div><div><span>Subtotal</span><span id="tSub"></span></div>
      <div class="no-imp"><span>Descuento %</span><input class="ed" data-p="desc" type="number" min="0" max="100" step="0.5" value="${esc(P.desc || "")}" placeholder="0" style="width:80px;text-align:right"></div>
      <div id="fDesc"><span>Descuento<span id="dImp"></span></span><span id="tDesc"></span></div><div class="gr"><span>Total</span><span id="tTot"></span></div></div>
    <div class="obs"><label>Observaciones</label><textarea class="ed" data-p="obs" placeholder="+ tocá acá para escribir (opcional)">${esc(P.obs || "")}</textarea><div class="imp" id="obsImp" style="white-space:pre-wrap;font-size:13px">${esc(P.obs || "")}</div></div>
    <div class="firmas ${P.tipo === "Remito" ? "si" : ""}"><div>Entregó</div><div>Recibí conforme · firma y aclaración</div></div>
    ${C.contacto ? `<div class="pie">${esc(C.contacto)}</div>` : ""}
    <p class="ayuda">Cargá las cantidades: los totales se calculan solos. En el PDF salen sólo los artículos con cantidad. Lo que escribís queda guardado en este dispositivo.</p>`;
  document.querySelectorAll("[data-c]").forEach(x => x.oninput = () => { P.cant = P.cant || {}; const v = Math.max(0, Math.floor(+x.value || 0)); if(v) P.cant[x.dataset.c] = v; else delete P.cant[x.dataset.c]; guardar(); totales(); });
  document.querySelectorAll("[data-c]").forEach(x => x.onkeydown = e => { if(e.key === "Enter"){ const t = [...document.querySelectorAll("[data-c]")], n = t[t.indexOf(x) + 1]; if(n){ n.focus(); n.select(); } } });
  document.querySelectorAll("[data-det]").forEach(x => x.oninput = () => { P.det = P.det || {}; P.det[x.dataset.det] = x.value; guardar(); });
  document.querySelectorAll("[data-pu]").forEach(x => x.oninput = () => { P.pu = P.pu || {}; P.pu[x.dataset.pu] = x.value; const i = +x.dataset.pu, v = precioDe(C.productos[i], i); document.querySelector(`[data-pui="${i}"]`).textContent = v ? plata(v) : "—"; guardar(); totales(); });
  document.querySelectorAll("[data-p]").forEach(x => x.oninput = () => { P[x.dataset.p] = x.value; if(x.dataset.p === "obs") $("#obsImp").textContent = x.value; if(x.dataset.p === "fecha") $("#fImp").textContent = fechaLinda(x.value); guardar(); totales(); });
  totales();
  if(!PROPIA) return;
  const mandar = async (u, b) => { const r = await fetch(APIC + u, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(b)}); const j = await r.json().catch(() => ({})); if(!r.ok) throw new Error(j.detail || "No se pudo guardar."); return j; };
  const av = (t, mal) => { $("#est").textContent = t; $("#est").style.color = mal ? "#f08080" : "#b9e0b9"; };
  $("#logoB").onclick = () => $("#logoF").click();
  $("#logoF").onchange = async () => { const f = $("#logoF").files[0]; if(!f) return; av("Subiendo el logo…");
    try{ const img = await new Promise((ok, mal) => { const r = new FileReader(); r.onload = () => ok(r.result); r.onerror = () => mal(new Error("No pude leer esa imagen.")); r.readAsDataURL(f); });
      const r = await mandar("/img", {img, logo: true}); C.lista = C.lista || {}; C.lista.logo = r.iid; await mandar("", {lista: C.lista}); av("✓ logo guardado"); pintar(); }
    catch(e){ av(e.message, true); } };
  if($("#logoX")) $("#logoX").onclick = async () => { C.lista.logo = ""; try{ await mandar("", {lista: C.lista}); av("✓ guardado"); }catch(e){ av(e.message, true); } pintar(); };
}
function textoWA(){ const t = cuentas(), r = [`*${P.tipo}${P.nro ? " N° " + P.nro : ""}* · ${fechaLinda(P.fecha)}`];
  if(P.cliente) r.push("Cliente: " + P.cliente + (P.cuit ? " · " + P.cuit : "")); if(P.dir) r.push(P.dir); if(P.tel) r.push("Tel: " + P.tel); r.push("");
  C.productos.forEach((p, i) => { const c = +((P.cant || {})[i] || 0); if(!(c > 0)) return; const pu = precioDe(p, i), nom = String(p.nombre || "").split(",")[0].trim(), d = (P.det || {})[i];
    r.push(`${c} × ${p.articulo ? "Art. " + p.articulo + " " : ""}${nom}${d ? " (" + d + ")" : ""} · ${plata(pu)} c/u = ${plata(c * pu)}`); });
  r.push(""); r.push(`Unidades: ${t.un}`); if(t.d){ r.push(`Subtotal: ${plata(t.sub)}`); r.push(`Descuento ${t.d}%: − ${plata(t.desc)}`); } r.push(`*Total: ${plata(t.total)}*`);
  if(P.envio) r.push("Envío: " + P.envio); if(P.pago) r.push("Pago: " + P.pago); if(P.obs) r.push("Obs.: " + P.obs); return r.join("\n"); }
const hayAlgo = () => cuentas().un > 0;
$("#pdf").onclick = () => { if(!hayAlgo()) return alert("Cargá al menos una cantidad."); const t = document.title; document.title = `${P.tipo}${P.nro ? " " + P.nro : ""}${P.cliente ? " - " + P.cliente : ""}`; window.print(); document.title = t; };
$("#wa").onclick = () => { if(!hayAlgo()) return alert("Cargá al menos una cantidad."); window.open("https://wa.me/?text=" + encodeURIComponent(textoWA()), "_blank"); };
$("#tipo").onchange = () => { P.tipo = $("#tipo").value; guardar(); pintar(); };
$("#vaciar").onclick = () => { if(!confirm("¿Vaciar todo y empezar una nueva?" + (P.confirmado ? " (El pedido confirmado queda guardado en Stock.)" : ""))) return; P = {tipo: P.tipo, fecha: hoy()}; guardar(); pintar(); };
$("#conf").onclick = async () => { if(!hayAlgo()) return alert("Cargá al menos una cantidad.");
  const items = [], faltan = []; C.productos.forEach((p, i) => { const c = +((P.cant || {})[i] || 0); if(!(c > 0)) return; items.push({pid: p.id, cant: c, pu: precioDe(p, i), det: (P.det || {})[i] || ""});
    const q = quedaDe(i); if(q != null && c > q) faltan.push(`${p.articulo || p.nombre}: pide ${c}, quedan ${q}`); });
  if(faltan.length && !confirm("OJO, no alcanza el stock de:\n\n" + faltan.join("\n") + "\n\n¿Confirmar igual?")) return;
  const av = (t, mal) => { $("#est").textContent = t; $("#est").style.color = mal ? "#f08080" : "#b9e0b9"; };
  try{ const r = await fetch(APIC + "/stock/pedido", {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({id: P.confirmado || "", nro: P.nro || "", tipo: P.tipo, fecha: P.fecha, cliente: P.cliente, cuit: P.cuit, dir: P.dir, tel: P.tel, envio: P.envio, pago: P.pago, obs: P.obs, desc: P.desc, items})});
    const j = await r.json().catch(() => ({})); if(!r.ok) throw new Error(j.detail || "No se pudo confirmar.");
    ST = j.stock; P.confirmado = j.pedido.id; P.nro = j.pedido.nro; guardar(); pintar(); av(j.actualizado ? "✓ pedido N° " + j.pedido.nro + " actualizado" : "✓ pedido N° " + j.pedido.nro + " confirmado: ya descontó del stock"); }
  catch(e){ av(e.message, true); } };
(async () => { try{ const r = await fetch(DATA), j = await r.json(); if(!r.ok) throw new Error(j.detail || "No se pudo abrir.");
    C = j.catalogo; C.portada = C.portada || {}; C.productos = C.productos || []; CLAVE = "luma_pedido_" + (C.id || C.token || location.pathname);
    try{ P = JSON.parse(localStorage.getItem(CLAVE) || "{}") || {}; }catch(_){ P = {}; }
    P.tipo = P.tipo || "Nota de pedido"; P.fecha = P.fecha || hoy(); $("#tipo").value = P.tipo;
    $("#barra").style.display = "flex"; $("#alcat").href = CAT; if(VOLVER){ $("#volver").style.display = ""; $("#volver").href = VOLVER; }
    if(PROPIA){ $("#conf").style.display = ""; $("#alstock").style.display = ""; $("#alstock").href = location.pathname.replace(/pedido$/, "stock") + location.search;
      try{ const rs = await fetch(APIC + "/stock"), js = await rs.json(); if(rs.ok){ ST = js.stock; C.productos = js.catalogo.productos; } }catch(_){}
      if(P.confirmado && ST && !ST.pedidos.some(x => x.id === P.confirmado)) delete P.confirmado; }
    if(PROPIA && C.token){ const u = location.origin + "/c/" + C.token + "/pedido"; $("#link").style.display = ""; $("#link").onclick = async () => { try{ await navigator.clipboard.writeText(u); $("#est").textContent = "✓ link copiado"; }catch(e){ prompt("Copiá el link:", u); } }; }
    pintar(); }catch(e){ $("#msg").textContent = e.message; } })();
</script></body></html>"""

# 📦 STOCK Y PEDIDOS: cuánto entró de cada artículo, cuánto se llevan los pedidos confirmados y cuánto queda.
STOCK = r"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Stock y pedidos</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&family=Cormorant+Garamond:wght@500;600&display=swap" rel="stylesheet">
<style>
:root{--caja:rgba(233,197,139,.24);--papel:#F6F1E9;--tinta:#1c1917;--suave:#8a7f74;--raya:rgba(28,25,23,.16);--serif:"Cormorant Garamond",Georgia,serif;--sans:Montserrat,system-ui,sans-serif}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact} html,body{margin:0;background:#211d1b;color:var(--tinta);font-family:var(--sans);font-size:14px}
#barra{position:sticky;top:0;z-index:5;background:#1c1917;color:#fff;display:flex;gap:8px;align-items:center;justify-content:center;flex-wrap:wrap;padding:9px 10px}
#barra a,#barra button{background:rgba(255,255,255,.13);color:#fff;border:0;border-radius:99px;padding:8px 14px;font:500 13px var(--sans);cursor:pointer;text-decoration:none;white-space:nowrap}
#barra .ok{background:#e9c58b;color:#1c1917} #est{font-size:12.5px;color:#b9e0b9}
#hoja{background:var(--papel);max-width:1040px;margin:18px auto 40px;padding:40px 40px 36px;box-shadow:0 14px 40px rgba(0,0,0,.4)}
h1{font:500 16px var(--sans);letter-spacing:.3em;text-transform:uppercase;margin:0 0 4px} h2{font:500 13px var(--sans);letter-spacing:.28em;text-transform:uppercase;margin:38px 0 6px;border-bottom:1px solid var(--tinta);padding-bottom:8px}
.hint{font-size:12px;color:var(--suave);margin:4px 0 0} .res{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0 4px}
.res div{flex:1;min-width:120px;background:var(--caja);border-radius:8px;padding:10px 12px} .res b{display:block;font:600 26px var(--serif)} .res span{font-size:9.5px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--suave)}
table{width:100%;border-collapse:collapse;margin-top:8px}
th{font-size:9.5px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:var(--suave);text-align:left;padding:12px 8px 8px 0;border-bottom:1px solid var(--tinta);white-space:nowrap}
td{padding:8px 8px 8px 0;border-bottom:1px solid var(--raya);vertical-align:middle} tr{break-inside:avoid}
th.n,td.n{text-align:right;padding-right:0;white-space:nowrap} th.c,td.c{text-align:center}
tr.lin td{padding:20px 0 6px;border-bottom:0} .lt{display:block;background:var(--caja);border-radius:6px;padding:5px 10px;font-weight:500;font-size:12px;letter-spacing:.28em;text-transform:uppercase}
.art{font-size:11px;font-weight:600;letter-spacing:.14em;white-space:nowrap} .nom{font-family:var(--serif);font-weight:500;font-size:18px;line-height:1.1}
.ed{font:inherit;color:var(--tinta);background:var(--caja);border:1px dashed rgba(28,25,23,.35);border-radius:6px;padding:4px 8px}
.ent{width:84px;text-align:center;font-weight:600;font-size:15px} .num{font:600 19px var(--serif)} .q{font:600 22px var(--serif)}
.eq{font-size:12.5px;white-space:nowrap} .eq b{font:600 17px var(--serif)} .bu{width:58px;text-align:center;font-size:12.5px}
.q.ok{color:#2e7d4f}.q.poco{color:#b9770e}.q.nada{color:#c0392b} tr.tot td{border-top:1px solid var(--tinta);border-bottom:0;font-weight:600;padding-top:12px}
.barrita{height:5px;border-radius:9px;background:rgba(28,25,23,.12);margin-top:5px;overflow:hidden;min-width:70px} .barrita i{display:block;height:100%;background:#2e7d4f}
.pe{border-bottom:1px solid var(--raya);padding:11px 0} .pe .c1{display:flex;justify-content:space-between;gap:10px;align-items:baseline;flex-wrap:wrap} .pe b{font:600 19px var(--serif)}
.pe .det{font-size:12.5px;color:#4a433d;margin-top:6px;line-height:1.6;display:none} .pe.ab .det{display:block}
.bp{font:500 12px var(--sans);padding:5px 11px;border-radius:99px;border:1px solid rgba(28,25,23,.35);background:#fff;cursor:pointer} .imp{display:none} #msg{color:var(--suave);text-align:center;padding:40px}
@media(max-width:640px){#hoja{margin:0;padding:22px 12px;box-shadow:none}.ent{width:64px}.nom{font-size:16px}th.v,td.v{display:none}.eq b{font-size:15px}}
@page{size:A4;margin:12mm 0}
@media print{html,body,#hoja{background:#fff}#barra,.no-imp{display:none!important}#hoja{margin:0;max-width:none;box-shadow:none;padding:2mm 14mm 0}.ed{background:none;border:0;padding:0}.ent,.bu{display:none}.imp{display:inline}.pe .det{display:block}}
</style></head><body>
<div id="barra" style="display:none"><a id="volver">◀ Editar</a><a id="alped" class="ok">🧾 Nuevo pedido</a><button id="pdf">⬇ PDF</button><span id="est"></span></div>
<div id="hoja"><div id="msg">Abriendo…</div></div>
<script>
const API = "%%API%%", PED = "%%PED%%", VOLVER = "%%VOLVER%%";
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const $ = q => document.querySelector(q); let C = null, S = null, abiertos = {};
const est = (t, mal) => { $("#est").textContent = t; $("#est").style.color = mal ? "#f08080" : "#b9e0b9"; };
const post = async (u, b) => { const r = await fetch(API + u, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(b || {})}); const j = await r.json().catch(() => ({})); if(!r.ok) throw new Error(j.detail || "No se pudo guardar."); return j; };
const LINEAS = {"6": "Línea 600 · Seamless", "7": "Línea 700 · Morley", "8": "Línea 800 · Modeladora", "9": "Línea 900 · Segunda piel", "conj": "Conjuntos", "otros": "Otros artículos"};
const lineaDe = p => { if(/\bconjuntos?\b/i.test(p.nombre || "")) return "conj"; const m = /\d+/.exec(p.articulo || ""), n = m ? +m[0] : 0; return n >= 100 ? String(Math.floor(n / 100)) : "otros"; };
const ordenDe = k => k === "conj" ? 1e6 : k === "otros" ? 1e7 : +k;
const plata = v => "$ " + (+v || 0).toLocaleString("es-AR", {minimumFractionDigits: v % 1 ? 2 : 0, maximumFractionDigits: 2});
const fecha = f => f ? f.slice(0, 10).split("-").reverse().join("/") : "";
const nomDe = p => String(p.nombre || "").split(",")[0].trim();
// EL BULTO de cada artículo: 50, salvo colaless, vedetinas y short que vienen de a 100. Se cambia en la casilla.
const bultoDe = p => +(S.bulto || {})[p.id] || (/colaless|vedetina|short/i.test(p.nombre || "") ? 100 : 50);
const porBulto = p => bultoDe(p) * (S.bulto_en === "un" ? 1 : 12);      // en unidades
const enDoc = q => { const neg = q < 0, a = Math.abs(q), d = Math.floor(a / 12), r = a % 12; return (neg ? "−" : "") + (r ? `<b>${d}</b> doc + ${r} u` : `<b>${d}</b> doc`); };
const enBul = (q, p) => { const pb = porBulto(p), neg = q < 0, a = Math.abs(q), b = Math.floor(a / pb), r = a - b * pb, doc = S.bulto_en !== "un";
  const resto = !r ? "" : doc ? (r % 12 ? ` + ${(r / 12).toLocaleString("es-AR", {maximumFractionDigits: 1})} doc` : ` + ${r / 12} doc`) : ` + ${r} u`; return (neg ? "−" : "") + `<b>${b}</b> ${b === 1 ? "bulto" : "bultos"}${resto}`; };
function numeros(){ let e = 0, v = 0; C.productos.forEach(p => { e += S.entrada[p.id] || 0; v += S.vendido[p.id] || 0; });
  $("#rE").textContent = e; $("#rV").textContent = v; $("#rQ").textContent = e - v; $("#rP").textContent = S.pedidos.length; $("#tE").textContent = e; $("#tV").textContent = v; $("#tQ").textContent = e - v; $("#tD").innerHTML = enDoc(e - v);
  let tb = 0; C.productos.forEach(p => { const q = (S.entrada[p.id] || 0) - (S.vendido[p.id] || 0); if(q > 0) tb += q / porBulto(p); }); $("#tB").innerHTML = `<b>${tb.toLocaleString("es-AR", {maximumFractionDigits: 1})}</b> bultos`;
  C.productos.forEach(p => { const tr = document.querySelector(`tr[data-id="${p.id}"]`); if(!tr) return; const en = S.entrada[p.id], ve = S.vendido[p.id] || 0, q = (en || 0) - ve;
    tr.querySelector(".ven").textContent = ve || "—"; const c = tr.querySelector(".q"); c.textContent = en == null && !ve ? "—" : q; c.className = "q " + (en == null && !ve ? "" : q < 0 ? "nada" : q === 0 ? "nada" : en && q <= en * .15 ? "poco" : "ok");
    tr.querySelector(".barrita i").style.width = en ? Math.max(0, Math.min(100, q / en * 100)) + "%" : "0"; tr.querySelector(".imp").textContent = en == null ? "—" : en;
    const sin = en == null && !ve; tr.querySelector(".doc").innerHTML = sin ? "—" : enDoc(q); tr.querySelector(".bul").innerHTML = sin ? "—" : enBul(q, p); }); }
function pedidos(){ const L = S.pedidos.slice().reverse();
  $("#peds").innerHTML = L.length ? L.map(pe => `<div class="pe ${abiertos[pe.id] ? "ab" : ""}" data-pe="${pe.id}"><div class="c1"><div><b>N° ${esc(pe.nro)}</b> · ${esc(pe.cliente || "sin nombre")} <span class="hint">· ${esc(pe.tipo)} · ${fecha(pe.fecha)}</span></div>
      <div><b>${pe.unidades}</b> <span class="hint">unidades ·</span> <b>${plata(pe.total)}</b> <span class="no-imp"> <button class="bp" data-ver>Ver</button> <button class="bp" data-anular>Anular</button></span></div></div>
      <div class="det">${pe.items.map(it => `${it.cant} × ${it.articulo ? "Art. " + esc(it.articulo) + " " : ""}${esc(String(it.nombre || "").split(",")[0])}${it.det ? " (" + esc(it.det) + ")" : ""} · ${plata(it.pu)} c/u`).join("<br>")}${pe.desc ? `<br>Descuento ${pe.desc}%` : ""}${pe.obs ? `<br>Obs.: ${esc(pe.obs)}` : ""}</div></div>`).join("")
    : `<p class="hint">Todavía no confirmaste ningún pedido. Armalo en "Nuevo pedido" y tocá "Confirmar pedido".</p>`; }
function pintar(){
  const ps = C.productos.filter(p => p.nombre || p.articulo), grupos = {}; ps.forEach(p => (grupos[lineaDe(p)] = grupos[lineaDe(p)] || []).push(p));
  const claves = Object.keys(grupos).sort((a, b) => ordenDe(a) - ordenDe(b)), conTit = !(claves.length === 1 && claves[0] === "otros"), tit = k => ((C.lista || {}).titulos || {})[k] || LINEAS[k] || `Línea ${k}00`;
  $("#hoja").innerHTML = `<h1>Stock y pedidos</h1><p class="hint">${esc(C.nombre || "")}</p>
    <div class="res"><div><b id="rE">0</b><span>Entraron</span></div><div><b id="rV">0</b><span>En pedidos</span></div><div><b id="rQ">0</b><span>Quedan</span></div><div><b id="rP">0</b><span>Pedidos</span></div></div>
    <h2>Mercadería</h2><p class="hint no-imp">En "Entró" cargá la cantidad total que llegó de cada artículo (se guarda sola; Enter pasa al siguiente). "Queda" se va descontando con cada pedido confirmado.</p>
    ${ps.length ? `<table><thead><tr><th>Art.</th><th>Producto</th><th class="c">Entró</th><th class="n">En pedidos</th><th class="n">Queda</th><th class="n">En docenas</th><th class="n">En bultos</th><th class="c no-imp">Bulto de</th></tr></thead>
      ${claves.map(k => `<tbody>${conTit ? `<tr class="lin"><td colspan="8"><span class="lt">${esc(tit(k))}</span></td></tr>` : ""}${grupos[k].map(p => `<tr data-id="${p.id}"><td class="art">${esc(p.articulo || "")}</td><td><div class="nom">${esc(nomDe(p))}</div><div class="barrita no-imp"><i></i></div></td>
        <td class="c"><input class="ed ent" data-e="${p.id}" type="number" min="0" step="1" inputmode="numeric" value="${S.entrada[p.id] == null ? "" : S.entrada[p.id]}" placeholder="0" aria-label="Cantidad que entró de ${esc(nomDe(p))}"><span class="imp num"></span></td>
        <td class="n num ven">—</td><td class="n"><span class="q">—</span></td><td class="n eq doc">—</td><td class="n eq bul">—</td>
        <td class="c no-imp"><input class="ed bu" data-b="${p.id}" type="number" min="1" step="1" inputmode="numeric" value="${bultoDe(p)}" aria-label="Cuánto trae el bulto de ${esc(nomDe(p))}"></td></tr>`).join("")}</tbody>`).join("")}
      <tbody><tr class="tot"><td></td><td>Total</td><td class="c num" id="tE"></td><td class="n num" id="tV"></td><td class="n num" id="tQ"></td><td class="n eq" id="tD"></td><td class="n eq" id="tB"></td><td class="no-imp"></td></tr></tbody></table>
      <p class="hint no-imp" style="margin-top:12px">El bulto se cuenta en <select id="ben" class="ed" style="padding:2px 6px"><option value="doc">docenas</option><option value="un">unidades</option></select> · viene de 50, y de 100 en colaless, vedetinas y short. Si alguno es distinto, cambialo en "Bulto de".</p>`
      : `<p class="hint">Este catálogo todavía no tiene productos.</p><span id="tE"></span><span id="tV"></span><span id="tQ"></span><span id="tD"></span><span id="tB"></span>`}
    <h2>Pedidos confirmados</h2><div id="peds"></div>`;
  document.querySelectorAll("[data-e]").forEach(x => { x.oninput = () => { const id = x.dataset.e, v = Math.max(0, Math.floor(+x.value || 0)); S.entrada[id] = v; numeros(); est("…"); clearTimeout(x._t);
      x._t = setTimeout(async () => { try{ const r = await post("/stock/entrada", {entradas: {[id]: v}}); S.vendido = r.stock.vendido; est("✓ guardado"); }catch(e){ est(e.message, true); } }, 500); };
    x.onkeydown = e => { if(e.key === "Enter"){ const t = [...document.querySelectorAll("[data-e]")], n = t[t.indexOf(x) + 1]; if(n){ n.focus(); n.select(); } } }; });
  document.querySelectorAll("[data-b]").forEach(x => x.oninput = () => { const id = x.dataset.b, v = Math.floor(+x.value || 0); if(!(v > 0)) return; S.bulto = S.bulto || {}; S.bulto[id] = v; numeros(); est("…"); clearTimeout(x._t);
    x._t = setTimeout(async () => { try{ await post("/stock/bulto", {bultos: {[id]: v}}); est("✓ guardado"); }catch(e){ est(e.message, true); } }, 500); });
  if($("#ben")){ $("#ben").value = S.bulto_en === "un" ? "un" : "doc"; $("#ben").onchange = async () => { S.bulto_en = $("#ben").value; numeros(); try{ await post("/stock/bulto", {en: S.bulto_en}); est("✓ guardado"); }catch(e){ est(e.message, true); } }; }
  $("#peds").onclick = async e => { const d = e.target.closest("[data-pe]"); if(!d) return; const id = d.dataset.pe;
    if(e.target.closest("[data-ver]")){ abiertos[id] = !abiertos[id]; d.classList.toggle("ab"); }
    if(e.target.closest("[data-anular]")){ const pe = S.pedidos.find(x => x.id === id); if(!confirm(`¿Anular el pedido N° ${pe.nro} de ${pe.cliente || "sin nombre"}? Sus ${pe.unidades} unidades vuelven al stock.`)) return;
      try{ const r = await post("/stock/pedido/" + id + "/anular"); const ent = S.entrada, bu = S.bulto, be = S.bulto_en; S = r.stock; S.entrada = ent; S.bulto = bu; S.bulto_en = be; pedidos(); numeros(); est("✓ pedido anulado"); }catch(er){ est(er.message, true); } } };
  pedidos(); numeros();
}
$("#pdf").onclick = () => window.print();
(async () => { try{ const r = await fetch(API + "/stock"), j = await r.json(); if(!r.ok) throw new Error(j.detail || "No se pudo abrir.");
    C = j.catalogo; C.productos = C.productos || []; S = j.stock; $("#barra").style.display = "flex"; $("#volver").href = VOLVER; $("#alped").href = PED; pintar(); }catch(e){ $("#msg").textContent = e.message; } })();
</script></body></html>"""

EDITOR = r"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Catálogo · Studio Luma</title>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600&family=Playfair+Display:wght@500;600&display=swap" rel="stylesheet">
<style>
:root{--bg:#141318;--card:#1c1b22;--card-2:#26242d;--line:#3a3842;--ink:#eee;--ink-soft:#aaa;--rose-deep:#e9c58b}
*{box-sizing:border-box} body{margin:0;background:var(--bg);color:var(--ink);font-family:Jost,system-ui,sans-serif;font-size:14px}
main{max-width:980px;margin:0 auto;padding:16px} h1{font-family:"Playfair Display",serif;font-size:24px;margin:4px 0}
h2{font-size:16px;margin:0 0 8px} a{color:var(--rose-deep)} .hint{color:var(--ink-soft);font-size:12.5px} .mal{color:#f08080} .bien{color:#9fd49f}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin:12px 0}
button,.btn{background:var(--card-2);color:var(--ink);border:1px solid var(--line);border-radius:9px;padding:7px 12px;font:inherit;cursor:pointer;text-decoration:none;display:inline-block}
button.go,.btn.go{background:var(--rose-deep);color:#1c1b22;border:0;font-weight:600} button.sm{padding:3px 8px;font-size:12.5px}
input,textarea,select{width:100%;background:#141318;color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:8px;font:inherit}
label{display:block;font-size:12.5px;color:var(--ink-soft);margin:8px 0 3px}
.fila{display:flex;gap:8px;align-items:center;flex-wrap:wrap} .g2{display:grid;grid-template-columns:1fr 1fr;gap:10px} .g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}
.slot{position:relative;background:#141318 center/cover no-repeat;border:1.5px dashed var(--line);border-radius:10px;aspect-ratio:4/5;display:flex;align-items:center;justify-content:center;text-align:center;color:var(--ink-soft);font-size:12px;cursor:pointer;overflow:hidden}
.slot.con{border-style:solid} .slot .x{position:absolute;top:4px;right:4px;background:rgba(0,0,0,.65);color:#fff;border:0;border-radius:50%;width:24px;height:24px;padding:0;line-height:1}
.slot input{display:none} .fotos{display:grid;grid-template-columns:repeat(3,1fr) 1.6fr;gap:8px;margin-top:8px}
.portada{display:grid;grid-template-columns:180px 1fr;gap:14px} .portada .slot{aspect-ratio:4/5}
@media(max-width:640px){.g3{grid-template-columns:1fr 1fr}.portada{grid-template-columns:120px 1fr}.fotos{grid-template-columns:repeat(3,1fr)}.fotos .slot.grupal{grid-column:1/-1;aspect-ratio:16/10}}
</style></head><body><main>
<div class="fila"><a href="/">◀ Fotos</a><span class="hint">Catálogo v%%VERSION%%</span></div>
<div id="app"><p class="hint">Cargando…</p></div>
</main><script>
const API = "%%API%%", PREF = "%%PREF%%", PUB = "%%PUB%%";
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
let C = null, tG = null;
async function api(u, op){ const r = await fetch(API + u, op); const j = await r.json().catch(() => ({})); if(!r.ok) throw new Error(j.detail || r.status); return j; }
const post = (u, b) => api(u, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(b || {})});
const img = iid => iid ? `${API}/${C.id}/img/${iid}.jpg` : "";
function achicar(file){ return new Promise((ok, mal) => { const im = new Image(), u = URL.createObjectURL(file);
  im.onload = () => { const k = Math.min(1, 1800 / Math.max(im.width, im.height)), c = document.createElement("canvas"); c.width = Math.round(im.width * k); c.height = Math.round(im.height * k);
    c.getContext("2d").drawImage(im, 0, 0, c.width, c.height); URL.revokeObjectURL(u); ok(c.toDataURL("image/jpeg", 0.9)); };
  im.onerror = () => mal(new Error("No pude leer esa imagen.")); im.src = u; }); }
function guardar(ya){ clearTimeout(tG); $("#est") && ($("#est").textContent = "…"); tG = setTimeout(async () => {
  try{ C = (await post("/" + C.id, {nombre: C.nombre, contacto: C.contacto, portada: C.portada, productos: C.productos, fondo: C.fondo || "auto",
      fondo_img: C.fondo_img || "", fondo_osc: !!C.fondo_osc, intercalar: C.intercalar !== false, formato: C.formato === "9:16" ? "9:16" : "4:5"})).catalogo; $("#est") && ($("#est").innerHTML = '<span class="bien">✓ guardado</span>'); }
  catch(e){ $("#est") && ($("#est").innerHTML = `<span class="mal">${esc(e.message)}</span>`); } }, ya ? 0 : 700); }
function slot(clave, iid, texto, extra){ return `<label class="slot ${iid ? "con" : ""} ${extra || ""}" style="${iid ? `background-image:url('${img(iid)}')` : ""}" data-slot="${clave}">
  ${iid ? `<button class="x" data-quitar="${clave}" title="Quitar">✕</button>` : esc(texto)}<input type="file" accept="image/*" data-file="${clave}"></label>`; }
function leer(clave){ const [a, b, c] = clave.split(":"); if(a === "portada") return C.portada.img; const p = C.productos[+b]; return a === "grupal" ? p.grupal : p.figus[+c]; }
function poner(clave, iid){ const [a, b, c] = clave.split(":"); if(a === "portada") C.portada.img = iid; else { const p = C.productos[+b]; if(a === "grupal") p.grupal = iid; else p.figus[+c] = iid; } }
function pintar(){
  const link = C.token ? location.origin + PUB + "/" + C.token : "";
  $("#app").innerHTML = `<h1>📖 Catálogo</h1>
    <div class="card"><div class="g2"><div><label>Nombre del catálogo</label><input data-c="nombre" value="${esc(C.nombre)}"></div>
        <div><label>Contacto al final (WhatsApp, Instagram…)</label><input data-c="contacto" value="${esc(C.contacto || "")}" placeholder="ej: @luma.intima · 11 5555-5555"></div>
        <div><label>Fondo de las páginas</label><select id="fondoSel"><option value="auto">Como el fondo de las fotos de cada producto (automático)</option><option value="papel">Papel marfil</option><option value="color">Un color que elijo yo</option></select></div>
        <div id="fondoColW"><label>Color</label><input type="color" id="fondoCol" style="height:38px;padding:2px"></div></div>
      <div class="fila" style="margin-top:10px"><button id="fondoSubir">📷 ${C.fondo_img ? "Cambiar" : "Subir"} la imagen de fondo de todas las páginas</button><input type="file" id="fondoFile" accept="image/*" style="display:none">
        ${C.fondo_img ? `<img src="${API}/${C.id}/img/${C.fondo_img}.jpg" style="height:44px;border-radius:6px;border:1px solid var(--line)"><button id="fondoQuitar" class="sm">Quitar</button>` : `<span class="hint">Si subís una, va de fondo en todas las páginas de producto (gana sobre el color de arriba).</span>`}</div>
      <div class="g2" style="margin-top:6px"><div><label>Formato de las hojas</label><select id="fmtSel"><option value="4:5" ${C.formato !== "9:16" ? "selected" : ""}>4:5 · como las fotos</option><option value="9:16" ${C.formato === "9:16" ? "selected" : ""}>9:16 · pantalla completa del celular (historias)</option></select></div></div>
      <label style="display:flex;gap:8px;align-items:center;margin-top:10px;color:var(--ink)"><input type="checkbox" id="interc" style="width:auto" ${C.intercalar !== false ? "checked" : ""}> Intercalar la foto grupal: en un producto a la derecha, en el siguiente a la izquierda</label>
      <div class="fila" style="margin-top:12px"><button class="go" id="iaTodo">🤖 Acomodar todo el catálogo con IA (todo en figuritas)</button><span class="hint" id="iaEst">Mira las fotos de cada producto y arma el collage de cada página sin tapar caras ni prendas. Pisa lo acomodado a mano.</span></div>
      <div class="fila" style="margin-top:10px"><a class="btn go" href="${PREF}/ver?id=${C.id}" target="_blank">👁 Ver y acomodar el catálogo</a>
        <a class="btn" href="${PREF}/precios?id=${C.id}" target="_blank">💲 Lista de precios</a><a class="btn" href="${PREF}/pedido?id=${C.id}" target="_blank">🧾 Nota de pedido</a><a class="btn" href="${PREF}/stock?id=${C.id}" target="_blank">📦 Stock y pedidos</a>
        ${C.token ? `<button id="copiar">🔗 Copiar el link para clientas</button><button id="despub">Despublicar</button>` : `<button id="pub">🌐 Publicar (link para clientas)</button>`}
        <span class="hint" id="est"></span><span style="flex:1"></span><button id="otros">Mis catálogos</button></div>
      ${C.token ? `<div class="hint" style="margin-top:6px">Publicado: <a href="${link}" target="_blank">${esc(link)}</a> · lo abre cualquiera que tenga el link, sin iniciar sesión.</div>` : `<div class="hint" style="margin-top:6px">Sin publicar: sólo lo ves vos.</div>`}</div>
    <div class="card"><h2>La portada</h2><div class="portada">${slot("portada", C.portada.img, "Tocá para elegir la foto de portada")}
      <div><label>Título</label><input data-p="titulo" value="${esc(C.portada.titulo)}" placeholder="ej: Colección Verano 2027">
        <label>Leyenda</label><textarea data-p="leyenda" rows="3" placeholder="ej: Básicos sin costuras · venta por mayor y menor">${esc(C.portada.leyenda)}</textarea>
        <label>Color de las letras</label><select data-p="tono"><option value="claro" ${C.portada.tono !== "oscuro" ? "selected" : ""}>Blancas (foto oscura)</option><option value="oscuro" ${C.portada.tono === "oscuro" ? "selected" : ""}>Negras (foto clara)</option></select>
        <p class="hint">La foto va a página entera en 4:5. Si la foto ya trae el logo, dejá el título y la leyenda vacíos y no se escribe nada encima.</p></div></div></div>
    ${C.productos.map((p, i) => `<div class="card"><div class="fila" style="justify-content:space-between"><h2>Producto ${i + 1}</h2>
        <span><button class="sm" data-sube="${i}" ${i ? "" : "disabled"}>↑</button> <button class="sm" data-baja="${i}" ${i < C.productos.length - 1 ? "" : "disabled"}>↓</button> <button class="sm" data-borra="${i}">🗑</button></span></div>
      <div class="g3"><div><label>Artículo</label><input data-k="articulo" data-i="${i}" value="${esc(p.articulo)}" placeholder="ej: M326"></div>
        <div><label>Nombre</label><input data-k="nombre" data-i="${i}" value="${esc(p.nombre)}" placeholder="ej: Top sin costuras"></div>
        <div><label>Talles que vienen</label><input data-k="talles" data-i="${i}" value="${esc(p.talles)}" placeholder="ej: S · M · L · XL"></div>
        <div><label>Colores (opcional)</label><input data-k="colores" data-i="${i}" value="${esc(p.colores)}" placeholder="ej: negro, blanco, beige"></div>
        <div><label>Precio (opcional)</label><input data-k="precio" data-i="${i}" value="${esc(p.precio)}" placeholder="ej: $19.800"></div></div>
      <div class="g2"><div><label>Estilo de la página izquierda</label><select data-k="estilo" data-i="${i}">${[["figuritas", "Figuritas pegadas (3 fotos inclinadas con cinta)"], ["editorial", "Editorial (1 foto grande + 2 chicas, prolijo)"], ["trio", "Trío (3 fotos en fila, con mucho aire)"], ["plena", "Foto a página entera (la 1ª foto, datos abajo)"]].map(o => `<option value="${o[0]}" ${(p.estilo || "figuritas") === o[0] ? "selected" : ""}>${o[1]}</option>`).join("")}</select></div></div>
      <label>Página izquierda: hasta 3 fotos · Página derecha: la foto grupal (todas en 4:5)${p.lay ? ' · <span class="bien">✋ acomodada a mano</span>' : ""}</label>
      <div class="fotos">${[0, 1, 2].map(k => slot(`figu:${i}:${k}`, p.figus[k], `Foto ${k + 1}`)).join("")}${slot(`grupal:${i}`, p.grupal, "Foto grupal", "grupal")}</div></div>`).join("")}
    <p><button class="go" id="mas">＋ Agregar producto</button></p>`;
  { const f = C.fondo || "auto", sel = $("#fondoSel"), col = $("#fondoCol"), esHex = /^#/.test(f);
    sel.value = esHex ? "color" : f; col.value = esHex ? f : "#9a8f86"; $("#fondoColW").style.display = esHex ? "" : "none";
    sel.onchange = () => { C.fondo = sel.value === "color" ? col.value : sel.value; $("#fondoColW").style.display = sel.value === "color" ? "" : "none"; guardar(); };
    col.oninput = () => { C.fondo = col.value; guardar(); }; }
  $("#fondoSubir").onclick = () => $("#fondoFile").click();
  $("#fondoFile").onchange = async () => { const f = $("#fondoFile").files[0]; if(!f) return; $("#fondoSubir").textContent = "Subiendo…";
    try{ const img = await achicar(f), osc = await new Promise(ok => { const im = new Image(); im.onload = () => { const c = document.createElement("canvas"); c.width = c.height = 24; const x = c.getContext("2d"); x.drawImage(im, 0, 0, 24, 24);
          const d = x.getImageData(0, 0, 24, 24).data; let t = 0; for(let q = 0; q < d.length; q += 4) t += .2126 * d[q] + .7152 * d[q + 1] + .0722 * d[q + 2]; ok(t / 576 < 140); }; im.onerror = () => ok(false); im.src = img; });
      const r = await post(`/${C.id}/img`, {img}); C.fondo_img = r.iid; C.fondo_osc = osc; guardar(true); setTimeout(pintar, 400); }catch(e){ alert(e.message); pintar(); } };
  if($("#fondoQuitar")) $("#fondoQuitar").onclick = () => { C.fondo_img = ""; C.fondo_osc = false; guardar(true); setTimeout(pintar, 400); };
  $("#fmtSel").onchange = () => { C.formato = $("#fmtSel").value; guardar(true); };
  $("#interc").onchange = () => { C.intercalar = $("#interc").checked; guardar(true); };
  $("#iaTodo").onclick = async () => { if(!C.productos.length) return alert("Primero cargá los productos y sus fotos.");
    if(!confirm("La IA va a pasar todas las páginas a figuritas y a acomodarlas. Lo que acomodaste a mano se reemplaza (los fondos se conservan). ¿Sigo?")) return;
    const b = $("#iaTodo"); b.disabled = true; $("#iaEst").innerHTML = '⏳ Acomodando… tarda unos segundos por producto. No cierres esta pantalla.';
    try{ clearTimeout(tG); const r = await post(`/${C.id}/acomodar_ia`); C = r.catalogo; pintar();
      $("#iaEst").innerHTML = `<span class="bien">✓ ${r.paginas} páginas acomodadas${r.con_ia ? ` (${r.con_ia} mirando las fotos con IA${r.costo ? `, US$ ${r.costo}` : ""})` : " con las plantillas (la IA no estaba disponible)"}. Abrí «Ver y acomodar» para verlas.</span>`; }
    catch(e){ b.disabled = false; $("#iaEst").innerHTML = `<span class="mal">${esc(e.message)}</span>`; } };
  $$("[data-c]").forEach(x => x.oninput = () => { C[x.dataset.c] = x.value; guardar(); });
  $$("[data-p]").forEach(x => x.oninput = x.onchange = () => { C.portada[x.dataset.p] = x.value; guardar(); });
  $$("[data-k]").forEach(x => x.oninput = x.onchange = () => { C.productos[+x.dataset.i][x.dataset.k] = x.value; guardar(); });
  $$("[data-file]").forEach(x => x.onchange = async () => { const f = x.files[0]; if(!f) return; const lab = x.closest(".slot"); lab.textContent = "Subiendo…";
    try{ const r = await post(`/${C.id}/img`, {img: await achicar(f)}); poner(x.dataset.file, r.iid); guardar(true); setTimeout(pintar, 400); }catch(e){ alert(e.message); pintar(); } });
  $$("[data-quitar]").forEach(b => b.onclick = e => { e.preventDefault(); poner(b.dataset.quitar, ""); guardar(true); pintar(); });
  $$("[data-borra]").forEach(b => b.onclick = () => { if(!confirm("¿Borrar este producto del catálogo?")) return; C.productos.splice(+b.dataset.borra, 1); guardar(true); pintar(); });
  $$("[data-sube]").forEach(b => b.onclick = () => { const i = +b.dataset.sube; [C.productos[i - 1], C.productos[i]] = [C.productos[i], C.productos[i - 1]]; guardar(true); pintar(); });
  $$("[data-baja]").forEach(b => b.onclick = () => { const i = +b.dataset.baja; [C.productos[i + 1], C.productos[i]] = [C.productos[i], C.productos[i + 1]]; guardar(true); pintar(); });
  $("#mas").onclick = () => { C.productos.push({id: "", articulo: "", nombre: "", talles: "", colores: "", precio: "", figus: ["", "", ""], grupal: "", estilo: (C.productos[C.productos.length - 1] || {}).estilo || "figuritas"}); guardar(true); pintar(); window.scrollTo(0, document.body.scrollHeight); };
  if($("#pub")) $("#pub").onclick = async () => { if(!confirm("Publicar crea un link que cualquiera con el link puede abrir sin iniciar sesión. ¿Publicar?")) return; C = (await post(`/${C.id}/publicar`, {on: true})).catalogo; pintar(); };
  if($("#despub")) $("#despub").onclick = async () => { if(!confirm("El link deja de funcionar. ¿Despublicar?")) return; C = (await post(`/${C.id}/publicar`, {on: false})).catalogo; pintar(); };
  if($("#copiar")) $("#copiar").onclick = async () => { try{ await navigator.clipboard.writeText(link); $("#est").innerHTML = '<span class="bien">✓ link copiado</span>'; }catch(e){ prompt("Copiá el link:", link); } };
  $("#otros").onclick = () => { history.replaceState(null, "", PREF); lista(); };
}
async function lista(){
  const d = await api("/lista");
  $("#app").innerHTML = `<h1>📖 Catálogo</h1><p class="hint">El catálogo digital para el celular, que se hojea como un libro: portada, y por cada producto una página con sus fotos, el artículo y los talles (en el estilo que elijas: figuritas, editorial, trío o página entera) y la foto grupal a la derecha. Todas las hojas en 4:5.</p>
    <div class="card"><div class="fila"><input id="nNom" placeholder="Nombre del catálogo nuevo (ej: Verano 2027)" style="flex:1;min-width:200px"><button class="go" id="crear">＋ Crear catálogo</button></div></div>
    <div class="card"><h2>Mis catálogos</h2>${(d.catalogos || []).map(c => `<div class="fila" style="padding:7px 0;border-top:1px solid var(--line)"><a href="${PREF}?id=${c.id}" style="flex:1">📖 ${esc(c.nombre)}</a>
      <span class="hint">${c.productos} productos${c.publicado ? " · 🌐 publicado" : ""}</span><button class="sm" data-del="${c.id}">🗑</button></div>`).join("") || '<p class="hint">Todavía no armaste ninguno.</p>'}</div>`;
  $("#crear").onclick = async () => { const r = await post("/nuevo", {nombre: $("#nNom").value}); location.href = `${PREF}?id=${r.catalogo.id}`; };
  $$("[data-del]").forEach(b => b.onclick = async () => { if(!confirm("¿Borrar este catálogo y sus fotos? No se puede deshacer.")) return; await api("/" + b.dataset.del, {method: "DELETE"}); lista(); });
}
(async () => { const id = new URLSearchParams(location.search).get("id");
  try{ if(id){ C = (await api("/" + id)).catalogo; pintar(); } else await lista(); }catch(e){ $("#app").innerHTML = `<p class="mal">${esc(e.message)}</p><p><a href="${PREF}">Mis catálogos</a></p>`; } })();
</script></body></html>"""


# EL VISOR: el libro. Una página por vez con el celular parado; abierto de a dos acostado o en la compu.
VISOR = r"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>%%TITULO%%</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap" rel="stylesheet">
<style>
:root{--papel:#F6F1E9;--papel2:#EDE5DA;--tinta:#1c1917;--suave:#8a7f74;--rosa:#C9A59A;--fondo:#211d1b;--serif:"Cormorant Garamond",Georgia,serif;--sans:Montserrat,system-ui,sans-serif}
*{box-sizing:border-box} html,body{margin:0;height:100%;background:var(--fondo);overflow:hidden;font-family:var(--sans);font-weight:400;color:var(--tinta);-webkit-user-select:none;user-select:none;touch-action:pan-y}
#mesa{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;perspective:2200px}
#libro{position:relative;display:flex;filter:drop-shadow(0 18px 40px rgba(0,0,0,.45))}
.cara{position:relative;width:var(--w);height:var(--h);overflow:hidden;background:var(--papel)}
.vacia{background:transparent}
.hoja{position:absolute;top:0;width:var(--w);height:var(--h);transform-style:preserve-3d;transition:transform .75s cubic-bezier(.3,.1,.2,1);z-index:5}
.hoja > .cara{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.hoja > .dorso{transform:rotateY(180deg)}
.pg{position:absolute;inset:0;display:flex;flex-direction:column}
.portada{background:#1d1716 center/cover no-repeat;color:#fff;justify-content:flex-end;text-align:center}
.portada.contx::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 40%,rgba(0,0,0,.58))}
.portada.oscuro{color:var(--tinta)} .portada.oscuro::after{display:none}
.portada .tx{position:relative;z-index:1;padding:calc(var(--w)*.08);padding-bottom:calc(var(--w)*.12)}
.portada h1{font-family:var(--sans);font-weight:300;text-transform:uppercase;letter-spacing:.32em;margin:0 -.32em calc(var(--w)*.035) 0;font-size:calc(var(--w)*.082);line-height:1.2}
.portada p{display:flex;align-items:center;justify-content:center;gap:calc(var(--w)*.035);font-size:calc(var(--w)*.03);font-weight:400;letter-spacing:.3em;text-transform:uppercase;margin:0;line-height:1.6}
.portada p::before,.portada p::after{content:"";flex:1;max-width:calc(var(--w)*.12);height:1px;background:currentColor;opacity:.8}
.figus{padding:calc(var(--w)*.06) calc(var(--w)*.07) calc(var(--w)*.07);background:var(--pp,var(--papel));color:var(--tinta);--raya:rgba(28,25,23,.3);--suave:rgba(28,25,23,.62)}
.figus.osc{--tinta:#fff;--suave:rgba(255,255,255,.74);--raya:rgba(255,255,255,.4)} .e-plena.figus{--tinta:#1c1917;--suave:#8a7f74;--raya:rgba(28,25,23,.25)}
/* grano fuerte de película sobre el PAPEL (las fotos van arriba, limpias) */
.figus:not(.e-plena)::before,.fin::before{content:"";position:absolute;inset:0;pointer-events:none;opacity:var(--go,.42);mix-blend-mode:overlay;background-image:var(--grano);background-size:var(--gs) var(--gs)}
.figus:not(.e-plena) > *,.fin > *{position:relative;z-index:1}
/* ACOMODO LIBRE: cada cosa donde ella la dejó (posición y ancho en % de la página) */
.figus.libre{padding:0} .figus.libre > .el{position:absolute;touch-action:none}
.libre .fig{aspect-ratio:4/5} .libre .fig.marco{border:calc(var(--pw)*.014) solid #fff;box-shadow:0 calc(var(--pw)*.01) calc(var(--pw)*.035) rgba(40,30,25,.24)}
.libre .fig.marco::before{content:"";position:absolute;left:50%;top:calc(var(--pw)*-.03);width:34%;height:calc(var(--pw)*.04);transform:translateX(-50%) rotate(-3deg);background:rgba(201,180,160,.6)}
.editando .el{outline:1px dashed rgba(255,255,255,.75);outline-offset:2px;cursor:move} .editando .el.sel{outline:2px solid #e9c58b}
.el .h{display:none;position:absolute;right:-13px;bottom:-13px;width:26px;height:26px;border-radius:50%;background:#e9c58b;border:2px solid #fff;cursor:nwse-resize;z-index:5;touch-action:none}
.editando .el.sel .h{display:block}
#edbar{position:fixed;left:0;right:0;bottom:max(6px,env(safe-area-inset-bottom));display:none;justify-content:center;gap:6px;flex-wrap:wrap;z-index:30;padding:0 6px}
#edbar button{background:rgba(30,26,24,.92);color:#fff;border:1px solid rgba(255,255,255,.25);border-radius:10px;padding:8px 11px;font:500 13px var(--sans);cursor:pointer}
#edbar button.ok{background:#e9c58b;color:#1c1917;border:0} #edbar button:disabled{opacity:.35}
#edfondo{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(max(6px,env(safe-area-inset-bottom)) + 96px);display:none;gap:10px;align-items:center;flex-wrap:wrap;justify-content:center;z-index:31;background:rgba(30,26,24,.96);border:1px solid rgba(255,255,255,.25);border-radius:12px;padding:10px 12px;color:#fff;font:500 13px var(--sans);max-width:94vw}
#edfondo input[type=color]{width:44px;height:34px;padding:0;border:1px solid rgba(255,255,255,.4);border-radius:8px;background:none}
#edfondo input[type=range]{width:130px} #edfondo button{background:rgba(255,255,255,.14);color:#fff;border:0;border-radius:8px;padding:7px 10px;font:inherit;cursor:pointer}
#edfondo .mu{display:flex;gap:5px} #edfondo .mu i{width:26px;height:26px;border-radius:50%;border:1px solid rgba(255,255,255,.5);cursor:pointer;display:block}
#edtip{position:fixed;top:10px;left:0;right:0;text-align:center;color:#e8d9d2;font-size:12.5px;z-index:30;display:none;pointer-events:none;padding:0 90px}
#acomodar,#pdf{width:auto!important;padding:0 11px;font-size:13px!important;white-space:nowrap} #pos{white-space:nowrap}
/* ⬇ PDF: todas las hojas una debajo de la otra, cada una en su página de 4:5, y el navegador las guarda como PDF */
@page{size:200mm 250mm;margin:0}
body.pdf{overflow:visible;height:auto;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body.pdf *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body.pdf #mesa{position:static;display:block;perspective:none} body.pdf #libro{display:block;filter:none}
body.pdf #ui,body.pdf #volver{display:none!important}
.hojapdf{width:var(--w);height:var(--h);margin:0 auto 14px;break-after:page;page-break-after:always;break-inside:avoid;overflow:hidden}
#pdfbar{display:none;position:sticky;top:0;z-index:40;background:#1c1917;color:#fff;font:400 14px var(--sans);padding:10px 14px;gap:12px;align-items:center;justify-content:center;flex-wrap:wrap;text-align:center}
#pdfbar button{background:#e9c58b;color:#1c1917;border:0;border-radius:9px;padding:8px 14px;font:500 14px var(--sans);cursor:pointer}
body.pdf #pdfbar{display:flex}
@media print{ .hojapdf{margin:0} #pdfbar{display:none!important} html,body{background:#fff!important} }
.figus .art{font-size:calc(var(--w)*.026);font-weight:500;letter-spacing:.3em;text-transform:uppercase;color:var(--suave)}
.figus h2{font-family:var(--serif);font-weight:500;font-size:calc(var(--w)*.058);line-height:1.08;letter-spacing:.005em;margin:calc(var(--w)*.008) 0 0;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.figus h2.largo{font-size:calc(var(--w)*.046)} .figus .sub{font-size:calc(var(--w)*.024);letter-spacing:.08em;color:var(--suave);margin-top:calc(var(--w)*.008);line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.pila{position:relative;flex:1;min-height:0;margin:calc(var(--w)*.035) 0}
.fig{background:#fff center/cover no-repeat}
/* figuritas: pegadas con cinta, inclinadas */
.e-figuritas .pila{margin:calc(var(--w)*.025) calc(var(--w)*-.04) calc(var(--w)*.03)}
.e-figuritas .fig{position:absolute;height:76%;aspect-ratio:4/5;border:calc(var(--w)*.014) solid #fff;box-shadow:0 calc(var(--w)*.01) calc(var(--w)*.035) rgba(40,30,25,.24)}
.e-figuritas .fig::before{content:"";position:absolute;left:50%;top:calc(var(--w)*-.03);width:34%;height:calc(var(--w)*.04);transform:translateX(-50%) rotate(-3deg);background:rgba(201,180,160,.6)}
.e-figuritas .fig.a{left:0;top:0;transform:rotate(-4deg)} .e-figuritas .fig.b{right:0;top:7%;transform:rotate(3.5deg);z-index:2} .e-figuritas .fig.c{left:24%;bottom:0;transform:rotate(-1.5deg);z-index:3}
/* hoja 9:16: es más alta, las figuritas se miden por el ancho y bajan en zigzag */
.f916 .e-figuritas .fig{height:auto;width:52%} .f916 .e-figuritas .fig.a{left:1%;top:0} .f916 .e-figuritas .fig.b{right:1%;top:27%} .f916 .e-figuritas .fig.c{left:3%;bottom:0}
.f916 .e-figuritas .fig.d1,.f916 .e-figuritas .fig.d2{height:auto;width:62%} .f916 .e-figuritas .fig.sola{height:auto;width:88%;top:8%}
/* una foto 4:5 en una hoja 9:16: entera a lo ancho, y arriba y abajo se continúa con la misma foto desenfocada */
.conmarco{background:#1d1716;overflow:hidden} .conmarco .gbg{position:absolute;inset:-10%;background:center/cover no-repeat;filter:blur(calc(var(--pw)*.07))}
.conmarco .gfoto,.figus.gpapel > .gfoto{position:absolute;left:0;top:50%;width:100%;transform:translateY(-50%);display:block}
.figus.gpapel{padding:0}
.e-figuritas .fig.sola{left:50%;top:2%;height:94%;transform:translateX(-50%) rotate(-2deg)} .e-figuritas .fig.d1{left:1%;top:0;height:84%} .e-figuritas .fig.d2{right:1%;bottom:0;height:84%;top:auto}
/* editorial: una grande y dos chicas, todo a escuadra */
.e-editorial .pila{display:grid;grid-template-columns:1.62fr 1fr;grid-template-rows:1fr 1fr;gap:calc(var(--w)*.022)}
.e-editorial .fig:first-child{grid-row:1/3} .e-editorial .pila.n1{grid-template-columns:1fr} .e-editorial .pila.n2 .fig{grid-row:1/3} .e-editorial .pila.n2{grid-template-columns:1fr 1fr}
/* trío: tres en fila con aire */
.e-trio .pila{display:flex;align-items:center;justify-content:center;gap:calc(var(--w)*.022)}
.e-trio .fig{flex:1;aspect-ratio:4/5;max-height:100%} .e-trio .pila.n1 .fig{flex:0 0 62%}
/* plena: la foto a página entera, los datos sobre una banda de papel abajo */
.e-plena{padding:0;background:#1d1716 center/cover no-repeat;justify-content:flex-end}
.e-plena .banda{background:var(--papel);margin:calc(var(--w)*.05);padding:calc(var(--w)*.045) calc(var(--w)*.05)}
.e-plena h2{font-size:calc(var(--w)*.052)} .e-plena .datos{border:0;padding-top:calc(var(--w)*.02)}
.datos{border-top:1px solid var(--raya);padding-top:calc(var(--w)*.03);display:flex;justify-content:space-between;align-items:flex-end;gap:calc(var(--w)*.03)}
.datos .lbl{font-size:calc(var(--w)*.022);font-weight:500;letter-spacing:.3em;text-transform:uppercase;color:var(--suave)}
.chips{display:flex;flex-wrap:wrap;gap:calc(var(--w)*.012);margin-top:calc(var(--w)*.014)}
.chip{border:1px solid currentColor;padding:calc(var(--w)*.008) calc(var(--w)*.022);font-size:calc(var(--w)*.026);font-weight:500;letter-spacing:.12em;text-transform:uppercase}
.linea{font-size:calc(var(--w)*.026);letter-spacing:.06em;margin-top:calc(var(--w)*.018);color:var(--suave)}
.precio{font-family:var(--serif);font-weight:500;font-size:calc(var(--w)*.074);line-height:1;white-space:nowrap}
.grupal{background:#1d1716 center/cover no-repeat} .grupal .pie{position:absolute;left:0;right:0;bottom:0;padding:calc(var(--w)*.05);color:#fff;font-size:calc(var(--w)*.024);font-weight:500;letter-spacing:.3em;text-transform:uppercase;background:linear-gradient(transparent,rgba(0,0,0,.45))}
.fin{align-items:center;justify-content:center;text-align:center;padding:calc(var(--w)*.1);background:var(--papel)} .fin.osc{color:#fff}
.fin h2{font-family:var(--sans);font-weight:300;text-transform:uppercase;letter-spacing:.32em;margin:0 -.32em calc(var(--w)*.05) 0;font-size:calc(var(--w)*.07)} .fin p{font-size:calc(var(--w)*.03);letter-spacing:.14em;margin:0;line-height:1.7}
.num{position:absolute;bottom:calc(var(--w)*.02);font-size:calc(var(--w)*.02);letter-spacing:.2em;color:var(--suave)} .num.i{left:calc(var(--w)*.04)} .num.d{right:calc(var(--w)*.04)}
.lomo::after{content:"";position:absolute;top:0;bottom:0;width:7%;pointer-events:none}
.lomo.izq::after{right:0;background:linear-gradient(90deg,transparent,rgba(0,0,0,.16))} .lomo.der::after{left:0;background:linear-gradient(270deg,transparent,rgba(0,0,0,.16))}
#ui{position:fixed;left:0;right:0;bottom:max(8px,env(safe-area-inset-bottom));display:flex;justify-content:center;gap:8px;align-items:center;color:#e8d9d2;font-size:13px;z-index:20}
#ui button{background:rgba(255,255,255,.12);color:#fff;border:0;border-radius:99px;width:38px;height:38px;font-size:18px;cursor:pointer} #ui button:disabled{opacity:.25}
#volver{color:#e8d9d2;font-size:13px;text-decoration:none;background:rgba(255,255,255,.12);padding:0 12px;height:38px;line-height:38px;border-radius:99px;white-space:nowrap}
#msg{color:#e8d9d2;text-align:center;padding:30px}
</style></head><body>
<div id="pdfbar"><span id="pdfmsg">Preparando las hojas…</span><button id="pdfgo" style="display:none">⬇ Guardar como PDF</button></div>
<div id="mesa"><div id="libro"><div id="msg">Abriendo el catálogo…</div></div></div>
<div id="ui" style="display:none"><a id="volver" href="%%VOLVER%%" style="display:none">◀ Editar</a><button id="ant" aria-label="Página anterior">‹</button><span id="pos"></span><button id="sig" aria-label="Página siguiente">›</button><button id="pdf">⬇ PDF</button><button id="acomodar" style="display:none">✏️ Acomodar</button></div>
<div id="edtip">Arrastrá para mover · el punto dorado cambia el tamaño · tocá algo y usá los botones</div>
<div id="edfondo"><label>Color <input type="color" id="fCol"></label>
  <span class="mu" id="fMu"></span><button id="fAuto">Como las fotos</button>
  <button id="fSubir">📷 Subir mi fondo</button><input type="file" id="fFile" accept="image/*" style="display:none">
  <label>Grano <input type="range" id="fGr" min="0" max="100" step="1"></label></div>
<div id="edbar"><button data-ed="menos">A −</button><button data-ed="mas">A +</button><button data-ed="gi">⟲</button><button data-ed="gd">⟳</button><button data-ed="frente">Al frente</button><button data-ed="fondo">🎨 Fondo</button><button data-ed="reset">Deshacer acomodo</button><button data-ed="ok" class="ok">✓ Listo</button></div>
<script>
const DATA = "%%DATA%%", IMG = "%%IMG%%", VOLVER = "%%VOLVER%%";
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const bg = iid => iid ? `style="background-image:url('${IMG}${iid}.jpg')"` : "";
let C = null, P = [], VISTAS = [], V = 0, DOBLE = false, GIRANDO = false, ED = null, SEL = null, FMT = "4:5", RAZON = 1.25;
// Una foto a página entera. En 4:5 llena la hoja; en 9:16 va entera a lo ancho sobre su propia versión desenfocada.
const entera = iid => !iid ? "" : FMT === "4:5" ? "" : `<div class="gbg" style="background-image:url('${IMG}${iid}.jpg')"></div><img class="gfoto" src="${IMG}${iid}.jpg" alt="">`;
// Un acomodo hecho en otro formato de hoja se convierte: el título queda pegado arriba, los talles abajo y las fotos centradas.
function convertirLay(L){ const de = L.fmt || "4:5"; if(de === FMT) return; const a = de === "4:5" ? 1.25 : 16 / 9, b = RAZON;
  for(const k of Object.keys(L)){ const e = L[k]; if(!e || typeof e !== "object" || k === "bg") continue;
    e.y = k === "cab" ? e.y * a / b : k === "dat" ? 1 - (1 - e.y) * a / b : (e.y * a + (b - a) / 2) / b; }
  L.fmt = FMT; }
// EL GRANO del papel se dibuja acá, punto por punto, para que tenga el MISMO tamaño en cualquier pantalla (con un
// filtro del navegador salía fino en un celular y grueso como granito en una tablet).
(() => { try{ const N = 256, c = document.createElement("canvas"); c.width = c.height = N; const x = c.getContext("2d"), d = x.createImageData(N, N);
    for(let i = 0; i < N * N; i++){ const v = Math.max(0, Math.min(255, 128 + (Math.random() + Math.random() + Math.random() - 1.5) * 165)); d.data[i * 4] = d.data[i * 4 + 1] = d.data[i * 4 + 2] = v; d.data[i * 4 + 3] = 255; }
    x.putImageData(d, 0, 0); const dpr = window.devicePixelRatio || 1, punto = Math.max(1, dpr / 1.6);
    document.documentElement.style.setProperty("--grano", `url(${c.toDataURL()})`); document.documentElement.style.setProperty("--gs", (N * punto / dpr) + "px");
    if(dpr < 1.5) document.documentElement.style.setProperty("--go", ".26");   // en pantallas de baja resolución el punto es grande: más suave
  }catch(e){} })();
function paginas(){
  const pt = C.portada, hayTx = !!(pt.titulo || pt.leyenda);
  const out = [`<div class="pg portada ${FMT === "4:5" ? "" : "conmarco"} ${hayTx ? "contx" : ""} ${pt.tono === "oscuro" ? "oscuro" : ""}" ${FMT === "4:5" ? bg(pt.img) : ""}>${entera(pt.img)}${hayTx ? `<div class="tx">${pt.titulo ? `<h1>${esc(pt.titulo)}</h1>` : ""}${pt.leyenda ? `<p><span>${esc(pt.leyenda)}</span></p>` : ""}</div>` : ""}</div>`];
  const gImg = C.fondo_img ? `background-image:url('${IMG}${C.fondo_img}.jpg');background-size:cover;background-position:center;` : "";
  C.productos.forEach((p, k) => { const antes = out.length;
    const fs = (p.figus || []).filter(Boolean), est = ["figuritas", "editorial", "trio", "plena"].includes(p.estilo) ? p.estilo : "figuritas";
    const cls = fs.length === 1 ? ["sola"] : fs.length === 2 ? ["a d1", "b d2"] : ["a", "b", "c"];
    const talles = String(p.talles || "").split(/[,·\/|;]+|\s{2,}/).map(x => x.trim()).filter(Boolean);
    // El nombre largo se parte en la primera coma: adelante el nombre, y el resto como una línea chica de detalle.
    const nom = String(p.nombre || "").trim(), ic = nom.indexOf(","), tit = ic > 3 ? nom.slice(0, ic).trim() : nom, sub = ic > 3 ? nom.slice(ic + 1).trim() : "";
    const cabIn = `<div class="art">${p.articulo ? "Art. " + esc(p.articulo) : ""}</div><h2 class="${tit.length > 30 ? "largo" : ""}">${esc(tit)}</h2>${sub ? `<div class="sub">${esc(sub.charAt(0).toUpperCase() + sub.slice(1))}</div>` : ""}`;
    const cab = `<div class="cab">${cabIn}</div>`;
    const datos = `<div class="datos"><div>${talles.length ? `<div class="lbl">Talles</div><div class="chips">${talles.map(t => `<span class="chip">${esc(t)}</span>`).join("")}</div>` : ""}
        ${p.colores ? `<div class="linea">${esc(p.colores)}</div>` : ""}</div>${p.precio ? `<div class="precio">${esc(p.precio)}</div>` : ""}</div>`;
    if(est === "plena") out.push(`<div class="pg figus e-plena" ${bg(fs[0])}><div class="banda">${cab}${datos}</div></div>`);
    else if(p.lay){
      // ACOMODADA A MANO: cada cosa en su lugar, su tamaño y su giro
      const L = p.lay, pos = e => `left:${e.x * 100}%;top:${e.y * 100}%;width:${e.w * 100}%;z-index:${e.z || 1};`;
      const tx = (kk, cls, inner, def) => { const e = L[kk] || (L[kk] = def); return `<div class="el ${cls}" data-el="${kk}" style="${pos(e)}--w:calc(var(--pw)*${e.s || 1})">${inner}<i class="h"></i></div>`; };
      const fb = fondoDe(p);
      out.push(`<div class="pg figus libre ${fb.osc ? "osc" : ""}" data-k="${k}" style="${fb.c ? `--pp:${fb.c};` : ""}${fb.g != null ? `--go:${fb.g};` : ""}${fb.img ? `background-image:url('${IMG}${fb.img}.jpg');background-size:cover;background-position:center;` : ""}">`
        + tx("cab", "cab", cabIn, {x: .07, y: .05, w: .86, s: 1, z: 1})
        + fs.map((f, i) => { const e = L["f" + i] || (L["f" + i] = {x: .08 + .22 * i, y: .28, w: .4, r: 0, z: 2 + i});
            return `<div class="el fig ${est === "figuritas" ? "marco" : ""}" data-el="f${i}" style="${pos(e)}transform:rotate(${e.r || 0}deg);background-image:url('${IMG}${f}.jpg')"><i class="h"></i></div>`; }).join("")
        + tx("dat", "datos", datos.replace(/^<div class="datos">/, "").replace(/<\/div>$/, ""), {x: .07, y: .82, w: .86, s: 1, z: 1}) + `</div>`);
    }
    else { const fb = fondoDe(p); out.push(`<div class="pg figus e-${est} ${fb.osc ? "osc" : ""}" data-k="${k}" style="${fb.c ? `--pp:${fb.c};` : ""}${fb.img ? `background-image:url('${IMG}${fb.img}.jpg');background-size:cover;background-position:center;` : ""}">${cab}<div class="pila n${fs.length}">${fs.map((f, i) => `<div class="fig ${est === "figuritas" ? cls[i] : ""}" ${bg(f)}></div>`).join("")}</div>${datos}</div>`); }
    const fg = fondoDe(p), gr = FMT === "4:5" ? `<div class="pg grupal" ${bg(p.grupal)}></div>`
      : `<div class="pg figus gpapel ${fg.osc ? "osc" : ""}" style="${fg.c ? `--pp:${fg.c};` : ""}${fg.g != null ? `--go:${fg.g};` : ""}${fg.img ? `background-image:url('${IMG}${fg.img}.jpg');background-size:cover;background-position:center;` : ""}">${p.grupal ? `<img class="gfoto" src="${IMG}${p.grupal}.jpg" alt="">` : ""}</div>`;   // la grupal va limpia: el artículo ya está en la página de al lado
    // INTERCALADA: en un producto la grupal va después (a la derecha) y en el siguiente antes (a la izquierda)
    if(C.intercalar !== false && k % 2 === 1) out.splice(antes, 0, gr); else out.push(gr);
  });
  out.push(`<div class="pg fin ${C.fondo_img && C.fondo_osc ? "osc" : ""}" style="${gImg}"><h2>${esc(C.portada.titulo || C.nombre)}</h2><p>${esc(C.contacto || "")}</p></div>`);
  return out;
}
// EL PAPEL DE CADA PÁGINA = EL FONDO DE SUS FOTOS. Se mide en los bordes de la primera foto del producto (ahí está
// el fondo, no ella) y se toma la mediana, así la sombra o un brazo que toque el borde no lo corren.
function colorDeFondo(iid){ return new Promise(ok => { const im = new Image(); im.onerror = () => ok(null);
  im.onload = () => { try{ const W = 40, H = 50, c = document.createElement("canvas"); c.width = W; c.height = H; const x = c.getContext("2d", {willReadFrequently: true});
      x.drawImage(im, 0, 0, W, H); const d = x.getImageData(0, 0, W, H).data, m = [[], [], []];
      for(let y = 0; y < H * .65; y++) for(const X of [0, 1, 2, W - 3, W - 2, W - 1]){ const k = (y * W + X) * 4; m[0].push(d[k]); m[1].push(d[k + 1]); m[2].push(d[k + 2]); }
      for(let X = 3; X < W - 3; X++) for(const y of [0, 1]){ const k = (y * W + X) * 4; m[0].push(d[k]); m[1].push(d[k + 1]); m[2].push(d[k + 2]); }
      ok(m.map(a => a.sort((p, q) => p - q)[a.length >> 1])); }catch(e){ ok(null); } };
  im.src = IMG + iid + ".jpg"; }); }
const hexRGB = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const PDF = /[?&]pdf=1/.test(location.search);
// ⬇ PDF: se arman todas las hojas a tamaño de página (200 × 250 mm, 4:5), se espera a que carguen las fotos y la
// letra, y se abre "Imprimir" del navegador, que es donde se elige "Guardar como PDF". Sale tal cual se ve.
async function armarPDF(){
  const R = document.documentElement; R.style.height = "auto"; R.style.overflow = "visible"; document.body.classList.add("pdf");
  const mm = FMT === "4:5" ? [200, 250] : [180, 320]; document.head.insertAdjacentHTML("beforeend", `<style>@page{size:${mm[0]}mm ${mm[1]}mm;margin:0}</style>`);
  ["--w", "--pw"].forEach(k => R.style.setProperty(k, mm[0] + "mm")); R.style.setProperty("--h", mm[1] + "mm");
  DOBLE = false; await papeles(); P = paginas();
  document.getElementById("libro").innerHTML = P.map((_, i) => `<div class="hojapdf">${cara(i, "der")}</div>`).join("");
  const fotos = [C.portada.img, C.fondo_img].concat(...C.productos.map(p => [...(p.figus || []), p.grupal, ((p.lay || {}).bg || {}).img])).filter(Boolean);
  await Promise.all(fotos.map(f => new Promise(ok => { const im = new Image(); im.onload = im.onerror = ok; im.src = IMG + f + ".jpg"; })));
  try{ await document.fonts.ready; }catch(e){}
  document.getElementById("pdfmsg").textContent = `${P.length} hojas listas. En la ventana que se abre elegí «Guardar como PDF» (sin márgenes).`;
  const go = document.getElementById("pdfgo"); go.style.display = ""; go.onclick = () => window.print();
  setTimeout(() => window.print(), 400);
}
async function papeles(){
  const f = C.fondo || "auto"; if(f === "papel") return;
  for(const p of C.productos){ const rgb = /^#/.test(f) ? hexRGB(f) : await colorDeFondo((p.figus || []).filter(Boolean)[0] || p.grupal || "");
    if(!rgb) continue; p._bg = `rgb(${rgb.join(",")})`; p._osc = (0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]) < 140; }
  if(PDF) return;
  P = paginas(); pintar();
}
function medir(){
  const vw = innerWidth, vh = innerHeight; DOBLE = vw / vh > 1.05;
  const h = Math.min(vh * (DOBLE ? .9 : (FMT === "4:5" ? .92 : 1)), (DOBLE ? vw * .48 : vw) * RAZON), w = h / RAZON;
  document.getElementById("mesa").style.alignItems = (!DOBLE && FMT !== "4:5") ? "flex-start" : "center";   // de a una, la hoja va arriba y los botones abajo
  document.documentElement.style.setProperty("--w", w + "px"); document.documentElement.style.setProperty("--pw", w + "px"); document.documentElement.style.setProperty("--h", h + "px");
  // las vistas: de a una página, o el libro abierto (portada sola a la derecha, y el final solo a la izquierda)
  const actual = VISTAS[V] ? (VISTAS[V][1] != null ? VISTAS[V][1] : VISTAS[V][0]) : 0;
  VISTAS = [];
  if(DOBLE){ VISTAS.push([null, 0]); for(let i = 1; i < P.length - 1; i += 2) VISTAS.push([i, i + 1 < P.length - 1 ? i + 1 : null]); VISTAS.push([P.length - 1, null]); }
  else P.forEach((_, i) => VISTAS.push([i]));
  V = Math.max(0, VISTAS.findIndex(v => v.includes(actual))); pintar();
}
const cara = (i, lado) => i == null ? `<div class="cara vacia"></div>` : `<div class="cara ${DOBLE ? "lomo " + lado : ""}">${P[i]}<span class="num ${lado === "izq" ? "i" : "d"}">${i ? i : ""}</span></div>`;
function pintar(){
  if(ED) P = paginas();
  const v = VISTAS[V], L = document.getElementById("libro");
  L.innerHTML = DOBLE ? `<div id="cI">${cara(v[0], "izq")}</div><div id="cD">${cara(v[1], "der")}</div>` : `<div id="cD">${cara(v[0], "der")}</div>`;
  document.getElementById("pos").textContent = `${V + 1} / ${VISTAS.length}`;
  document.getElementById("ant").disabled = V === 0; document.getElementById("sig").disabled = V === VISTAS.length - 1;
  if(ED) armarEdicion();
}
// El fondo de una página acomodada: su color propio si se lo eligieron (si no, el de las fotos) y su grano.
const oscuro = rgb => (0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]) < 140;
function fondoDe(p){ const b = (p.lay && p.lay.bg) || p._bgSolo || {}; if(b.img) return {img: b.img, c: "", osc: !!b.osc, g: b.g != null ? b.g : null}; if(b.c) return {c: b.c, osc: oscuro(hexRGB(b.c)), g: b.g != null ? b.g : null};
  if(C.fondo_img) return {img: C.fondo_img, c: "", osc: !!C.fondo_osc, g: b.g != null ? b.g : null};      // el fondo de todo el catálogo
  return {c: p._bg || "", osc: !!p._osc, g: b.g != null ? b.g : null}; }
function pintarFondo(){ if(!ED) return; const p = C.productos[ED.k], pg = document.querySelector(`#libro .pg[data-k="${ED.k}"]`), f = fondoDe(p); if(!pg) return;
  if(f.c) pg.style.setProperty("--pp", f.c); else pg.style.removeProperty("--pp"); pg.classList.toggle("osc", f.osc);
  if(f.g != null) pg.style.setProperty("--go", f.g); else pg.style.removeProperty("--go");
  pg.style.backgroundImage = f.img ? `url('${IMG}${f.img}.jpg')` : ""; pg.style.backgroundSize = f.img ? "cover" : ""; pg.style.backgroundPosition = f.img ? "center" : ""; }
// Una imagen propia de fondo: se achica acá, se mide si es clara u oscura (para el color de las letras) y se sube.
function prepararFondo(file){ return new Promise((ok, mal) => { const im = new Image(), u = URL.createObjectURL(file);
  im.onload = () => { const k = Math.min(1, 1800 / Math.max(im.width, im.height)), c = document.createElement("canvas"); c.width = Math.round(im.width * k); c.height = Math.round(im.height * k);
    c.getContext("2d").drawImage(im, 0, 0, c.width, c.height); URL.revokeObjectURL(u);
    const m = document.createElement("canvas"); m.width = m.height = 24; const x = m.getContext("2d"); x.drawImage(c, 0, 0, 24, 24); const d = x.getImageData(0, 0, 24, 24).data; let t = [0, 0, 0];
    for(let q = 0; q < d.length; q += 4){ t[0] += d[q]; t[1] += d[q + 1]; t[2] += d[q + 2]; }
    ok({img: c.toDataURL("image/jpeg", 0.9), osc: oscuro(t.map(n => n / 576))}); };
  im.onerror = () => mal(new Error("No pude leer esa imagen.")); im.src = u; }); }
function abrirFondo(on){ const w = document.getElementById("edfondo"); w.style.display = on ? "flex" : "none"; if(!on || !ED) return;
  const p = C.productos[ED.k], b = (p.lay.bg = p.lay.bg || {}), f = fondoDe(p), aHex = c => { const m = /^rgb\((\d+),\s*(\d+),\s*(\d+)\)/.exec(c || ""); return m ? "#" + [1, 2, 3].map(i => (+m[i]).toString(16).padStart(2, "0")).join("") : (/^#/.test(c || "") ? c : "#f6f1e9"); };
  const col = document.getElementById("fCol"), gr = document.getElementById("fGr"); col.value = aHex(f.c); gr.value = Math.round((b.g != null ? b.g : .42) * 100);
  col.oninput = () => { b.c = col.value; delete b.img; delete b.osc; pintarFondo(); }; gr.oninput = () => { b.g = gr.value / 100; pintarFondo(); };
  const sub = document.getElementById("fSubir"), fil = document.getElementById("fFile"); sub.onclick = () => fil.click();
  fil.onchange = async () => { const f0 = fil.files[0]; fil.value = ""; if(!f0) return; sub.disabled = true; sub.textContent = "Subiendo…";
    try{ const pr = await prepararFondo(f0), r = await fetch(DATA + "/img", {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({img: pr.img})}), j = await r.json();
      if(!r.ok) throw new Error(j.detail || "No se pudo subir."); b.img = j.iid; b.osc = pr.osc; delete b.c; pintarFondo(); }
    catch(err){ alert(err.message); } sub.disabled = false; sub.textContent = "📷 Subir mi fondo"; };
  document.getElementById("fAuto").onclick = () => { delete b.c; delete b.img; delete b.osc; pintarFondo(); col.value = aHex(fondoDe(p).c); };
  const mu = document.getElementById("fMu"); mu.innerHTML = ["#f6f1e9", "#e3cfc6", "#c9b8a6", "#9a8f86", "#5b524c", "#1c1917"].map(c => `<i data-c="${c}" style="background:${c}" title="${c}"></i>`).join("");
  mu.onclick = ev => { const c = ev.target.dataset.c; if(!c) return; b.c = c; delete b.img; delete b.osc; col.value = c; pintarFondo(); }; }
// ── ✏️ ACOMODAR A MANO: mover, agrandar, girar y poner adelante el título, los datos y cada foto ──
const GIRO = {a: -4, b: 3.5, c: -1.5, sola: -2};
function prodDeVista(){ for(const i of VISTAS[V]){ const m = i != null && /data-k="(\d+)"/.exec(P[i] || ""); if(m) return +m[1]; } return null; }
function medirLay(k){
  // el punto de partida es lo que se ve: se mide dónde quedó cada cosa en la página armada sola
  const pg = document.querySelector(`#libro .pg[data-k="${k}"]`); if(!pg) return null;
  const W = pg.offsetWidth, H = pg.offsetHeight, L = {}, r4 = n => Math.round(n * 1e4) / 1e4;
  const caja = (el, extra) => { let x = el.offsetLeft, y = el.offsetTop, o = el.offsetParent; while(o && o !== pg){ x += o.offsetLeft; y += o.offsetTop; o = o.offsetParent; }
    return Object.assign({x: r4(x / W), y: r4(y / H), w: r4(el.offsetWidth / W)}, extra); };
  const cab = pg.querySelector(".cab"), dat = pg.querySelector(".datos");
  if(cab) L.cab = caja(cab, {s: 1, z: 1}); if(dat) L.dat = caja(dat, {s: 1, z: 1});
  pg.querySelectorAll(".fig").forEach((f, i) => { const c = [...f.classList].find(x => GIRO[x] != null), e = caja(f, {r: c ? GIRO[c] : 0, z: 2 + i});
    if(f.classList.contains("sola")) e.x = r4(e.x - e.w / 2); L["f" + i] = e; });
  L.fmt = FMT; return L;
}
function armarEdicion(){
  const pg = document.querySelector(`#libro .pg[data-k="${ED.k}"]`); if(!pg) return;
  pg.classList.add("editando"); const L = C.productos[ED.k].lay;
  const poner = (el, e) => { el.style.left = e.x * 100 + "%"; el.style.top = e.y * 100 + "%"; el.style.width = e.w * 100 + "%"; el.style.zIndex = e.z || 1;
    if(el.classList.contains("fig")) el.style.transform = `rotate(${e.r || 0}deg)`; else el.style.setProperty("--w", `calc(var(--pw)*${e.s || 1})`); };
  ED.poner = () => pg.querySelectorAll(".el").forEach(el => { poner(el, L[el.dataset.el]); el.classList.toggle("sel", el.dataset.el === SEL); });
  pg.querySelectorAll(".el").forEach(el => {
    let ini = null;
    el.onpointerdown = ev => { ev.stopPropagation(); ev.preventDefault(); SEL = el.dataset.el; const e = L[SEL];
      ini = {px: ev.clientX, py: ev.clientY, x: e.x, y: e.y, w: e.w, tam: ev.target.classList.contains("h")}; el.setPointerCapture(ev.pointerId); ED.poner(); barra(); };
    el.onpointermove = ev => { if(!ini) return; const e = L[SEL], dx = (ev.clientX - ini.px) / pg.offsetWidth, dy = (ev.clientY - ini.py) / pg.offsetHeight;
      if(ini.tam) e.w = Math.max(.1, Math.min(1.4, ini.w + dx)); else { e.x = Math.max(-.4, Math.min(1.1, ini.x + dx)); e.y = Math.max(-.4, Math.min(1.1, ini.y + dy)); }
      poner(el, e); };
    el.onpointerup = el.onpointercancel = ev => { ini = null; ev.stopPropagation(); };
  });
  ED.poner(); barra();
}
function barra(){
  const esFoto = SEL && SEL[0] === "f"; document.querySelectorAll("#edbar [data-ed]").forEach(b => { const a = b.dataset.ed;
    if(a === "fondo") return; b.disabled = (["menos", "mas", "frente"].includes(a) && !SEL) || (["gi", "gd"].includes(a) && !esFoto);
    if(a === "menos") b.textContent = esFoto ? "Foto −" : "Letra −"; if(a === "mas") b.textContent = esFoto ? "Foto +" : "Letra +"; });
}
function modoEdicion(on){
  document.getElementById("edbar").style.display = on ? "flex" : "none"; document.getElementById("edtip").style.display = on ? "block" : "none";
  document.getElementById("ui").style.display = on ? "none" : "flex";
}
async function guardarLay(k, lay){ const r = await fetch(DATA + "/lay", {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({i: k, lay})});
  if(!r.ok) throw new Error((await r.json().catch(() => ({}))).detail || "No se pudo guardar el acomodo."); }
document.getElementById("acomodar").onclick = () => {
  const k = prodDeVista(); if(k == null) return alert("Andá primero a la página de un producto (la de las fotos chicas y los talles).");
  const p = C.productos[k]; if(p.estilo === "plena") return alert("La foto a página entera no se acomoda: elegí otro estilo para este producto en ◀ Editar.");
  if(!p.lay){ const L = medirLay(k); if(!L) return; p.lay = L; }
  ED = {k}; SEL = null; modoEdicion(true); pintar();
};
document.getElementById("edbar").onclick = async ev => {
  const a = (ev.target.closest("[data-ed]") || {dataset: {}}).dataset.ed; if(!a || !ED) return; const p = C.productos[ED.k], L = p.lay, e = SEL && L[SEL], foto = SEL && SEL[0] === "f";
  if(a === "fondo") return abrirFondo(document.getElementById("edfondo").style.display !== "flex");
  if(a === "ok" || a === "reset"){ abrirFondo(false);
    if(p.lay && p.lay.bg && !Object.keys(p.lay.bg).length) delete p.lay.bg;
    if(a === "reset"){ if(!confirm("¿Volver esta página al armado automático?")) return; delete p.lay; }
    const k = ED.k; ED = null; SEL = null; modoEdicion(false); P = paginas(); pintar();
    try{ await guardarLay(k, p.lay || null); }catch(err){ alert(err.message); } return; }
  if(!e) return;
  if(a === "mas" || a === "menos"){ const d = a === "mas" ? 1 : -1; if(foto) e.w = Math.max(.1, Math.min(1.4, e.w + .03 * d)); else e.s = Math.max(.4, Math.min(3, (e.s || 1) + .07 * d)); }
  if(a === "gi") e.r = (e.r || 0) - 1.5; if(a === "gd") e.r = (e.r || 0) + 1.5;
  if(a === "frente") e.z = Math.min(99, Math.max(...Object.keys(L).filter(q => q !== "bg").map(q => L[q].z || 1)) + 1);
  ED.poner();
};
function pasar(d){
  if(ED || GIRANDO || !VISTAS[V + d]) return; GIRANDO = true;
  const L = document.getElementById("libro"), a = VISTAS[V], b = VISTAS[V + d], h = document.createElement("div"); h.className = "hoja";
  const fin = () => { V += d; GIRANDO = false; pintar(); };
  if(!DOBLE){
    // una página: la de arriba gira sobre el borde izquierdo y descubre la que sigue (al volver, al revés)
    h.style.left = "0"; h.style.transformOrigin = "left center";
    if(d > 0){ h.innerHTML = cara(a[0], "der"); document.getElementById("cD").innerHTML = cara(b[0], "der"); L.appendChild(h); requestAnimationFrame(() => requestAnimationFrame(() => h.style.transform = "rotateY(-115deg)")); }
    else { h.innerHTML = cara(b[0], "der"); h.style.transform = "rotateY(-115deg)"; L.appendChild(h); requestAnimationFrame(() => requestAnimationFrame(() => h.style.transform = "rotateY(0deg)")); }
  } else if(d > 0){
    // libro abierto, hacia adelante: la hoja derecha da vuelta sobre el lomo y cae a la izquierda
    h.style.left = "var(--w)"; h.style.transformOrigin = "left center";
    h.innerHTML = cara(a[1], "der") + cara(b[0], "izq").replace('class="cara', 'class="cara dorso');
    document.getElementById("cD").innerHTML = cara(b[1], "der"); L.appendChild(h);
    requestAnimationFrame(() => requestAnimationFrame(() => h.style.transform = "rotateY(-180deg)"));
  } else {
    h.style.left = "0"; h.style.transformOrigin = "right center";
    h.innerHTML = cara(a[0], "izq") + cara(b[1], "der").replace('class="cara', 'class="cara dorso');
    document.getElementById("cI").innerHTML = cara(b[0], "izq"); L.appendChild(h);
    requestAnimationFrame(() => requestAnimationFrame(() => h.style.transform = "rotateY(180deg)"));
  }
  let hecho = false; const una = () => { if(hecho) return; hecho = true; fin(); };
  h.addEventListener("transitionend", una); setTimeout(una, 900);
}
document.getElementById("sig").onclick = () => pasar(1); document.getElementById("ant").onclick = () => pasar(-1);
addEventListener("keydown", e => { if(e.key === "ArrowRight" || e.key === " ") pasar(1); if(e.key === "ArrowLeft") pasar(-1); });
let x0 = null; const mesa = document.getElementById("mesa");
mesa.addEventListener("pointerdown", e => { x0 = e.clientX; });
mesa.addEventListener("pointerup", e => { if(ED){ x0 = null; return; } if(x0 == null) return; const dx = e.clientX - x0; x0 = null;
  if(Math.abs(dx) > 40) pasar(dx < 0 ? 1 : -1); else pasar(e.clientX > innerWidth / 2 ? 1 : -1); });
addEventListener("resize", () => { if(C && !PDF) medir(); });
document.getElementById("pdf").onclick = () => window.open(location.pathname + location.search + (location.search ? "&" : "?") + "pdf=1", "_blank");
(async () => { try{ const r = await fetch(DATA); const j = await r.json(); if(!r.ok) throw new Error(j.detail || "No se pudo abrir.");
    C = j.catalogo; C.portada = C.portada || {}; C.productos = C.productos || [];
    FMT = C.formato === "9:16" ? "9:16" : "4:5"; RAZON = FMT === "4:5" ? 1.25 : 16 / 9; document.body.classList.toggle("f916", FMT !== "4:5");
    // Un acomodo pensado para la hoja 9:16 no entra en la 4:5 (las fotos son más grandes): esa página vuelve al armado
    // automático, conservando su fondo, hasta que se la acomode de nuevo. Al revés (4:5 → 9:16) sí se convierte.
    C.productos.forEach(p => { if(!p.lay) return; if((p.lay.fmt || "4:5") === "9:16" && FMT === "4:5"){ p._bgSolo = p.lay.bg; delete p.lay; } else convertirLay(p.lay); }); document.title = C.portada.titulo || C.nombre || "Catálogo";
    if(PDF) return armarPDF();
    P = paginas(); document.getElementById("ui").style.display = "flex"; if(VOLVER){ document.getElementById("volver").style.display = ""; document.getElementById("acomodar").style.display = ""; } medir(); papeles();
    // las fotos de las páginas que siguen, de a poco, para que al pasar ya estén
    [C.portada.img].concat(...C.productos.map(p => [...(p.figus || []), p.grupal])).filter(Boolean).forEach((f, i) => setTimeout(() => { new Image().src = IMG + f + ".jpg"; }, 150 * i));
  }catch(e){ document.getElementById("msg").textContent = e.message; } })();
</script></body></html>"""
