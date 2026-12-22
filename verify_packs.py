#!/usr/bin/env python3
"""Üretilen Minecraft kaynak paketi ZIP arşivlerini uçtan uca doğrular."""

from __future__ import annotations

import json
import struct
import zipfile
import zlib
from pathlib import Path

DIST_DIR = Path(__file__).resolve().parent / "dist"


def verify_png(data: bytes, expected_w: int | None = None, expected_h: int | None = None) -> None:
    assert data.startswith(b"\x89PNG\r\n\x1a\n"), "Gecersiz PNG imzasi"
    pos = 8
    idat_buf = bytearray()
    w = h = None
    seen_iend = False
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        cdata = data[pos + 8:pos + 8 + length]
        crc_actual = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])[0]
        crc_calc = zlib.crc32(ctype + cdata) & 0xFFFFFFFF
        assert crc_actual == crc_calc, f"PNG CRC hatasi: {ctype}"
        if ctype == b"IHDR":
            w, h, bit_depth, color_type, *_ = struct.unpack(">IIBBBBB", cdata)
            assert bit_depth == 8 and color_type == 6, "32-bit RGBA PNG bekleniyordu"
        elif ctype == b"IDAT":
            idat_buf.extend(cdata)
        elif ctype == b"IEND":
            seen_iend = True
        pos += 12 + length

    assert seen_iend and w is not None and h is not None, "Eksik PNG chunk"
    if expected_w is not None:
        assert (w, h) == (expected_w, expected_h), f"Boyut hatasi: {(w, h)} != {(expected_w, expected_h)}"
    raw = zlib.decompress(bytes(idat_buf))
    assert len(raw) == h * (1 + w * 4), "PNG piksel verisi uzunlugu hatali"


def boxes_overlap_3d(a_from: list[float], a_to: list[float], b_from: list[float], b_to: list[float]) -> bool:
    eps = 1e-6
    return all(
        max(a_from[i], b_from[i]) < min(a_to[i], b_to[i]) - eps
        for i in range(3)
    )


def verify_zip(zip_path: Path, is_xray: bool) -> None:
    assert zip_path.exists(), f"ZIP bulunamadi: {zip_path}"
    with zipfile.ZipFile(zip_path, "r") as zf:
        names = zf.namelist()
        assert len(names) == len(set(names)), "ZIP icinde mukerrer dosya yolu var!"
        assert all("\\" not in n for n in names), "ZIP icinde ters egik cizgi (\\) var!"
        assert "pack.mcmeta" in names, "pack.mcmeta kok dizinde degil!"
        assert "pack.png" in names, "pack.png kok dizinde degil!"

        # pack.png dogrula
        verify_png(zf.read("pack.png"), 128, 128)

        # Tum JSON dosyalarini parse et
        jsons: dict[str, dict] = {}
        for n in names:
            if n.endswith(".json") or n == "pack.mcmeta":
                raw = zf.read(n)
                assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM olmamali: {n}"
                jsons[n] = json.loads(raw.decode("utf-8"))

        # Tum PNG dokularini dogrula
        for n in names:
            if n.endswith(".png") and n != "pack.png":
                if "/optifine/lightmap/" in n:
                    verify_png(zf.read(n), 16, 32)
                else:
                    verify_png(zf.read(n), 16, 16)

        if not is_xray:
            assert "assets/minecraft/shaders/core/lightmap.fsh" in names
            return

        # Blockstate -> Model referanslarini dogrula
        for n, data in jsons.items():
            if n.startswith("assets/minecraft/blockstates/"):
                refs = []
                if "multipart" in data:
                    for part in data["multipart"]:
                        refs.append(part["apply"]["model"])
                elif "variants" in data:
                    for var in data["variants"].values():
                        refs.append(var["model"])
                assert refs, f"Bos blockstate: {n}"
                for ref in refs:
                    assert ref.startswith("minecraft:"), f"Namespace eksik: {ref}"
                    rel = ref.split(":", 1)[1]
                    model_path = f"assets/minecraft/models/{rel}.json"
                    assert model_path in jsons, f"Eksik model referansi: {model_path} ({n})"

        # Modellerdeki parent, ozel xray dokulari ve 3B cakisma kontrolu
        for n, data in jsons.items():
            if n.startswith("assets/minecraft/models/"):
                if "parent" in data:
                    parent = data["parent"].split(":", 1)[1]
                    assert f"assets/minecraft/models/{parent}.json" in jsons, f"Eksik parent: {parent}"
                for tex_val in data.get("textures", {}).values():
                    if tex_val.startswith("minecraft:block/xray/"):
                        t_rel = tex_val.split(":", 1)[1]
                        t_path = f"assets/minecraft/textures/{t_rel}.png"
                        assert t_path in names, f"Eksik ozel doku: {t_path} ({n})"
                elements = data.get("elements", [])
                for idx, el in enumerate(elements):
                    frm, to = el["from"], el["to"]
                    for axis in range(3):
                        assert 0.0 <= frm[axis] < to[axis] <= 16.0, f"Sinir hatasi: {n} el#{idx}"
                    for jdx in range(idx + 1, len(elements)):
                        other = elements[jdx]
                        assert not boxes_overlap_3d(frm, to, other["from"], other["to"]), (
                            f"3B Z-fighting cakismasi tespit edildi: {n} el#{idx} vs el#{jdx}"
                        )


def main() -> None:
    verify_zip(DIST_DIR / "Carbon-XRay-Ultimate.zip", is_xray=True)
    verify_zip(DIST_DIR / "Carbon-Fullbright-Addon.zip", is_xray=False)
    print("DOGRULAMA BASARILI: Tum ZIP yapisi, JSON referanslari, PNG CRC'leri ve 3B geometriler %100 hatasiz!")


if __name__ == "__main__":
    main()
