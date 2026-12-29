# -*- coding: utf-8 -*-
"""
estampas_luma.py — VARIAS ESTAMPAS JUNTAS para la pestaña Generar de Studio Luma
================================================================================

La zona "Subí la foto de tu prenda" recibe UNA prenda por vez: para hacer 20 estampas había
que subir 20 veces, y al recargar la página se perdía lo cargado. Acá se sube UN archivo (un
.zip con todas las fotos, o varias fotos elegidas juntas), quedan guardadas en la cuenta con
su miniatura y su nombre, y al tocar una la página la pone en la zona de la prenda igual que
si se hubiera elegido a mano. Sobreviven a recargar la página, a un deploy y se ven desde
cualquier dispositivo con la misma cuenta.

- Cada foto del .zip es una estampa; el nombre sale del nombre del archivo.
- La foto se guarda TAL CUAL llegó (los mismos bytes): acá no se achica ni se recomprime.
- Subir dos veces la misma foto no la duplica (se reconoce por su contenido).
- No genera nada ni llama a ningún modelo: no tiene costo.
- Se guardan DIAS días en el KV de la cuenta; también se pueden borrar a mano.
"""

import asyncio
import base64
import hashlib
import io
import os
import re
import time
import zipfile
from typing import Any, Dict, List, Tuple

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import Response
from PIL import Image

from imagenes_ia import (
    ROUTE_PREFIX,
    _compress_ref,
    _pfx,
    kv,
    session_sub_from_request,
    set_current_sub,
)

VERSION = "1.0.0"
API = ROUTE_PREFIX + "/api/estampas"

DIAS = 30
TTL = DIAS * 24 * 3600
MAX_ESTAMPAS = 60
MAX_SUBIDA = 120 * 1024 * 1024      # el archivo que se sube (el .zip entero)
MAX_FOTO = 25 * 1024 * 1024         # cada foto, ya descomprimida
MAX_PIXELES = 80_000_000
MIMES = {"JPEG": "image/jpeg", "PNG": "image/png", "WEBP": "image/webp"}

_LOCK = asyncio.Lock()              # leer-modificar-guardar la lista, de a uno


async def _bind(request: Request) -> None:
    set_current_sub(session_sub_from_request(request))


router = APIRouter(dependencies=[Depends(_bind)])


def _k_lista() -> str:
    return _pfx() + "estampas"


def _k_foto(eid: str) -> str:
    return _pfx() + "estampa:" + eid


def _orden(x: Dict[str, Any]) -> List[Any]:
    """Orden natural por nombre: 2 va antes que 10."""
    return [(0, int(p), "") if p.isdigit() else (1, 0, p)
            for p in re.findall(r"\d+|\D+", str(x.get("nombre") or "").lower())]


def _nombre(ruta: str) -> str:
    base = re.split(r"[\\/]", ruta)[-1]
    base = re.sub(r"\.(jpe?g|png|webp|heic|heif|gif|bmp|tiff?|avif)$", "", base, flags=re.I)
    return re.sub(r"\s+", " ", base).strip()[:80] or "estampa"


async def _lista() -> List[Dict[str, Any]]:
    d = await kv.get(_k_lista())
    ahora = time.time()
    return [x for x in d if isinstance(x, dict) and x.get("id") and float(x.get("vence") or 0) > ahora] \
        if isinstance(d, list) else []


async def _guardar_lista(lst: List[Dict[str, Any]]) -> bool:
    return await kv.set(_k_lista(), lst, ttl=TTL)


def _mirar_foto(nombre: str, data: bytes) -> Tuple[Dict[str, Any], str]:
    """Comprueba que sea una foto que la app sabe usar y arma su ficha con la miniatura.
    Devuelve (ficha, "") o ({}, motivo)."""
    if len(data) > MAX_FOTO:
        return {}, f"pesa más de {MAX_FOTO // 1048576} MB"
    try:
        img = Image.open(io.BytesIO(data))
        formato, (w, h) = img.format, img.size
        if formato not in MIMES:
            return {}, "tiene que ser JPG, PNG o WebP"
        if w * h > MAX_PIXELES:
            return {}, "es demasiado grande en píxeles"
        thumb = _compress_ref(data, max_dim=220, q=78)      # de paso la abre entera: si está rota, salta
    except Exception:
        return {}, "no es una foto JPG, PNG o WebP que se pueda abrir"
    return {"id": hashlib.sha1(data).hexdigest()[:16], "nombre": _nombre(nombre),
            "mime": MIMES[formato], "w": w, "h": h, "bytes": len(data), "thumb": thumb}, ""


def _entradas(zf: zipfile.ZipFile) -> List[zipfile.ZipInfo]:
    out = []
    for i in zf.infolist():
        partes = re.split(r"[\\/]", i.filename)
        if i.is_dir() or "__MACOSX" in partes or partes[-1].startswith(".") or not partes[-1]:
            continue
        out.append(i)
    return sorted(out, key=lambda i: _orden({"nombre": i.filename}))


def _leer(zf: zipfile.ZipFile, i: zipfile.ZipInfo) -> Tuple[bytes, str]:
    """Una foto del .zip, sin confiar en el tamaño que declara."""
    if i.flag_bits & 0x1:
        return b"", "el .zip tiene contraseña"
    try:
        with zf.open(i) as f:
            data = f.read(MAX_FOTO + 1)
    except Exception:
        return b"", "está dañada adentro del .zip"
    return (b"", f"pesa más de {MAX_FOTO // 1048576} MB") if len(data) > MAX_FOTO else (data, "")


@router.get(API)
async def api_estampas() -> Dict[str, Any]:
    return {"estampas": await _lista(), "max": MAX_ESTAMPAS, "dias": DIAS}


@router.post(API)
async def api_estampas_subir(request: Request) -> Dict[str, Any]:
    """El cuerpo del pedido es el archivo tal cual (un .zip o una foto); ?nombre= su nombre."""
    nombre = str(request.query_params.get("nombre") or "estampa")
    buf = bytearray()
    async for parte in request.stream():
        buf += parte
        if len(buf) > MAX_SUBIDA:
            raise HTTPException(413, f"El archivo pesa más de {MAX_SUBIDA // 1048576} MB: partilo en dos .zip.")
    data = bytes(buf)
    del buf
    if not data:
        raise HTTPException(400, "El archivo llegó vacío. Probá elegirlo de nuevo.")

    zf = None
    if data[:4] in (b"PK\x03\x04", b"PK\x05\x06"):
        try:
            zf = await asyncio.to_thread(zipfile.ZipFile, io.BytesIO(data))
        except Exception:
            raise HTTPException(400, "No pude abrir el .zip: está dañado o quedó a medio subir.")
    entradas: List[Any] = _entradas(zf) if zf else [None]
    if zf and not entradas:
        raise HTTPException(400, "El .zip no tiene fotos adentro.")

    agregadas, repetidas, omitidas = 0, 0, []
    async with _LOCK:
        lst = await _lista()
        por_id = {x["id"]: x for x in lst}
        for e in entradas:
            ruta = e.filename if e is not None else nombre
            foto, motivo = (await asyncio.to_thread(_leer, zf, e)) if e is not None else (data, "")
            ficha: Dict[str, Any] = {}
            if not motivo:
                ficha, motivo = await asyncio.to_thread(_mirar_foto, ruta, foto)
            if not motivo and ficha["id"] not in por_id and len(por_id) >= MAX_ESTAMPAS:
                motivo = f"ya hay {MAX_ESTAMPAS} estampas guardadas: borrá alguna"
            if not motivo and not await kv.set(
                    _k_foto(ficha["id"]),
                    {"mime": ficha["mime"], "b64": base64.b64encode(foto).decode()}, ttl=TTL):
                motivo = "no se pudo guardar"
            if motivo:
                omitidas.append({"nombre": _nombre(ruta), "motivo": motivo})
                continue
            if ficha["id"] in por_id:
                repetidas += 1
            else:
                agregadas += 1
            ficha["vence"] = int(time.time()) + TTL
            por_id[ficha["id"]] = ficha
        lst = sorted(por_id.values(), key=_orden)
        if (agregadas or repetidas) and not await _guardar_lista(lst):
            raise HTTPException(507, "No pude guardar las estampas. Probá de nuevo.")
    return {"agregadas": agregadas, "repetidas": repetidas, "omitidas": omitidas, "estampas": lst}


@router.get(API + "/{eid}/foto")
async def api_estampa_foto(eid: str) -> Response:
    d = await kv.get(_k_foto(eid)) if re.fullmatch(r"[0-9a-f]{16}", eid) else None
    if not isinstance(d, dict) or not d.get("b64"):
        raise HTTPException(404, "Esa estampa ya no está guardada: subila de nuevo.")
    return Response(content=base64.b64decode(d["b64"]), media_type=d.get("mime") or "image/jpeg",
                    headers={"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"})


@router.delete(API + "/{eid}")
async def api_estampa_borrar(eid: str) -> Dict[str, Any]:
    """Borra una estampa, o todas con 'todas'. No toca lo que ya está puesto en la zona de la prenda."""
    async with _LOCK:
        lst = await _lista()
        fuera = [x for x in lst if eid == "todas" or x["id"] == eid]
        quedan = [x for x in lst if x not in fuera]
        if fuera and not await _guardar_lista(quedan):
            raise HTTPException(507, "No pude borrar. Probá de nuevo.")
        for x in fuera:
            await kv.delete(_k_foto(x["id"]))
    return {"borradas": len(fuera), "estampas": quedan}
