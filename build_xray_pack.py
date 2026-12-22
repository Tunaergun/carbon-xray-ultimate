#!/usr/bin/env python3
"""
Carbon X-Ray Ultimate & Carbon Fullbright Add-on Generator
Minecraft Java Edition (1.20.x - 1.21.x - 26.x+) uyumlu kaynak paketi ureticisi.

Mimari Ozellikler:
1. Blockstate Yönlendirmesi: Arazi bloklari yalnizca dunyada yerlestirildiginde gizlenir;
   envanter, sandik ve eldeki gorunumleri %100 normal kalir.
2. Sifir Siyah Ekran (Zero-Geometry Terrain): Gizlenen bloklar "elements": [] kullanir;
   alfa-seffaflik hatasi yuzunden siyahlasmaz ve FPS'i ciddi oranda artirir.
3. Anti-Cull + 3B Neon Kafes: Madenler 0.02px iceriden baslayan 3B neon cerceve ve
   cullface icermeyen cekirdek model kullanir; tas icinde gomuluyken bile her yuzu cizilir.
4. Kendinden Aydinlatma (light_emission: 15): Minecraft 1.21.2+ surumlerinde Gece Gorusu
   iksiri veya mod olmadan tum madenler karanlikta %100 parlak gorunur.
5. Ayri Fullbright Eklentisi: Magaralarin ve yapilarin tamamini aydinlatmak isteyenler icin
   opsiyonel Carbon-Fullbright-Addon.zip paketi de uretilir.
"""

from __future__ import annotations

import json
import math
import struct
import zipfile
import zlib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DIST_DIR = BASE_DIR / "dist"


# ---------------------------------------------------------------------------
# Saf Python PNG Üreticisi (Harici kütüphane gerektirmez, 32-bit RGBA PNG)
# ---------------------------------------------------------------------------
def encode_png_rgba(width: int, height: int, pixels: list[tuple[int, int, int, int]]) -> bytes:
    """(R, G, B, A) piksel listesinden standart 32-bit RGBA PNG baytlari uretir."""
    assert len(pixels) == width * height

    def png_chunk(chunk_type: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(chunk_type + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)

    raw_rows = bytearray()
    for y in range(height):
        raw_rows.append(0)  # Filter type 0 (None)
        row_start = y * width
        for x in range(width):
            r, g, b, a = pixels[row_start + x]
            raw_rows.extend((r & 255, g & 255, b & 255, a & 255))

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)  # 8-bit RGBA
    idat = zlib.compress(bytes(raw_rows), level=9)

    return (
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", ihdr)
        + png_chunk(b"IDAT", idat)
        + png_chunk(b"IEND", b"")
    )


def make_neon_texture(hex_color: str, size: int = 16) -> bytes:
    """Parlak cekirdekli ve canli kenarli 16x16 opak neon doku uretir."""
    hex_color = hex_color.lstrip("#")
    base_r = int(hex_color[0:2], 16)
    base_g = int(hex_color[2:4], 16)
    base_b = int(hex_color[4:6], 16)

    pixels: list[tuple[int, int, int, int]] = []
    center = (size - 1) / 2.0
    max_dist = center * math.sqrt(2.0)

    for y in range(size):
        for x in range(size):
            # Merkezde hafif beyazimsi parlama, kenarlarda doygun neon tonu
            dist = math.hypot(x - center, y - center) / max_dist
            glow = max(0.0, 1.0 - dist * 1.15) * 0.38
            edge_darken = 0.88 if (x in (0, size - 1) or y in (0, size - 1)) else 1.0

            r = min(255, int((base_r + (255 - base_r) * glow) * edge_darken))
            g = min(255, int((base_g + (255 - base_g) * glow) * edge_darken))
            b = min(255, int((base_b + (255 - base_b) * glow) * edge_darken))
            pixels.append((r, g, b, 255))

    return encode_png_rgba(size, size, pixels)


def make_solid_white_png(width: int, height: int) -> bytes:
    """OptiFine / Polytone uyumlu tam parlak (fullbright) lightmap PNG uretir."""
    return encode_png_rgba(width, height, [(255, 255, 255, 255)] * (width * height))


def make_pack_icon(accent_rgb: tuple[int, int, int], secondary_rgb: tuple[int, int, int]) -> bytes:
    """128x128 piksel-art tarzinda sik bir X-Ray kup + elmas kristali ikonu (pack.png) uretir."""
    size = 128
    pixels: list[tuple[int, int, int, int]] = []
    ar, ag, ab = accent_rgb
    sr, sg, sb = secondary_rgb

    for y in range(size):
        for x in range(size):
            # Koyu derin uzay / obsidyen arka plan + radyal parlama
            cx, cy = (x - 63.5) / 64.0, (y - 63.5) / 64.0
            rad = math.hypot(cx, cy)
            bg_glow = max(0.0, 1.0 - rad * 1.1)

            r = int(10 + 22 * bg_glow)
            g = int(12 + 34 * bg_glow)
            b = int(20 + 48 * bg_glow)

            # Dis izometrik / neon X-Ray cerceve (kare + kose diyagonalleri)
            in_outer_box = (14 <= x <= 113 and 14 <= y <= 113)
            on_outer_border = in_outer_box and (
                x in range(14, 20) or x in range(108, 114) or
                y in range(14, 20) or y in range(108, 114)
            )

            in_inner_box = (28 <= x <= 99 and 28 <= y <= 99)
            on_inner_border = in_inner_box and (
                x in range(28, 32) or x in range(96, 100) or
                y in range(28, 32) or y in range(96, 100)
            )

            # Kose baglanti cizgileri (3B tel kafes hissi)
            on_corner_strut = (
                (16 <= x <= 30 and 16 <= y <= 30 and abs(x - y) <= 2) or
                (97 <= x <= 111 and 97 <= y <= 111 and abs(x - y) <= 2) or
                (16 <= x <= 30 and 97 <= y <= 111 and abs((127 - x) - y) <= 2) or
                (97 <= x <= 111 and 16 <= y <= 30 and abs(x - (127 - y)) <= 2)
            )

            # Merkezde parlayan elmas / kristal ikonu (Manhattan mesafesiyle)
            manhattan = abs(x - 63.5) * 1.15 + abs(y - 63.5) * 0.92
            in_diamond = manhattan <= 25.0
            on_diamond_rim = 21.0 <= manhattan <= 25.0
            in_diamond_core = manhattan <= 11.0

            if in_diamond_core:
                r, g, b = min(255, ar + 110), min(255, ag + 110), min(255, ab + 110)
            elif on_diamond_rim:
                r, g, b = sr, sg, sb
            elif in_diamond:
                # Fasetli kristal gölgesi
                facet = 1.12 if (x < 64 and y < 64) else (0.85 if (x > 64 and y > 64) else 0.98)
                r = min(255, int(ar * facet))
                g = min(255, int(ag * facet))
                b = min(255, int(ab * facet))
            elif on_outer_border:
                r, g, b = ar, ag, ab
            elif on_inner_border or on_corner_strut:
                r, g, b = int(ar * 0.72), int(ag * 0.72), int(ab * 0.72)
            else:
                # Arka plan izgarasi (subtle X-Ray grid)
                if (x % 16 == 0 or y % 16 == 0) and 20 < x < 108 and 20 < y < 108:
                    r = min(255, r + 14)
                    g = min(255, g + 22)
                    b = min(255, b + 30)

            pixels.append((r, g, b, 255))

    return encode_png_rgba(size, size, pixels)


# ---------------------------------------------------------------------------
# Blok ve Renk Paleti Tanimlari
# ---------------------------------------------------------------------------
NEON_PALETTE: dict[str, str] = {
    "neon_diamond":     "#00F5FF",  # Elmas - Elektrik Camgobegi
    "neon_emerald":     "#00FF66",  # Zumrut - Parlak Yesil
    "neon_debris":      "#FF00CC",  # Antik Kalinti / Netherite - Neon Macenta
    "neon_gold":        "#FFD700",  # Altin / Ganimet - Parlak Altin Sarisi
    "neon_iron":        "#FFB07C",  # Demir - Sicak Gumus-Kayisi
    "neon_redstone":    "#FF2020",  # Kiziltas - Lazer Kirmizisi
    "neon_lapis":       "#2E6BFF",  # Lapis - Elektrik Mavisi
    "neon_copper":      "#FF7722",  # Bakir - Canli Turuncu
    "neon_quartz":      "#F0F8FF",  # Nether Kuvarsi - Buz Beyazi
    "neon_coal":        "#9AA8B8",  # Komur - Celik Grisi
    "neon_amethyst":    "#B84DFF",  # Ametist - Canli Mor
    "neon_budding":     "#F066FF",  # Tomurcuklanan Ametist - Parlak Pembe-Mor
    "neon_archaeology": "#00E5A3",  # Supheli Kum/Cakil & Sculk - Turkuaz
    "neon_hazard":      "#FFEE00",  # Spawner - Uyari Sarisi
    "neon_portal":      "#9D2BFF",  # Obsidyen / Aglayan Obsidyen - Portal Moru
    "neon_silverfish":  "#FF3366",  # Gumusbaligi Tuzak Bloklari - Kirmizi-Pembe
    "wire_bedrock":     "#3B4454",  # Katman Kayasi - Ince Koyu Cerceve
}

# Gizlenecek dogal arazi bloklari -> Kırma partikülü için garantili vanilla doku eşlemesi
HIDDEN_TERRAIN_GROUPS: dict[str, list[str]] = {
    "stone": [
        "stone",
        "granite",
        "diorite",
        "andesite",
        "calcite",
        "dripstone_block",
    ],
    "deepslate": [
        "deepslate",
        "tuff",
    ],
    "smooth_basalt": [
        "smooth_basalt",
        "basalt",
    ],
    "dirt": [
        "dirt",
        "grass_block",
        "coarse_dirt",
        "podzol",
        "mycelium",
        "rooted_dirt",
        "dirt_path",
        "farmland",
    ],
    "mud": [
        "mud",
        "muddy_mangrove_roots",
    ],
    "clay": [
        "clay",
    ],
    "moss_block": [
        "moss_block",
        "pale_moss_block",
    ],
    "sand": [
        "sand",
        "sandstone",
    ],
    "red_sand": [
        "red_sand",
        "red_sandstone",
    ],
    "gravel": [
        "gravel",
    ],
    "terracotta": [
        "terracotta",
        "white_terracotta",
        "orange_terracotta",
        "magenta_terracotta",
        "light_blue_terracotta",
        "yellow_terracotta",
        "lime_terracotta",
        "pink_terracotta",
        "gray_terracotta",
        "light_gray_terracotta",
        "cyan_terracotta",
        "purple_terracotta",
        "blue_terracotta",
        "brown_terracotta",
        "green_terracotta",
        "red_terracotta",
        "black_terracotta",
    ],
    "snow": [
        "snow_block",
        "snow",
    ],
    "ice": [
        "ice",
        "packed_ice",
        "blue_ice",
    ],
    "sculk": [
        "sculk",
        "sculk_vein",
    ],
    "netherrack": [
        "netherrack",
        "crimson_nylium",
        "warped_nylium",
        "nether_wart_block",
        "warped_wart_block",
        "blackstone",
    ],
    "soul_sand": [
        "soul_sand",
        "soul_soil",
    ],
    "end_stone": [
        "end_stone",
    ],
}

# Ici bos 3B tel-kafes bloklar (arkasini tam gosterir ama siniri belli eder)
WIREFRAME_ONLY_BLOCKS: list[tuple[str, str, int]] = [
    # (block_id, neon_tex_name, light_emission)
    ("bedrock", "wire_bedrock", 7),
    ("infested_stone", "neon_silverfish", 15),
    ("infested_deepslate", "neon_silverfish", 15),
    ("infested_cobblestone", "neon_silverfish", 15),
    ("infested_stone_bricks", "neon_silverfish", 15),
    ("infested_mossy_stone_bricks", "neon_silverfish", 15),
    ("infested_cracked_stone_bricks", "neon_silverfish", 15),
    ("infested_chiseled_stone_bricks", "neon_silverfish", 15),
]

# Tek dokulu (cube_all) parlayan hedef bloklar: (block_id, vanilla_tex, neon_tex)
HIGHLIGHTED_CUBE_ALL: list[tuple[str, str, str]] = [
    # Elmas
    ("diamond_ore", "diamond_ore", "neon_diamond"),
    ("deepslate_diamond_ore", "deepslate_diamond_ore", "neon_diamond"),
    ("diamond_block", "diamond_block", "neon_diamond"),
    # Zumrut
    ("emerald_ore", "emerald_ore", "neon_emerald"),
    ("deepslate_emerald_ore", "deepslate_emerald_ore", "neon_emerald"),
    ("emerald_block", "emerald_block", "neon_emerald"),
    # Netherite
    ("netherite_block", "netherite_block", "neon_debris"),
    # Altin
    ("gold_ore", "gold_ore", "neon_gold"),
    ("deepslate_gold_ore", "deepslate_gold_ore", "neon_gold"),
    ("nether_gold_ore", "nether_gold_ore", "neon_gold"),
    ("gilded_blackstone", "gilded_blackstone", "neon_gold"),
    ("raw_gold_block", "raw_gold_block", "neon_gold"),
    ("gold_block", "gold_block", "neon_gold"),
    # Demir
    ("iron_ore", "iron_ore", "neon_iron"),
    ("deepslate_iron_ore", "deepslate_iron_ore", "neon_iron"),
    ("raw_iron_block", "raw_iron_block", "neon_iron"),
    ("iron_block", "iron_block", "neon_iron"),
    # Kiziltas
    ("redstone_ore", "redstone_ore", "neon_redstone"),
    ("deepslate_redstone_ore", "deepslate_redstone_ore", "neon_redstone"),
    ("redstone_block", "redstone_block", "neon_redstone"),
    # Lapis
    ("lapis_ore", "lapis_ore", "neon_lapis"),
    ("deepslate_lapis_ore", "deepslate_lapis_ore", "neon_lapis"),
    ("lapis_block", "lapis_block", "neon_lapis"),
    # Bakir
    ("copper_ore", "copper_ore", "neon_copper"),
    ("deepslate_copper_ore", "deepslate_copper_ore", "neon_copper"),
    ("raw_copper_block", "raw_copper_block", "neon_copper"),
    # Kuvars
    ("nether_quartz_ore", "nether_quartz_ore", "neon_quartz"),
    # Komur
    ("coal_ore", "coal_ore", "neon_coal"),
    ("deepslate_coal_ore", "deepslate_coal_ore", "neon_coal"),
    ("coal_block", "coal_block", "neon_coal"),
    # Ametist
    ("amethyst_block", "amethyst_block", "neon_amethyst"),
    ("budding_amethyst", "budding_amethyst", "neon_budding"),
    # Zindan & Portal Hedefleri
    ("spawner", "spawner", "neon_hazard"),
    ("crying_obsidian", "crying_obsidian", "neon_portal"),
    ("obsidian", "obsidian", "neon_portal"),
]

# Ust/Alt/Yan dokusu farkli parlayan hedef bloklar: (block_id, side_tex, top_tex, bottom_tex, neon_tex)
HIGHLIGHTED_BOTTOM_TOP: list[tuple[str, str, str, str, str]] = [
    ("ancient_debris", "ancient_debris_side", "ancient_debris_top", "ancient_debris_top", "neon_debris"),
    ("barrel", "barrel_side", "barrel_top", "barrel_bottom", "neon_gold"),
    ("sculk_catalyst", "sculk_catalyst_side", "sculk_catalyst_top", "sculk_catalyst_bottom", "neon_archaeology"),
    ("bookshelf", "bookshelf", "oak_planks", "oak_planks", "neon_gold"),
]

# Arkeoloji (dusted=0..3 durumlarini koruyan ozel bloklar)
ARCHAEOLOGY_BLOCKS: list[tuple[str, str]] = [
    ("suspicious_sand", "neon_archaeology"),
    ("suspicious_gravel", "neon_archaeology"),
]


# ---------------------------------------------------------------------------
# 3B JSON Model Sablon Üreticileri
# ---------------------------------------------------------------------------
def make_all_faces(tex_var: str) -> dict[str, dict]:
    """Cullface icermeyen 6 yuz tanimi (gomulu madenlerin gizlenmesini engeller)."""
    face = {"uv": [0, 0, 16, 16], "texture": tex_var}
    return {
        "down": dict(face),
        "up": dict(face),
        "north": dict(face),
        "south": dict(face),
        "west": dict(face),
        "east": dict(face),
    }


def make_12_wireframe_bars(
    outer_min: float,
    inner_min: float,
    inner_max: float,
    outer_max: float,
    neon_var: str = "#neon",
    light_emission: int = 15,
) -> list[dict]:
    """Z-fighting (cakisma) yapmayan 12 ayrik 3B kenar cubugu uretir."""
    a, b, c, d = outer_min, inner_min, inner_max, outer_max
    coords = [
        # 4 X-ekseni cubugu (kose kupcukleri dahil)
        ([a, a, a], [d, b, b]),
        ([a, a, c], [d, b, d]),
        ([a, c, a], [d, d, b]),
        ([a, c, c], [d, d, d]),
        # 4 Z-ekseni cubugu (koseler haric)
        ([a, a, b], [b, b, c]),
        ([c, a, b], [d, b, c]),
        ([a, c, b], [b, d, c]),
        ([c, c, b], [d, d, c]),
        # 4 Y-ekseni dikey sutun (alt/ust haric)
        ([a, b, a], [b, c, b]),
        ([c, b, a], [d, c, b]),
        ([a, b, c], [b, c, d]),
        ([c, b, c], [d, c, d]),
    ]
    elements = []
    for frm, to in coords:
        elements.append(
            {
                "from": frm,
                "to": to,
                "shade": False,
                "light_emission": light_emission,
                "faces": make_all_faces(neon_var),
            }
        )
    return elements


def build_template_ore_all() -> dict:
    """Tek dokulu madenler icin: 0.75..15.25 ic cekirdek + 12 dis neon cerceve cubugu."""
    core = {
        "from": [0.75, 0.75, 0.75],
        "to": [15.25, 15.25, 15.25],
        "shade": False,
        "light_emission": 15,
        "faces": make_all_faces("#all"),
    }
    bars = make_12_wireframe_bars(0.02, 0.75, 15.25, 15.98, "#neon", 15)
    return {
        "ambientocclusion": False,
        "textures": {
            "particle": "#all",
        },
        "elements": [core, *bars],
    }


def build_template_ore_bottom_top() -> dict:
    """Ust/alt/yan dokulu maden/yapilar icin (Ancient Debris, Barrel, Sculk Catalyst, Bookshelf)."""
    core = {
        "from": [0.75, 0.75, 0.75],
        "to": [15.25, 15.25, 15.25],
        "shade": False,
        "light_emission": 15,
        "faces": {
            "down":  {"uv": [0, 0, 16, 16], "texture": "#bottom"},
            "up":    {"uv": [0, 0, 16, 16], "texture": "#top"},
            "north": {"uv": [0, 0, 16, 16], "texture": "#side"},
            "south": {"uv": [0, 0, 16, 16], "texture": "#side"},
            "west":  {"uv": [0, 0, 16, 16], "texture": "#side"},
            "east":  {"uv": [0, 0, 16, 16], "texture": "#side"},
        },
    }
    bars = make_12_wireframe_bars(0.02, 0.75, 15.25, 15.98, "#neon", 15)
    return {
        "ambientocclusion": False,
        "textures": {
            "particle": "#side",
        },
        "elements": [core, *bars],
    }


def build_wireframe_only_model(neon_tex: str, light_emission: int, thickness: float = 0.35) -> dict:
    """Ici tamamen bos 3B tel kafes modeli (Bedrock ve Silverfish tuzak bloklari icin)."""
    a = 0.02
    b = round(a + thickness, 3)
    d = 15.98
    c = round(d - thickness, 3)
    return {
        "ambientocclusion": False,
        "textures": {
            "particle": f"minecraft:block/xray/{neon_tex}",
            "neon": f"minecraft:block/xray/{neon_tex}",
        },
        "elements": make_12_wireframe_bars(a, b, c, d, "#neon", light_emission),
    }


def build_pack_mcmeta(description: str) -> dict:
    """Minecraft 1.21.9+ ve 26.1 - 26.4+ (Format 65 - 104+) yerel pack.mcmeta yapisi."""
    return {
        "pack": {
            "description": description,
            "min_format": [65, 0],
            "max_format": [200, 255],
        }
    }


def json_bytes(obj: dict) -> bytes:
    return (json.dumps(obj, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


# ---------------------------------------------------------------------------
# Ana Paket Derleyicileri
# ---------------------------------------------------------------------------
def generate_xray_pack(zip_path: Path) -> dict[str, int]:
    """Carbon-XRay-Ultimate.zip arsivini olusturur ve istatistik dondurur."""
    stats = {
        "hidden_blocks": 0,
        "highlighted_blocks": 0,
        "wireframe_blocks": 0,
        "textures": 0,
        "total_files": 0,
    }

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        def write_entry(arcname: str, content: bytes) -> None:
            zf.writestr(arcname, content)
            stats["total_files"] += 1

        # 1. pack.mcmeta ve pack.png
        write_entry(
            "pack.mcmeta",
            json_bytes(build_pack_mcmeta("§b§lCarbon X-Ray Ultimate §7| §f3B Neon Maden & Yapi Bulucu")),
        )
        write_entry("pack.png", make_pack_icon((0, 245, 255), (0, 255, 128)))

        # 2. 16x16 Neon dokular + OptiFine/Polytone Fullbright Lightmap dokulari
        for tex_name, hex_color in NEON_PALETTE.items():
            write_entry(
                f"assets/minecraft/textures/block/xray/{tex_name}.png",
                make_neon_texture(hex_color, 16),
            )
            stats["textures"] += 1

        white_lightmap = make_solid_white_png(16, 32)
        for world_lm in ("world0.png", "world-1.png", "world1.png"):
            write_entry(f"assets/minecraft/optifine/lightmap/{world_lm}", white_lightmap)
            stats["textures"] += 1

        # 3. 3B Neon Cevher Sablon Modelleri
        write_entry(
            "assets/minecraft/models/block/xray/template_ore_all.json",
            json_bytes(build_template_ore_all()),
        )
        write_entry(
            "assets/minecraft/models/block/xray/template_ore_bottom_top.json",
            json_bytes(build_template_ore_bottom_top()),
        )

        # 4. Gizlenen Arazi Bloklari (Envanterde gorunur kalmasi icin sadece blockstates yonlendirilir!)
        for particle_tex, block_ids in HIDDEN_TERRAIN_GROUPS.items():
            hidden_model_rel = f"block/xray/hidden/{particle_tex}"
            write_entry(
                f"assets/minecraft/models/{hidden_model_rel}.json",
                json_bytes(
                    {
                        "ambientocclusion": False,
                        "textures": {
                            "particle": f"minecraft:block/{particle_tex}",
                        },
                        "elements": [],
                    }
                ),
            )
            for block_id in block_ids:
                # Kosulsuz multipart: snowy, axis, facing, layers, moisture vb. TUM durumlari yakalar!
                write_entry(
                    f"assets/minecraft/blockstates/{block_id}.json",
                    json_bytes(
                        {
                            "multipart": [
                                {
                                    "apply": {
                                        "model": f"minecraft:{hidden_model_rel}",
                                    }
                                }
                            ]
                        }
                    ),
                )
                stats["hidden_blocks"] += 1

        # 5. Ici Bos Tel-Kafes Bloklar (Bedrock & Silverfish Tuzaklari)
        for block_id, neon_tex, emission in WIREFRAME_ONLY_BLOCKS:
            thickness = 0.28 if block_id == "bedrock" else 0.42
            model_rel = f"block/xray/wire/{block_id}"
            write_entry(
                f"assets/minecraft/models/{model_rel}.json",
                json_bytes(build_wireframe_only_model(neon_tex, emission, thickness)),
            )
            write_entry(
                f"assets/minecraft/blockstates/{block_id}.json",
                json_bytes(
                    {
                        "multipart": [
                            {
                                "apply": {
                                    "model": f"minecraft:{model_rel}",
                                }
                            }
                        ]
                    }
                ),
            )
            stats["wireframe_blocks"] += 1

        # 6. Parlayan Tek Dokulu Maden ve Hedef Bloklar
        for block_id, vanilla_tex, neon_tex in HIGHLIGHTED_CUBE_ALL:
            model_rel = f"block/xray/target/{block_id}"
            write_entry(
                f"assets/minecraft/models/{model_rel}.json",
                json_bytes(
                    {
                        "parent": "minecraft:block/xray/template_ore_all",
                        "textures": {
                            "all": f"minecraft:block/{vanilla_tex}",
                            "neon": f"minecraft:block/xray/{neon_tex}",
                        },
                    }
                ),
            )
            write_entry(
                f"assets/minecraft/blockstates/{block_id}.json",
                json_bytes(
                    {
                        "multipart": [
                            {
                                "apply": {
                                    "model": f"minecraft:{model_rel}",
                                }
                            }
                        ]
                    }
                ),
            )
            stats["highlighted_blocks"] += 1

        # 7. Parlayan Cok Yuzlu Bloklar (Ancient Debris, Barrel, Sculk Catalyst, Bookshelf)
        for block_id, side_tex, top_tex, bottom_tex, neon_tex in HIGHLIGHTED_BOTTOM_TOP:
            model_rel = f"block/xray/target/{block_id}"
            write_entry(
                f"assets/minecraft/models/{model_rel}.json",
                json_bytes(
                    {
                        "parent": "minecraft:block/xray/template_ore_bottom_top",
                        "textures": {
                            "side": f"minecraft:block/{side_tex}",
                            "top": f"minecraft:block/{top_tex}",
                            "bottom": f"minecraft:block/{bottom_tex}",
                            "neon": f"minecraft:block/xray/{neon_tex}",
                        },
                    }
                ),
            )
            write_entry(
                f"assets/minecraft/blockstates/{block_id}.json",
                json_bytes(
                    {
                        "multipart": [
                            {
                                "apply": {
                                    "model": f"minecraft:{model_rel}",
                                }
                            }
                        ]
                    }
                ),
            )
            stats["highlighted_blocks"] += 1

        # 8. Arkeoloji Bloklari (Fircalama asamalari dusted=0..3 korunarak!)
        for block_id, neon_tex in ARCHAEOLOGY_BLOCKS:
            variants: dict[str, dict] = {}
            for stage in range(4):
                model_rel = f"block/xray/target/{block_id}_{stage}"
                write_entry(
                    f"assets/minecraft/models/{model_rel}.json",
                    json_bytes(
                        {
                            "parent": "minecraft:block/xray/template_ore_all",
                            "textures": {
                                "all": f"minecraft:block/{block_id}_{stage}",
                                "neon": f"minecraft:block/xray/{neon_tex}",
                            },
                        }
                    ),
                )
                variants[f"dusted={stage}"] = {"model": f"minecraft:{model_rel}"}

            write_entry(
                f"assets/minecraft/blockstates/{block_id}.json",
                json_bytes({"variants": variants}),
            )
            stats["highlighted_blocks"] += 1

    return stats


def generate_fullbright_addon(zip_path: Path) -> None:
    """Magaralarin, yapilarin ve suyun tamamini aydinlatan opsiyonel Fullbright paketi."""
    lightmap_fsh = (
        "#version 150\n\n"
        "out vec4 fragColor;\n\n"
        "void main() {\n"
        "    fragColor = vec4(1.0, 1.0, 1.0, 1.0);\n"
        "}\n"
    ).encode("utf-8")

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        zf.writestr(
            "pack.mcmeta",
            json_bytes(build_pack_mcmeta("§e§lCarbon Fullbright §7| §fTam Karanlik Aydinlatici (1.21.2+)")),
        )
        zf.writestr("pack.png", make_pack_icon((255, 215, 0), (255, 140, 0)))
        zf.writestr("assets/minecraft/shaders/core/lightmap.fsh", lightmap_fsh)

        white_lightmap = make_solid_white_png(16, 32)
        for world_lm in ("world0.png", "world-1.png", "world1.png"):
            zf.writestr(f"assets/minecraft/optifine/lightmap/{world_lm}", white_lightmap)


def main() -> None:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    xray_zip = DIST_DIR / "Carbon-XRay-Ultimate.zip"
    fullbright_zip = DIST_DIR / "Carbon-Fullbright-Addon.zip"

    stats = generate_xray_pack(xray_zip)
    generate_fullbright_addon(fullbright_zip)

    print("=== Carbon X-Ray Paket Uretimi Tamamlandi ===")
    print(f"Ana Paket       : {xray_zip} ({xray_zip.stat().st_size:,} bayt)")
    print(f"Fullbright Paket: {fullbright_zip} ({fullbright_zip.stat().st_size:,} bayt)")
    print(f"Gizlenen Blok   : {stats['hidden_blocks']}")
    print(f"Parlayan Hedef  : {stats['highlighted_blocks']}")
    print(f"Tel-Kafes Blok  : {stats['wireframe_blocks']}")
    print(f"Uretilen Doku   : {stats['textures']}")
    print(f"Toplam Dosya    : {stats['total_files']}")


if __name__ == "__main__":
    main()
