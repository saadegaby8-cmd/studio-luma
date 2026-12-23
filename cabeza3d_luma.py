# -*- coding: utf-8 -*-
"""
cabeza3d_luma.py — LA CABEZA 3D de un personaje (/cabeza3d?pj=<id>)
===================================================================

1. FOTOS DE REFERENCIA: hasta 5 vistas de la MISMA cabeza (frente, 3/4, los dos perfiles y la nuca),
   con el pelo tirante, sin aros, cara neutra y luz pareja. Se suben, o se hacen con IA desde el
   retrato aprobado. Un modelo 3D copia lo que ve: si el pelo tapa la mandíbula, la inventa.
2. LA CABEZA: Rodin 2.5 (por fal, con la misma clave de los videos) devuelve un .glb con texturas.
   También se puede importar un .glb hecho en otro lado.
3. EL VISOR: girarla, cambiarle la luz, verla sin textura (para juzgar la forma) y al lado de la foto.

El trabajo de fal queda anotado (kv): si Railway se reinicia en el medio, se retoma, no se paga de nuevo.
"""
from __future__ import annotations

import asyncio
import base64
import json
import os
import re
import secrets
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

import httpx
from fastapi import APIRouter, Body, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse, Response

from imagenes_ia import _pfx, budget_record, get_settings, kv, set_current_sub, CURRENT_SUB
from personajes import (FAL_BASE, PJ_DIR, _bind, _cobrar, _compress_ref, _doc, _fal_key, _fal_subir,
                        _guardar_en_drive, _img_part, _k_img, _pricing, _slug, _strip_data_url, _texto, caras_hd,
                        gemini_generate)
from videos_luma import _spawn

VERSION = "1.2.0"
PREF = "/cabeza3d"
API = PREF + "/api"
MODELO = os.getenv("FAL_CABEZA3D_MODEL", "fal-ai/hyper3d/rodin/v2.5")
COSTO = float(os.getenv("CABEZA3D_COSTO", "0.40"))           # US$ por cabeza (fal)
COSTO_4K = float(os.getenv("CABEZA3D_COSTO_4K", "0.80"))     # US$ más por las texturas 4K (HighPack)
ESPERA_MAX = 40 * 60
MAX_GLB = 120 * 1024 * 1024
MAX_KV = 60 * 1024 * 1024        # hasta acá va una copia a Redis (el disco se borra al redeployar)
TROZO = 3 * 1024 * 1024
MAX_VERSIONES = 4
MAX_FOTOS = 12

VISTAS: Dict[str, Any] = {
    "frente": ("De frente", "straight FRONT view: face and shoulders square to the camera, looking into the lens, "
                            "both ears equally visible"),
    "tres_cuartos": ("Tres cuartos", "THREE-QUARTER view: the whole head turned 45 degrees to HER left, eyes looking "
                                     "where the nose points; one ear and the full jawline visible"),
    "perfil_izq": ("Perfil izquierdo", "exact 90-degree SIDE PROFILE showing the LEFT side of her head (her nose points "
                                       "to the LEFT edge of the picture); left ear fully visible, eyes looking ahead"),
    "perfil_der": ("Perfil derecho", "exact 90-degree SIDE PROFILE showing the RIGHT side of her head (her nose points "
                                     "to the RIGHT edge of the picture); right ear fully visible, eyes looking ahead"),
    "nuca": ("Nuca", "exact BACK view: the camera is behind her, only the back of the head, the nape, the low bun and "
                     "the back of both ears are visible, no face"),
}
_PROMPT_REF = (
    "IMAGE 1 is the approved portrait of an adult woman{otras}. Produce a NEW photograph of the SAME person, to be used "
    "as a reference for 3D head reconstruction. Identity must be unmistakably hers: identical skull and face shape, "
    "eyes, eyebrows, nose, lips, chin, jaw, ears, skin tone, moles and marks, hair colour and hairline. Do not "
    "beautify her, do not change her age.\n"
    "VIEW: {vista}. The head is level (no tilt), camera at eye height, 85mm lens, no perspective distortion.\n"
    "FRAMING: the complete head, the neck and the top of the shoulders, centred, with empty margin on every side; "
    "nothing cropped.\n"
    "HAIR: pulled back tight and smooth into a small low bun; the forehead, temples, both ears, jaw and neck are "
    "completely uncovered, no loose strands.\n"
    "FACE: neutral and relaxed, lips closed, eyes open. No earrings, no necklace, no glasses, no make-up look.\n"
    "CLOTHES: plain light grey crew-neck t-shirt.\n"
    "LIGHT AND BACKGROUND: perfectly even, soft, shadowless light from all around (cross-polarised scan look: no shiny "
    "highlights on the skin), seamless plain mid-grey background. Razor-sharp from the nose to the ears, real skin "
    "texture with visible pores, no retouching. One single photograph, one single head: no collage, no text, no "
    "watermark.{correccion}"
)

_PROMPT_FOTO = (
    "Take a REAL PHOTOGRAPH of the adult woman in the reference photos.\n"
    "IMAGE 1 is only a rough 3D mock-up. Take from it ONLY: the camera angle, the head pose, the framing and where the "
    "light comes from ({luz}). Ignore its surface completely: its plastic skin, its embossed freckles, its painted eyes, "
    "its solid hair and its cut-off shoulders are defects of the mock-up and must not appear.\n"
    "{refs} are real photos of HER: her identity comes from them and must be unmistakable — same face shape, eyes and "
    "iris colour, eyebrows, nose, lips, jaw, ears, freckles and moles (flat pigment in the skin, never bumps or holes), "
    "hair colour. Do not beautify her, do not change her age.\n"
    "LOOK: an actual portrait shot on a full-frame camera with an 85mm lens at f/2.8, focus on the near eye, gentle "
    "falloff towards the ears. Living skin: light scattering softly under it, fine pores, faint vellus hair, slight "
    "natural redness and uneven tone, moist lower eyelid, real catchlights, individual eyelashes and eyebrow hairs, "
    "separate strands and a few flyaway hairs along the hairline. Natural contrast, no HDR, no sharpening halo, no "
    "retouching, no CGI look.\n"
    "{pedido}\nOne single photograph, one person, no text, no watermark."
)
_LUCES = {"pareja": "soft and even, frontal", "ventana": "a large soft window at one side, as in the mock-up",
          "contra": "warm light from behind, soft fill in front"}

router = APIRouter(dependencies=[Depends(_bind)])
_EN_CURSO: set = set()           # (cuenta, personaje) con un trabajo vivo en ESTE proceso


# ── Guardado ─────────────────────────────────────────────────────────────────
def _k(pid: str) -> str:
    return _pfx() + f"cab3d:{pid}"


def _k_ref(pid: str, v: str) -> str:
    return _k(pid) + f":ref:{v}"


def _k_job(pid: str) -> str:
    return _k(pid) + ":job"


def _k_foto3(pid: str, fid: str) -> str:
    return _k(pid) + f":foto:{fid}"


async def _estado(pid: str) -> Dict[str, Any]:
    d = await kv.get(_k(pid))
    d = d if isinstance(d, dict) else {}
    d.setdefault("refs", {})
    d.setdefault("versiones", [])
    d.setdefault("fotos", [])
    return d


async def _poner(clave: str, valor: Any) -> None:
    if not await kv.set(clave, valor):
        raise HTTPException(500, f"No se pudo guardar ({kv.backend}). {kv.last_error or ''}"[:300])


def _dir(pid: str) -> Path:
    if not re.fullmatch(r"[0-9a-zA-Z_-]{3,60}", pid):
        raise HTTPException(400, "Personaje inválido.")
    d = PJ_DIR.parent / "cabeza3d" / (_pfx().replace(":", "-").strip("-") or "x") / pid
    d.mkdir(parents=True, exist_ok=True)
    return d


def _es_glb(datos: bytes) -> bool:
    return len(datos) > 20 and datos[:4] == b"glTF"


async def _guardar_glb(pid: str, vid: str, datos: bytes) -> int:
    """Al disco y, en trozos, a Redis. Devuelve cuántos trozos hay en Redis (0 = no hay copia)."""
    (_dir(pid) / f"{vid}.glb").write_bytes(datos)
    if len(datos) > MAX_KV:
        return 0
    n = 0
    for i in range(0, len(datos), TROZO):
        if not await kv.set(f"{_k(pid)}:glb:{vid}:{n}", base64.b64encode(datos[i:i + TROZO]).decode()):
            for j in range(n):
                await kv.delete(f"{_k(pid)}:glb:{vid}:{j}")
            return 0
        n += 1
    return n


async def _leer_glb(pid: str, ver: Dict[str, Any]) -> bytes:
    f = _dir(pid) / f"{ver['id']}.glb"
    if f.exists():
        return f.read_bytes()
    datos = b""
    for i in range(int(ver.get("trozos") or 0)):
        t = await kv.get(f"{_k(pid)}:glb:{ver['id']}:{i}")
        if not t:
            datos = b""
            break
        datos += base64.b64decode(t)
    if not datos and ver.get("url"):
        try:
            async with httpx.AsyncClient(timeout=180, follow_redirects=True) as cli:
                r = await cli.get(ver["url"])
            datos = r.content if r.status_code == 200 else b""
        except httpx.HTTPError:
            datos = b""
    if not _es_glb(datos):
        raise HTTPException(404, "El archivo de esa cabeza ya no está en el servidor. Si lo bajaste, importalo.")
    f.write_bytes(datos)
    return datos


async def _borrar_glb(pid: str, ver: Dict[str, Any]) -> None:
    (_dir(pid) / f"{ver['id']}.glb").unlink(missing_ok=True)
    for i in range(int(ver.get("trozos") or 0)):
        await kv.delete(f"{_k(pid)}:glb:{ver['id']}:{i}")


async def _sumar_version(pid: str, datos: bytes, extra: Dict[str, Any]) -> Dict[str, Any]:
    vid = secrets.token_hex(6)
    ver = {"id": vid, "ts": int(time.time()), "mb": round(len(datos) / 1048576, 1),
           "trozos": await _guardar_glb(pid, vid, datos), **extra}
    d = await _estado(pid)
    d["versiones"] = [ver] + d["versiones"]
    await _poner(_k(pid), d)
    return ver


async def borrar_todo(pid: str) -> None:
    """Se borró el personaje: se van sus fotos de referencia y sus cabezas."""
    for v in (await _estado(pid))["versiones"]:
        await _borrar_glb(pid, v)
    for v in VISTAS:
        await kv.delete(_k_ref(pid, v))
    for f in (await _estado(pid)).get("fotos") or []:
        await kv.delete(_k_foto3(pid, f["id"]))
    await kv.delete(_k_job(pid))
    await kv.delete(_k(pid))


# ── Rodin por fal ────────────────────────────────────────────────────────────
def _payload(urls: List[str], hd: bool, calidad: str) -> Dict[str, Any]:
    p: Dict[str, Any] = {"image_urls": urls, "tier": "Gen-2.5-" + calidad, "material": "PBR",
                         "geometry_file_format": "glb"}
    if hd:
        p["addons"] = {"high_pack": True}
    return p


def _corregir(p: Dict[str, Any], error: str) -> Optional[Dict[str, Any]]:
    """fal rechazó el formato (422: no hizo nada ni cobró): el mismo pedido con el otro nombre del campo."""
    q = dict(p)
    if "input_image_urls" in error and "image_urls" in q:
        q["input_image_urls"] = q.pop("image_urls")
        return q
    if "addons" in error and isinstance(q.get("addons"), dict):
        q["addons"] = "HighPack"
        return q
    if "tier" in error and q.pop("tier", None):
        return q
    return None


def _link_glb(d: Any) -> str:
    if isinstance(d, dict):
        mm = d.get("model_mesh")
        if isinstance(mm, dict) and mm.get("url"):
            return str(mm["url"])
        d = list(d.values())
    if isinstance(d, list):
        for x in d:
            u = _link_glb(x)
            if u:
                return u
    if isinstance(d, str) and d.startswith("http") and d.split("?")[0].lower().endswith(".glb"):
        return d
    return ""


async def _pedir(cli: httpx.AsyncClient, h: Dict[str, str], p: Dict[str, Any]) -> Dict[str, Any]:
    r = await cli.post(f"{FAL_BASE}/{MODELO}", headers=h, json=p)
    if r.status_code not in (200, 201):
        raise _Rechazo(r.status_code, r.text)
    d = r.json()
    rid = d.get("request_id")
    base = f"{FAL_BASE}/{MODELO}/requests/{rid}"
    if not rid and not d.get("status_url"):
        raise RuntimeError(f"fal no devolvió el número de pedido: {json.dumps(d)[:200]}")
    return {"status_url": d.get("status_url") or base + "/status", "result_url": d.get("response_url") or base}


class _Rechazo(Exception):
    def __init__(self, codigo: int, texto: str) -> None:
        super().__init__(f"fal rechazó el pedido ({codigo}): {texto[:400]}")
        self.codigo, self.texto = codigo, texto


async def _esperar(cli: httpx.AsyncClient, h: Dict[str, str], job: Dict[str, Any], pid: str) -> Dict[str, Any]:
    fallas, vueltas = 0, 0
    while True:
        if time.time() - float(job.get("desde") or job["inicio"]) > ESPERA_MAX:
            raise RuntimeError(f"fal no terminó en {ESPERA_MAX // 60} minutos.")
        d, mal = {}, ""
        try:
            r = await cli.get(job["status_url"], headers=h)
            d = r.json() if r.status_code < 300 else {}
            mal = "" if d else f"HTTP {r.status_code}: {r.text[:200]}"
        except (httpx.HTTPError, ValueError) as e:
            mal = f"{type(e).__name__}: {e}"
        st = str(d.get("status") or "").upper()
        if vueltas % 12 == 0 or mal:
            print(f"[cabeza3d] fal estado={st or '-'} {mal} {job['status_url']}", flush=True)
        vueltas += 1
        fallas = fallas + 1 if mal else 0
        if fallas >= 12:          # un minuto seguido sin poder preguntar: decirlo, no girar a ciegas
            raise RuntimeError(f"No puedo consultar el pedido en fal ({mal}).")
        if st == "COMPLETED":
            break
        if st in ("FAILED", "ERROR", "CANCELLED"):
            raise RuntimeError(f"fal falló: {json.dumps(d)[:300]}")
        paso = (f"En la cola de fal (puesto {d.get('queue_position')})…" if st == "IN_QUEUE" else f"fal no contesta bien ({mal[:120]}). Reintentando…" if mal
                else "Esculpiendo la cabeza…")
        if paso != job.get("paso"):
            job["paso"] = paso
            await kv.set(_k_job(pid), job, ttl=7 * 86400)
        await asyncio.sleep(5)
    r = await cli.get(job["result_url"], headers=h)
    if r.status_code != 200:
        raise _Rechazo(r.status_code, r.text)
    return r.json()


async def _trabajar(pid: str, sub: Optional[str], llave: Any) -> None:
    """Manda el pedido (si todavía no salió), espera y guarda la cabeza."""
    set_current_sub(sub)
    job = await kv.get(_k_job(pid)) or {}
    try:
        key = await _fal_key()
        h = {"Authorization": f"Key {key}", "Content-Type": "application/json"}
        async with httpx.AsyncClient(timeout=180, follow_redirects=True) as cli:
            for _ in range(4):
                try:
                    if not job.get("status_url"):
                        if not job.get("payload"):
                            urls = []
                            for v in job["vistas"]:
                                b = await kv.get(_k_ref(pid, v))
                                if b:
                                    urls.append(await _fal_subir(cli, key, base64.b64decode(b), "image/jpeg", v + ".jpg"))
                            if not urls:
                                raise RuntimeError("No encontré las fotos de referencia.")
                            job["payload"] = _payload(urls, job["hd"], job["calidad"])
                        job.update(await _pedir(cli, h, job["payload"]))
                        await _poner(_k_job(pid), job)
                    res = await _esperar(cli, h, job, pid)
                    break
                except _Rechazo as e:
                    nuevo = _corregir(job["payload"], e.texto) if e.codigo == 422 else None
                    if not nuevo:
                        raise RuntimeError(str(e))
                    job["payload"] = nuevo
                    job.pop("status_url", None)
                    job.pop("result_url", None)
            else:
                raise RuntimeError("fal rechazó el formato del pedido varias veces.")
            costo = COSTO + (COSTO_4K if job["hd"] else 0)
            await budget_record("cabeza3d", "rodin-2.5", costo, 1, note=f"cabeza 3D de {job.get('nombre', '')}")
            url = _link_glb(res)
            if not url:
                raise RuntimeError(f"fal terminó pero no encontré el modelo: {json.dumps(res)[:300]}")
            job["paso"] = "Bajando el modelo…"
            await kv.set(_k_job(pid), job, ttl=7 * 86400)
            r = await cli.get(url)
            if r.status_code != 200 or not _es_glb(r.content):
                raise RuntimeError(f"No pude bajar el modelo ({r.status_code}). Está acá: {url}")
        ver = await _sumar_version(pid, r.content, {"url": url, "hd": job["hd"], "calidad": job["calidad"],
                                                    "origen": "Rodin 2.5", "vistas": job["vistas"]})
        await kv.delete(_k_job(pid))
        await _guardar_en_drive(f"{_slug(job.get('nombre', ''))}-cabeza3d-{ver['id']}.glb", r.content, "model/gltf-binary")
    except Exception as e:
        print(f"[cabeza3d] {type(e).__name__}: {e}", flush=True)
        await kv.set(_k_job(pid), {**job, "estado": "error", "error": str(e)[:600]}, ttl=7 * 86400)
    finally:
        _EN_CURSO.discard(llave)


def _arrancar(pid: str) -> None:
    llave = (_pfx(), pid)
    if llave not in _EN_CURSO:
        _EN_CURSO.add(llave)
        _spawn(_trabajar(pid, CURRENT_SUB.get(), llave))


# ── API ──────────────────────────────────────────────────────────────────────
@router.get(API + "/{pid}")
async def api_ver(pid: str) -> Dict[str, Any]:
    doc = await _doc(pid)
    d = await _estado(pid)
    job = await kv.get(_k_job(pid))
    if isinstance(job, dict) and job.get("estado") == "en_curso" and (_pfx(), pid) not in _EN_CURSO:
        if job.get("status_url"):
            _arrancar(pid)        # el server se reinició: se retoma el mismo pedido, no se paga otro
        else:
            job = {**job, "estado": "error", "error": "Se cortó (se reinició el servidor) antes de confirmar el "
                   "pedido. Mirá en tu panel de fal si llegó a salir antes de volver a pedirla."}
            await kv.set(_k_job(pid), job, ttl=7 * 86400)
    if isinstance(job, dict):
        job = {k: job.get(k) for k in ("estado", "error", "paso", "inicio", "hd")} | {"pedido": bool(job.get("status_url"))}
    return {"nombre": doc.get("nombre") or "Personaje", "retrato": bool((doc.get("hoja") or {}).get("retrato")),
            "refs": d["refs"], "job": job or None, "fal": bool(await _fal_key()),
            "versiones": [{k: v for k, v in x.items() if k != "url"} for x in d["versiones"]],
            "fotos": d["fotos"], "costo_foto": _pricing(await get_settings()).get("2K", 0.12),
            "costo_real": _pricing(await get_settings()).get("4K", 0.15)}


@router.get(API + "/{pid}/ref/{vista}")
async def api_ref(pid: str, vista: str) -> Response:
    b = await kv.get(_k_ref(pid, vista)) if vista in VISTAS else None
    if not b:
        raise HTTPException(404, "Todavía no está esa foto.")
    return Response(base64.b64decode(b), media_type="image/jpeg", headers={"Cache-Control": "no-store"})


_LOCK = asyncio.Lock()


async def _anotar_ref(pid: str, vista: str, info: Optional[Dict[str, Any]]) -> None:
    async with _LOCK:             # varias vistas terminan casi juntas: que no se pisen
        d = await _estado(pid)
        if info is None:
            d["refs"].pop(vista, None)
        else:
            d["refs"][vista] = info
        await _poner(_k(pid), d)


def _vista_ok(vista: str) -> None:
    if vista not in VISTAS:
        raise HTTPException(404, "Vista desconocida.")


@router.post(API + "/{pid}/ref/{vista}")
async def api_ref_subir(pid: str, vista: str, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    _vista_ok(vista)
    await _doc(pid)
    try:
        b = _compress_ref(base64.b64decode(_strip_data_url(str(payload.get("image") or ""))), max_dim=2048, q=95)
    except Exception:
        raise HTTPException(400, "No pude leer esa imagen: probá con un .jpg o .png.")
    await _poner(_k_ref(pid, vista), b)
    await _anotar_ref(pid, vista, {"ts": int(time.time()), "origen": "subida"})
    return {"ok": True}


@router.delete(API + "/{pid}/ref/{vista}")
async def api_ref_borrar(pid: str, vista: str) -> Dict[str, Any]:
    _vista_ok(vista)
    await _doc(pid)
    await kv.delete(_k_ref(pid, vista))
    await _anotar_ref(pid, vista, None)
    return {"ok": True}


@router.post(API + "/{pid}/ref/{vista}/hacer")
async def api_ref_hacer(pid: str, vista: str, payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
    """La foto de referencia con IA. Las demás vistas miran además la de frente ya hecha: mismo pelo y misma luz."""
    _vista_ok(vista)
    doc = await _doc(pid)
    retrato = await kv.get(_k_img(pid, "retrato"))
    if not retrato:
        raise HTTPException(400, "Primero aprobá el retrato del personaje (Personajes → Ficha).")
    settings = await get_settings()
    est = _pricing(settings).get("2K", 0.12)
    await _cobrar(est)
    extras = []
    if vista != "frente":
        f = await kv.get(_k_ref(pid, "frente"))
        if f:
            extras.append(("her front reference photo: keep EXACTLY this hair, t-shirt, light and background", f))
    hd = await caras_hd(doc)
    if vista == "frente" and hd.get("cara_hd"):
        extras.append(("a detailed close-up of her face", hd["cara_hd"]))
    if vista in ("tres_cuartos", "perfil_izq", "perfil_der"):
        p = hd.get("perfil_hd") or await kv.get(_k_img(pid, "perfil"))
        if p:
            extras.append(("her face from the side", p))
    corr = _texto(payload.get("correccion"), 400)
    parts: List[Dict[str, Any]] = [{"text": _PROMPT_REF.format(
        otras="".join(f"; IMAGE {i} is {t}" for i, (t, _) in enumerate(extras, 2)), vista=VISTAS[vista][1],
        correccion=f"\nCORRECTIONS (the previous attempt got these wrong): {corr}" if corr else "")},
        {"text": "IMAGE 1:"}, _img_part(retrato)]
    for i, (_, b) in enumerate(extras, 2):
        parts += [{"text": f"IMAGE {i}:"}, _img_part(b)]
    img = await gemini_generate(parts, settings, aspect="1:1", image_size="2K", save_prompt=False)
    await budget_record("cabeza3d", "2K", est, 1, note=f"referencia 3D ({VISTAS[vista][0]}) de {doc.get('nombre', '')}")
    await _poner(_k_ref(pid, vista), _compress_ref(img, max_dim=2048, q=95))
    await _anotar_ref(pid, vista, {"ts": int(time.time()), "origen": "ia"})
    return {"ok": True}


@router.post(API + "/{pid}/generar")
async def api_generar(pid: str, payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
    doc = await _doc(pid)
    if not await _fal_key():
        raise HTTPException(400, "Falta la clave de fal (Fotos → Ajustes, o FAL_KEY en Railway).")
    if (_pfx(), pid) in _EN_CURSO:
        raise HTTPException(409, "Ya hay una cabeza haciéndose.")
    d = await _estado(pid)
    if len(d["versiones"]) >= MAX_VERSIONES:
        raise HTTPException(400, f"Ya hay {MAX_VERSIONES} cabezas guardadas: borrá una para hacer otra.")
    pedidas = payload.get("vistas")
    pedidas = pedidas if isinstance(pedidas, list) else list(VISTAS)
    vistas = [v for v in VISTAS if v in d["refs"] and v in pedidas]     # la de frente siempre primera
    if "frente" not in vistas:
        raise HTTPException(400, "Falta la foto de frente: es la que manda en la cara.")
    hd = payload.get("hd") is True
    await _cobrar(COSTO + (COSTO_4K if hd else 0))
    calidad = payload.get("calidad") if payload.get("calidad") in ("High", "Extreme-High") else "High"
    await _poner(_k_job(pid), {"estado": "en_curso", "inicio": time.time(), "paso": "Mandando las fotos…", "hd": hd,
                               "calidad": calidad, "vistas": vistas, "nombre": doc.get("nombre") or ""})
    _arrancar(pid)
    return {"ok": True}


@router.post(API + "/{pid}/retomar")
async def api_retomar(pid: str) -> Dict[str, Any]:
    """Vuelve a buscar el MISMO pedido en fal (no se paga otro)."""
    await _doc(pid)
    job = await kv.get(_k_job(pid))
    if not isinstance(job, dict) or not job.get("status_url"):
        raise HTTPException(404, "No hay un pedido para retomar.")
    if (_pfx(), pid) not in _EN_CURSO:
        await _poner(_k_job(pid), {**job, "estado": "en_curso", "error": "", "paso": "Buscándolo en fal…",
                                   "desde": time.time()})
        _arrancar(pid)
    return {"ok": True}


@router.delete(API + "/{pid}/job")
async def api_job_cerrar(pid: str) -> Dict[str, Any]:
    """Saca el cartel de error (un trabajo vivo no se toca)."""
    await _doc(pid)
    if (_pfx(), pid) not in _EN_CURSO:
        await kv.delete(_k_job(pid))
    return {"ok": True}


@router.post(API + "/{pid}/importar")
async def api_importar(pid: str, request: Request, nombre: str = "") -> Dict[str, Any]:
    """Un .glb hecho en otro lado (el cuerpo del pedido es el archivo tal cual)."""
    await _doc(pid)
    if len((await _estado(pid))["versiones"]) >= MAX_VERSIONES:
        raise HTTPException(400, f"Ya hay {MAX_VERSIONES} cabezas guardadas: borrá una para sumar otra.")
    if int(request.headers.get("content-length") or 0) > MAX_GLB:
        raise HTTPException(413, "Pesa más de 120 MB.")
    datos = await request.body()
    if len(datos) > MAX_GLB:
        raise HTTPException(413, "Pesa más de 120 MB.")
    if not _es_glb(datos):
        raise HTTPException(400, "Ese archivo no es un .glb.")
    await _sumar_version(pid, datos, {"origen": _texto(nombre, 60) or "Importada"})
    return {"ok": True}


async def _ver(pid: str, vid: str) -> Dict[str, Any]:
    await _doc(pid)
    v = next((x for x in (await _estado(pid))["versiones"] if x["id"] == vid), None)
    if not v:
        raise HTTPException(404, "Esa cabeza no está.")
    return v


@router.get(API + "/{pid}/glb/{vid}.glb")
async def api_glb(pid: str, vid: str, bajar: int = 0) -> Response:
    datos = await _leer_glb(pid, await _ver(pid, vid))
    h = {"Cache-Control": "private, max-age=86400"}
    if bajar:
        h["Content-Disposition"] = f'attachment; filename="cabeza-{vid}.glb"'
    return Response(datos, media_type="model/gltf-binary", headers=h)


@router.get(API + "/{pid}/glb/{vid}/link")
async def api_glb_link(pid: str, vid: str) -> Dict[str, Any]:
    """El link del original en fal, para trabajarlo afuera sin mover un archivo de 80 MB."""
    u = (await _ver(pid, vid)).get("url")
    if not u:
        raise HTTPException(404, "Esta cabeza se importó: no tiene link de fal. Bajá el .glb.")
    return {"url": u}


@router.delete(API + "/{pid}/glb/{vid}")
async def api_glb_borrar(pid: str, vid: str) -> Dict[str, Any]:
    v = await _ver(pid, vid)
    await _borrar_glb(pid, v)
    d = await _estado(pid)
    d["versiones"] = [x for x in d["versiones"] if x["id"] != vid]
    await _poner(_k(pid), d)
    return {"ok": True}


@router.post(API + "/{pid}/foto")
async def api_foto(pid: str, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
    """La vista del visor (ángulo, encuadre, luz) hecha FOTO, con la cara de sus fotos de referencia."""
    doc = await _doc(pid)
    vista = payload.get("vista") if payload.get("vista") in VISTAS else "frente"
    try:
        guia = _compress_ref(base64.b64decode(_strip_data_url(str(payload.get("image") or ""))), max_dim=1280, q=90)
    except Exception:
        raise HTTPException(400, "No llegó la imagen del visor.")
    refs = []
    for v in dict.fromkeys(("frente", vista, "tres_cuartos")):
        b = await kv.get(_k_ref(pid, v))
        if b:
            refs.append(b)
    hd = await caras_hd(doc)
    refs += [hd[k] for k in ("cara_hd", "ojos_hd") if hd.get(k)]
    if not refs:
        b = await kv.get(_k_img(pid, "retrato"))
        if not b:
            raise HTTPException(400, "Hace falta por lo menos una foto de referencia o el retrato aprobado.")
        refs = [b]
    settings = await get_settings()
    est = _pricing(settings).get("4K", 0.15)
    await _cobrar(est)
    pedido = _texto(payload.get("pedido"), 400)
    parts: List[Dict[str, Any]] = [{"text": _PROMPT_FOTO.format(
        luz=_LUCES.get(str(payload.get("luz")), _LUCES["ventana"]),
        refs="IMAGE 2" if len(refs) == 1 else f"IMAGES 2 to {len(refs) + 1}",
        pedido=("ALSO (this wins over the mock-up): " + pedido) if pedido else
        "Hair, clothes and background: as in the reference photos, with complete shoulders.")},
        {"text": "IMAGE 1 (3D mock-up):"}, _img_part(guia)]
    for i, b in enumerate(refs, 2):
        parts += [{"text": f"IMAGE {i} (real photo of her):"}, _img_part(b)]
    img = await gemini_generate(parts, settings, aspect="1:1", image_size="4K", save_prompt=False)
    await budget_record("cabeza3d", "4K", est, 1, note=f"foto desde el 3D de {doc.get('nombre', '')}")
    fid = secrets.token_hex(6)
    await _poner(_k_foto3(pid, fid), _compress_ref(img, max_dim=3072, q=90))
    async with _LOCK:
        d = await _estado(pid)
        d["fotos"] = [{"id": fid, "ts": int(time.time()), "vista": vista}] + d["fotos"]
        for f in d["fotos"][MAX_FOTOS:]:
            await kv.delete(_k_foto3(pid, f["id"]))
        d["fotos"] = d["fotos"][:MAX_FOTOS]
        await _poner(_k(pid), d)
    await _guardar_en_drive(f"{_slug(doc.get('nombre', ''))}-foto3d-{fid}.png", img, "image/png")
    return {"ok": True, "id": fid}


@router.get(API + "/{pid}/foto/{fid}")
async def api_foto_ver(pid: str, fid: str) -> Response:
    b = await kv.get(_k_foto3(pid, fid)) if re.fullmatch(r"[0-9a-f]{12}", fid) else None
    if not b:
        raise HTTPException(404, "Esa foto no está.")
    return Response(base64.b64decode(b), media_type="image/jpeg", headers={"Cache-Control": "private, max-age=86400"})


@router.delete(API + "/{pid}/foto/{fid}")
async def api_foto_borrar(pid: str, fid: str) -> Dict[str, Any]:
    await _doc(pid)
    async with _LOCK:
        d = await _estado(pid)
        d["fotos"] = [f for f in d["fotos"] if f["id"] != fid]
        await _poner(_k(pid), d)
    await kv.delete(_k_foto3(pid, fid))
    return {"ok": True}


@router.get(PREF, response_class=HTMLResponse)
async def pagina() -> HTMLResponse:
    return HTMLResponse(PAGINA, headers={"Cache-Control": "no-store"})


# ── La página ────────────────────────────────────────────────────────────────
PAGINA = r"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cabeza 3D · Studio Luma</title>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600&family=Playfair+Display:wght@500&display=swap" rel="stylesheet">
<style>
:root{--bg:#141318;--card:#1c1b22;--card-2:#26242d;--line:#3a3842;--ink:#eee;--ink-soft:#aaa;--oro:#e9c58b}
*{box-sizing:border-box} body{margin:0;background:var(--bg);color:var(--ink);font-family:Jost,system-ui,sans-serif;font-size:14px}
main{max-width:1100px;margin:0 auto;padding:16px} h1{font-family:"Playfair Display",serif;font-size:24px;margin:4px 0} h2{font-size:16px;margin:0 0 8px}
a{color:var(--oro)} .hint{color:var(--ink-soft);font-size:12.5px} .mal{color:#f08080}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin:12px 0}
button,.btn{background:var(--card-2);color:var(--ink);border:1px solid var(--line);border-radius:9px;padding:7px 12px;font:inherit;cursor:pointer;text-decoration:none;display:inline-block}
button.go{background:var(--oro);color:#1c1b22;border:0;font-weight:600} button:disabled{opacity:.5;cursor:default} button.sm,.btn.sm{padding:4px 9px;font-size:12.5px} button.on{border-color:var(--oro);color:var(--oro)}
input[type=text],select{background:#141318;color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:7px;font:inherit}
.fila{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.refs{display:grid;grid-template-columns:repeat(5,1fr);gap:10px} .r img,.r .v{width:100%;aspect-ratio:1;object-fit:cover;border-radius:10px;border:1px solid var(--line);display:flex;align-items:center;justify-content:center;text-align:center;color:var(--ink-soft);background:#141318;font-size:12.5px}
.r b{display:block;margin:6px 0 4px} .r input[type=text]{width:100%;margin-top:6px;font-size:12.5px} .r .fila{gap:5px;margin-top:6px}
.visor{display:grid;grid-template-columns:1fr;gap:10px} .visor.dos{grid-template-columns:1fr 1fr}
#caja{position:relative;aspect-ratio:1;max-height:76vh;width:100%;border-radius:12px;overflow:hidden;background:#77777a} #caja canvas{display:block;width:100%!important;height:100%!important}
#fotoCmp{width:100%;aspect-ratio:1;max-height:76vh;object-fit:cover;border-radius:12px;display:none} .dos #fotoCmp{display:block}
.fotos{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px;margin-top:12px} .fotos img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:10px;display:block;margin-bottom:6px}
#msgV{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;pointer-events:none;color:#fff}
#toast{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);background:#000;color:#fff;border:1px solid var(--line);padding:9px 16px;border-radius:10px;display:none;max-width:92vw;z-index:9}
@media(max-width:760px){.refs{grid-template-columns:1fr 1fr}.visor.dos{grid-template-columns:1fr}}
</style>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"}}</script>
</head><body><main>
<div class="fila"><a href="/personajes" id="volver">◀ Personajes</a><span class="hint">Cabeza 3D v%%VERSION%%</span></div>
<h1>🗿 Cabeza 3D <span id="nom"></span></h1>
<div class="card"><h2>1 · Fotos de referencia</h2>
  <p class="hint">La misma cabeza vista desde todos lados: pelo tirante, sin aros, cara neutra, luz pareja y fondo liso. Podés subir tus fotos o hacerlas acá desde el retrato aprobado. Antes de seguir fijate que en todas sea la misma cara: lo que esté distinto entre fotos sale mal en 3D.</p>
  <div class="refs" id="refs"></div>
  <div class="fila" style="margin-top:12px"><button class="go" id="bTodas">✨ Hacer las que faltan</button><span class="hint" id="eRefs"></span></div>
  <input type="file" id="fRef" accept="image/*" style="display:none"></div>
<div class="card"><h2>2 · Hacer la cabeza</h2>
  <div class="fila"><label class="fila"><input type="checkbox" id="hd"> Texturas 4K (piel con más detalle)</label>
    <select id="cal"><option value="High">Detalle alto</option><option value="Extreme-High">Detalle máximo</option></select>
    <button class="go" id="bGen">🗿 Hacer la cabeza</button>
    <button id="bImp">⬆️ Importar un .glb</button><input type="file" id="fGlb" accept=".glb" style="display:none"></div>
  <p class="hint" id="eGen"></p></div>
<div class="card" id="cVisor" style="display:none"><h2>3 · Verla</h2>
  <div class="fila" id="vers" style="margin-bottom:10px"></div>
  <div class="visor" id="visor"><div id="caja"><div id="msgV"></div></div><img id="fotoCmp" alt="Foto de referencia"></div>
  <div class="fila" style="margin-top:10px" id="camaras"></div>
  <div class="fila" style="margin-top:8px"><button class="sm" id="bCmp">Comparar con la foto</button>
    <select id="luz"><option value="ventana">Ventana de costado</option><option value="pareja">Luz pareja</option><option value="contra">Contraluz</option></select>
    <label class="fila hint">Relieve de la piel <input type="range" id="rel" min="0" max="100" value="25" style="width:110px"></label>
    <button class="sm" id="bArc">Sin textura (ver la forma)</button><button class="sm" id="bGiro">↻ Está mirando para otro lado</button>
    <a class="btn sm" id="bBajar">⬇️ Bajar .glb</a><button class="sm" id="bLink">🔗 Copiar link</button><button class="sm" id="bFoto">📷 Bajar foto</button><button class="sm" id="bBorrar">🗑 Borrar</button></div></div>
<div class="card" id="cFoto" style="display:none"><h2>4 · Convertirla en foto real</h2>
  <p class="hint">Girá la cabeza, elegí la luz y tocá el botón: sale una foto en alta con ese ángulo y esa luz, y con la cara de sus fotos. El 3D es la guía; la piel, los ojos y el pelo salen de verdad.</p>
  <div class="fila"><input type="text" id="pedFoto" placeholder="Opcional: pelo suelto, corpiño negro, fondo de playa…" style="flex:1;min-width:220px"><button class="go" id="bReal">📸 Hacer la foto</button></div>
  <div class="fotos" id="fotos"></div></div>
</main><div id="toast"></div>
<script>
const API = "%%API%%", PID = new URLSearchParams(location.search).get("pj") || "", VISTAS = %%VISTAS%%, C1 = %%COSTO%%, C4 = %%COSTO4K%%;
const $ = q => document.querySelector(q), esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const plata = n => "US$" + n.toFixed(2).replace(".", ",");
let D = null, VER = null, OCUP = new Set(), tJob = null, paraVista = null;
function toast(t, ms){ const e = $("#toast"); e.textContent = t; e.style.display = "block"; clearTimeout(toast.t); toast.t = setTimeout(() => e.style.display = "none", ms || 4500); }
async function api(u, op){ const r = await fetch(API + "/" + PID + u, op); const j = await r.json().catch(() => ({})); if(!r.ok) throw new Error(typeof j.detail === "string" ? j.detail : "Error " + r.status); return j; }
const post = (u, b) => api(u, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(b || {})});
const urlRef = v => `${API}/${PID}/ref/${v}?t=${D.refs[v].ts}`;
async function cargar(){ D = await api(""); $("#nom").textContent = "de " + D.nombre; $("#volver").href = "/personajes?pj=" + PID; pintar(); }
function pintar(){
  const escrito = {}; document.querySelectorAll("[data-c]").forEach(i => escrito[i.dataset.c] = i.value);
  $("#refs").innerHTML = VISTAS.map(([v, l]) => { const x = D.refs[v], o = OCUP.has(v);
    return `<div class="r">${o ? '<div class="v">Haciéndola…<br>(1 minuto)</div>' : x ? `<a href="${urlRef(v)}" target="_blank"><img src="${urlRef(v)}"></a>` : `<div class="v">Falta</div>`}<b>${l}</b>
      ${x && !o ? `<input type="text" data-c="${v}" placeholder="Qué corregir" value="${esc(escrito[v] || "")}">` : ""}
      <div class="fila"><button class="sm" data-h="${v}" ${o || !D.retrato ? "disabled" : ""}>${x ? "↻ Rehacer" : "✨ Hacer"}</button><button class="sm" data-s="${v}" ${o ? "disabled" : ""}>⬆️ Subir</button>${x && !o ? `<button class="sm" data-q="${v}" title="Sacarla">✕</button>` : ""}</div></div>`; }).join("");
  const faltan = VISTAS.filter(([v]) => !D.refs[v]).length;
  $("#bTodas").disabled = !faltan || !!OCUP.size || !D.retrato; $("#bTodas").textContent = faltan ? `✨ Hacer las ${faltan} que faltan (~${plata(faltan * D.costo_foto)})` : "✓ Están las 5";
  $("#eRefs").textContent = D.retrato ? "" : "Para hacerlas con IA primero aprobá el retrato en Personajes.";
  document.querySelectorAll("[data-h]").forEach(b => b.onclick = () => hacer([b.dataset.h]));
  document.querySelectorAll("[data-s]").forEach(b => b.onclick = () => { paraVista = b.dataset.s; $("#fRef").click(); });
  document.querySelectorAll("[data-q]").forEach(b => b.onclick = async () => { try{ await api("/ref/" + b.dataset.q, {method: "DELETE"}); await cargar(); }catch(e){ toast(e.message); } });
  pintarJob();
  $("#cVisor").style.display = $("#cFoto").style.display = D.versiones.length ? "" : "none";
  if(!window.__haciendo) $("#bReal").textContent = `📸 Hacer la foto (~${plata(D.costo_real)})`;
  $("#fotos").innerHTML = D.fotos.map(f => { const u = `${API}/${PID}/foto/${f.id}`; return `<div><a href="${u}" target="_blank"><img src="${u}" loading="lazy"></a><a class="btn sm" href="${u}" download="foto-${f.id}.jpg">⬇️ Bajar</a> <button class="sm" data-bf="${f.id}">🗑</button></div>`; }).join("");
  document.querySelectorAll("[data-bf]").forEach(b => b.onclick = async () => { if(!confirm("¿Borrar esta foto?")) return; try{ await api("/foto/" + b.dataset.bf, {method: "DELETE"}); await cargar(); }catch(e){ toast(e.message); } });
  if(D.versiones.length && !D.versiones.some(x => x.id === VER)) VER = D.versiones[0].id;
  $("#vers").innerHTML = D.versiones.map((x, i) => `<button class="sm ${x.id === VER ? "on" : ""}" data-ver="${x.id}">Cabeza ${D.versiones.length - i} · ${esc(x.origen || "")}${x.hd ? " 4K" : ""} · ${x.mb} MB</button>`).join("");
  document.querySelectorAll("[data-ver]").forEach(b => b.onclick = () => { VER = b.dataset.ver; pintar(); });
  if(D.versiones.length && window.mostrar) window.mostrar(VER);
}
function pintarJob(){
  const j = D.job, vivo = j && j.estado === "en_curso", e = $("#eGen"); clearTimeout(tJob);
  $("#bGen").textContent = `🗿 Hacer la cabeza (~${plata(C1 + ($("#hd").checked ? C4 : 0))})`;
  $("#bGen").disabled = vivo || !D.refs.frente || !D.fal || !!OCUP.size;
  if(vivo){ e.className = "hint"; e.textContent = `${j.paso || "Trabajando…"} Van ${Math.max(0, Math.round((Date.now() / 1000 - j.inicio) / 60))} min. Podés cerrar la página: sigue sola.`;
    tJob = setTimeout(async () => { try{ await cargar(); if(!D.job && D.versiones.length){ VER = D.versiones[0].id; pintar(); toast("✓ Cabeza lista"); } }catch(x){ pintarJob(); } }, 6000); }
  else if(j && j.estado === "error"){ e.className = "mal"; e.innerHTML = esc(j.error) + (j.pedido ? ' <button class="sm" id="bReto">↻ Volver a buscarla (no se cobra)</button>' : "") + ' <button class="sm" id="bCerrar">Cerrar</button>'; if($("#bReto")) $("#bReto").onclick = async () => { try{ await post("/retomar"); }catch(x){ toast(x.message); } cargar(); }; $("#bCerrar").onclick = async () => { await api("/job", {method: "DELETE"}); cargar(); }; }
  else { e.className = "hint"; e.textContent = !D.fal ? "Falta la clave de fal: se carga en Fotos → Ajustes." : !D.refs.frente ? "Hace falta por lo menos la foto de frente. Con las 5 sale mucho mejor." : `Usa las ${Object.keys(D.refs).length} fotos de arriba. Tarda varios minutos y se cobra en tu cuenta de fal.`; }
}
$("#hd").onchange = pintarJob;
async function hacer(vs){
  const pedir = async v => { OCUP.add(v); pintar(); const c = (document.querySelector(`[data-c="${v}"]`) || {}).value || CORR[v] || "";
    try{ await post("/ref/" + v + "/hacer", {correccion: c}); return true; }catch(e){ toast(VISTAS.find(x => x[0] === v)[1] + ": " + e.message, 9000); return false; }
    finally{ OCUP.delete(v); await cargar().catch(() => {}); } };
  const CORR = {}; document.querySelectorAll("[data-c]").forEach(i => CORR[i.dataset.c] = i.value);
  // la de frente va primero: las demás la miran para copiar pelo, remera y luz
  if(vs.includes("frente") && !(await pedir("frente")) && vs.length > 1) return;
  await Promise.all(vs.filter(v => v !== "frente").map(pedir));
}
$("#bTodas").onclick = () => hacer(VISTAS.map(x => x[0]).filter(v => !D.refs[v]));
$("#fRef").onchange = e => { const f = e.target.files[0], v = paraVista; e.target.value = ""; if(!f) return;
  const r = new FileReader(); r.onload = async () => { try{ await post("/ref/" + v, {image: r.result}); await cargar(); }catch(x){ toast(x.message, 7000); } }; r.readAsDataURL(f); };
$("#bGen").onclick = async () => { $("#bGen").disabled = true; try{ await post("/generar", {hd: $("#hd").checked, calidad: $("#cal").value}); }catch(e){ toast(e.message, 8000); } cargar(); };
$("#bImp").onclick = () => $("#fGlb").click();
$("#fGlb").onchange = async e => { const f = e.target.files[0]; e.target.value = ""; if(!f) return; toast("Subiendo…", 60000);
  try{ await api("/importar?nombre=" + encodeURIComponent(f.name.replace(/\.glb$/i, "")), {method: "POST", body: f}); VER = null; await cargar(); toast("✓ Importada"); }catch(x){ toast(x.message, 8000); } };
$("#bLink").onclick = async () => { try{ const {url} = await api("/glb/" + VER + "/link"); try{ await navigator.clipboard.writeText(url); toast("✓ Link copiado"); }catch(e){ prompt("Copiá este link:", url); } }catch(e){ toast(e.message, 7000); } };
$("#bBorrar").onclick = async () => { if(!confirm("¿Borrar esta cabeza? No se puede deshacer.")) return; try{ await api("/glb/" + VER, {method: "DELETE"}); VER = null; await cargar(); }catch(e){ toast(e.message); } };
if(PID) cargar().catch(e => toast(e.message, 9000)); else $("#eRefs").textContent = "Entrá desde la ficha de un personaje.";
</script>
<script type="module">
import * as THREE from "three";
import {OrbitControls} from "three/addons/controls/OrbitControls.js";
import {GLTFLoader} from "three/addons/loaders/GLTFLoader.js";
import {RoomEnvironment} from "three/addons/environments/RoomEnvironment.js";
const caja = $("#caja"), ren = new THREE.WebGLRenderer({antialias: true, preserveDrawingBuffer: true});
ren.setPixelRatio(Math.min(2, devicePixelRatio || 1)); ren.toneMapping = THREE.AgXToneMapping; ren.toneMappingExposure = 1.25; ren.shadowMap.enabled = true; ren.shadowMap.type = THREE.PCFSoftShadowMap; ren.shadowMap.autoUpdate = false; caja.prepend(ren.domElement);
const esc3 = new THREE.Scene(), cam = new THREE.PerspectiveCamera(20, 1, .01, 100), orb = new OrbitControls(cam, ren.domElement);
esc3.background = new THREE.Color(0x77777a); esc3.environment = new THREE.PMREMGenerator(ren).fromScene(new RoomEnvironment(), .04).texture;
orb.enableDamping = true; orb.minDistance = 1; orb.maxDistance = 12;
const amb = new THREE.HemisphereLight(0xffffff, 0xb8a596, 1); esc3.add(amb);
// Una ventana no es un punto: 7 luces repartidas en un panel grande dan sombras de borde blando. Las sombras se
// calculan una sola vez (la cabeza está quieta), así que no pesan al girar.
const PANEL = [[0,0],[1,0],[-1,0],[0,1],[0,-1],[.7,.7],[-.7,-.7]].map(p => { const l = new THREE.DirectionalLight(0xffffff, 0); l.castShadow = true; l.shadow.mapSize.set(1024, 1024);
  Object.assign(l.shadow.camera, {left: -1.1, right: 1.1, top: 1.1, bottom: -1.1, near: .5, far: 12}); l.shadow.bias = -.0006; l.shadow.normalBias = .012; l.shadow.radius = 5; esc3.add(l); return [l, p]; });
//           ambiente, entorno, ventana, posición, tamaño del panel, fondo, color
const LUZ = {ventana: [.35, .3, 3.1, [-3.2, 1.5, 3], 1.5, 0x5b5a5c, 0xfff0e0], pareja: [.9, .55, 1.5, [0, 1.2, 5], 2.6, 0x8b8b8d, 0xffffff], contra: [.45, .28, 4.2, [2.6, 2, -3.2], 1.3, 0x343336, 0xffdcb8]};
function luz(k){ const [a, e, s, pos, tam, f, c] = LUZ[k]; amb.intensity = a; esc3.background.set(f);
  const d = new THREE.Vector3(...pos).normalize(), u = new THREE.Vector3(0, 1, 0).cross(d).normalize(), v = d.clone().cross(u);
  PANEL.forEach(([l, [x, y]]) => { l.position.set(...pos).addScaledVector(u, x * tam).addScaledVector(v, y * tam); l.color.set(c); l.intensity = s / PANEL.length; });
  if(act) act.traverse(o => { if(o.isMesh) [].concat(o.material).forEach(m => { m.envMapIntensity = m.name.startsWith("ojo") ? .4 : e; }); }); ren.shadowMap.needsUpdate = true; }
// PIEL: la luz entra y sale un poco más allá, sobre todo la roja. Eso ablanda el borde de la sombra y lo entibia. El rojo
// además mira la forma suave (sin el relieve del mapa): por eso las pecas dejan de parecer pozos.
const CUERPO = THREE.ShaderChunk.lights_physical_pars_fragment, DIF = "reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );";
const PIEL = CUERPO.replace(DIF, `{ vec3 nS = normalize( vNormal ); float nlD = dot( geometryNormal, directLight.direction ), nlS = dot( nS, directLight.direction );
    vec3 kc = material.diffuseColor; float piel = smoothstep( .12, .4, ( kc.r - kc.b ) / max( kc.r, .02 ) );
    vec3 w = piel * vec3( .38, .15, .08 ), nl = mix( vec3( nlD ), vec3( nlS ), piel * vec3( .85, .55, .4 ) );
    reflectedLight.directDiffuse += clamp( ( nl + w ) / ( ( 1. + w ) * ( 1. + w ) ), 0., 1. ) * directLight.color * BRDF_Lambert( material.diffuseColor ); }`);
if(PIEL === CUERPO) console.error("No se pudo armar la piel con esta versión de three");
// Las cabezas terminadas en Blender traen cada parte con su material (ojo, lagrimal, pelo, pestana, ceja): no son piel.
const PARTE = /^(ojo|lagrimal|pelo|pestana|ceja)/;
function preparar(m){ if(PARTE.test(m.name)) return; m.metalness = 0; m.metalnessMap = null; m.aoMapIntensity = .6; m.userData.ns = m.normalScale ? m.normalScale.clone().multiplyScalar(m.name === "piel" ? 4 : 1) : null;   // "piel" ya viene con el relieve justo: 25 % = tal cual
  m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace("#include <lights_physical_pars_fragment>", PIEL).replace("#include <roughnessmap_fragment>", "#include <roughnessmap_fragment>\nroughnessFactor = clamp( roughnessFactor, .46, 1. );"); }; m.needsUpdate = true; }
function relieve(){ const k = +$("#rel").value / 100; if(act) act.traverse(o => { const m = o.userData.mat || o.material; if(o.isMesh) [].concat(m).forEach(x => { if(x.userData.ns) x.normalScale.copy(x.userData.ns).multiplyScalar(k); }); }); }
const CAM = {frente: 0, tres_cuartos: -45, perfil_izq: 90, perfil_der: -90, nuca: 180}; let act = null, idAct = null, arc = false, vistaAct = "frente";
const barro = new THREE.MeshStandardMaterial({color: 0xb9aea6, roughness: .75});
// +Z es hacia donde mira. Su lado izquierdo queda en +X: para verlo, la cámara va a +X.
function ir(v){ vistaAct = v; const g = CAM[v] * Math.PI / 180, d = 4.1; cam.position.set(Math.sin(g) * d, 0, Math.cos(g) * d); orb.target.set(0, 0, 0); orb.update();
  document.querySelectorAll("[data-cam]").forEach(b => b.classList.toggle("on", b.dataset.cam === v)); foto(); }
function foto(){ const hay = D && D.refs[vistaAct], dos = $("#bCmp").classList.contains("on"); $("#visor").classList.toggle("dos", !!(dos && hay)); if(hay) $("#fotoCmp").src = urlRef(vistaAct); setTimeout(medir, 0); }
function medir(){ const r = caja.getBoundingClientRect(); if(r.width){ ren.setSize(r.width, r.height, false); cam.aspect = r.width / r.height; cam.updateProjectionMatrix(); } }
$("#camaras").innerHTML = VISTAS.map(([v, l]) => `<button class="sm" data-cam="${v}">${l}</button>`).join("");
document.querySelectorAll("[data-cam]").forEach(b => b.onclick = () => ir(b.dataset.cam));
function textura(){ if(act) act.traverse(o => { if(o.isMesh){ o.userData.mat = o.userData.mat || o.material; o.material = arc ? barro : o.userData.mat; } }); $("#bArc").classList.toggle("on", arc); luz($("#luz").value); }
const kGiro = id => "cab3d_giro_" + id;
window.mostrar = id => { if(id === idAct){ foto(); return; } idAct = id; $("#msgV").textContent = "Cargando la cabeza…"; $("#bBajar").href = `${API}/${PID}/glb/${id}.glb?bajar=1`;
  if(act){ esc3.remove(act); act.traverse(o => { if(o.isMesh) o.geometry.dispose(); }); act = null; }
  new GLTFLoader().load(`${API}/${PID}/glb/${id}.glb`, g => { if(id !== idAct) return; const m = g.scene, c = new THREE.Box3().setFromObject(m), t = c.getSize(new THREE.Vector3()), p = c.getCenter(new THREE.Vector3());
      const e = 1.25 / Math.max(t.x, t.y, t.z); m.position.sub(p); const caj = new THREE.Group(); caj.add(m); caj.scale.setScalar(e); caj.rotation.y = +(localStorage.getItem(kGiro(id)) || 0);
      m.traverse(o => { if(o.isMesh){ o.castShadow = o.receiveShadow = true; if(!o.geometry.attributes.normal) o.geometry.computeVertexNormals(); [].concat(o.material).forEach(preparar); } });
      act = caj; esc3.add(caj); relieve(); $("#msgV").textContent = ""; textura(); medir(); ir("frente"); window.__lista = true; },
    undefined, () => { $("#msgV").textContent = "No se pudo abrir el modelo."; idAct = null; }); };
$("#bCmp").onclick = () => { $("#bCmp").classList.toggle("on"); if($("#bCmp").classList.contains("on") && !D.refs[vistaAct]) toast("Esa vista no tiene foto."); foto(); };
$("#luz").onchange = () => luz($("#luz").value); $("#bArc").onclick = () => { arc = !arc; textura(); };
$("#bGiro").onclick = () => { if(!act) return; act.rotation.y = (act.rotation.y + Math.PI / 2) % (2 * Math.PI); localStorage.setItem(kGiro(idAct), act.rotation.y); ren.shadowMap.needsUpdate = true; };
$("#rel").oninput = relieve;
$("#bReal").onclick = async () => { if(!act) return toast("Esperá a que cargue la cabeza."); const b = $("#bReal"), eraArc = arc; if(eraArc){ arc = false; textura(); }
  orb.update(); ren.render(esc3, cam); const image = ren.domElement.toDataURL("image/jpeg", .92); if(eraArc){ arc = true; textura(); }
  // la foto de referencia más parecida a este ángulo
  const g = Math.atan2(cam.position.x, cam.position.z) * 180 / Math.PI, dif = v => Math.abs(((g - CAM[v]) % 360 + 540) % 360 - 180), vista = Object.keys(CAM).sort((x, y) => dif(x) - dif(y))[0];
  window.__haciendo = true; b.disabled = true; b.textContent = "Sacando la foto… (1 a 2 minutos)";
  try{ await post("/foto", {image, vista, luz: $("#luz").value, pedido: $("#pedFoto").value}); toast("✓ Foto lista"); }catch(e){ toast(e.message, 9000); }
  window.__haciendo = false; b.disabled = false; cargar().catch(() => {}); };
$("#bFoto").onclick = () => { ren.render(esc3, cam); const a = document.createElement("a"); a.href = ren.domElement.toDataURL("image/png"); a.download = "cabeza-3d.png"; a.click(); };
new ResizeObserver(medir).observe(caja);
(function f(){ requestAnimationFrame(f); if(!act) return; orb.update(); ren.render(esc3, cam); })();
if(D && D.versiones.length) window.mostrar(VER);
</script></body></html>"""
PAGINA = (PAGINA.replace("%%VERSION%%", VERSION).replace("%%API%%", API).replace("%%COSTO%%", str(COSTO))
          .replace("%%COSTO4K%%", str(COSTO_4K))
          .replace("%%VISTAS%%", json.dumps([[k, v[0]] for k, v in VISTAS.items()], ensure_ascii=False)))
