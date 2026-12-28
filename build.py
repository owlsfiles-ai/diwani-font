#!/usr/bin/env python3
"""
Build "Diwani Hur" (ديواني حُرّ) — a free, OFL-1.1 Arabic display font with
diwani-inspired proportions, derived by original outline transformations
from the OFL-licensed Amiri font (no proprietary font is copied).

Transformations (all original, applied programmatically to Amiri outlines):
  * horizontal compression        -> the dense, intertwined diwani texture
  * ascenders bend backwards      -> x shifts left quadratically with height,
                                     like the hooked, curving diwani ascenders
  * a gentle back-slant (shear)   -> flowing, cursive lean
  * ascenders shortened, bowls/descenders deepened -> compact line, deep cups
  * advances + GPOS anchors/values transformed with the outlines, so marks,
    dots and cursive attachment stay registered.

Honest limit: this is a diwani-*inspired* derivative of a naskh design, not a
redrawing by a master calligrapher and not a full traditional diwani with
hand-drawn stacked ligatures. See README.md.

Usage:  python3 build.py [--fetch]
Requires: fonttools (+ brotli for woff2), Pillow with libraqm for specimen.
"""
import math
import os
import sys
import urllib.request

from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "fonts")
SPECIMEN = os.path.join(ROOT, "specimen")
UPSTREAM = "https://raw.githubusercontent.com/google/fonts/main/ofl/amiri/"
SOURCES = ["Amiri-Regular.ttf", "Amiri-Bold.ttf", "OFL.txt"]

VERSION = "1.100"
COPYRIGHT = (
    "Copyright 2010-2022 The Amiri Project Authors (https://github.com/aliftype/amiri). "
    "Modifications Copyright 2026 The Diwani Hur Project Authors "
    "(https://github.com/owlsfiles-ai/diwani-font)."
)
LICENSE = (
    "This Font Software is licensed under the SIL Open Font License, Version 1.1. "
    "This license is available with a FAQ at: https://openfontlicense.org"
)


def fetch():
    os.makedirs(SRC, exist_ok=True)
    for name in SOURCES:
        dst = os.path.join(SRC, name)
        if not os.path.exists(dst):
            print(f"fetching {name} ...")
            urllib.request.urlretrieve(UPSTREAM + name, dst)


class Transform:
    """Diwani-inspired outline warp. Units are font units (upem=1000)."""

    def __init__(self, compress, slant, bend, asc, desc):
        self.compress = compress  # horizontal scale (<1 = denser)
        self.slant = slant        # x -= slant*y  (back-slant of ascenders)
        self.bend = bend          # x -= bend*y^2/1000 for y>0 (hooked tops)
        self.asc = asc            # y scale above baseline
        self.desc = desc          # y scale below baseline (deep bowls)

    def point(self, x, y):
        nx = self.compress * x - self.slant * y
        if y > 0:
            nx -= self.bend * (y * y) / 1000.0
        else:
            # descender tails sweep forward (to the left in RTL flow end)
            nx -= self.bend * 0.35 * (y * y) / 1000.0
        ny = y * (self.asc if y >= 0 else self.desc)
        return nx, ny

    def dx(self, v):   # an x *distance* (advance / placement)
        return self.compress * v

    def dy(self, v):   # a y *distance*
        return v * self.asc


# Four visibly distinct cuts, all OFL, from the same Amiri masters:
#  * Diwani Hur (عادي)      readable everyday diwani: mild compression/bend
#  * Diwani Hur Jali (جلي)  dense stacked display form: bold master, hard
#                           compression, deep bowls, strongly hooked tops
#  * Diwani Hur Rafie (رفيع) thin elegant cut: regular master, tall ascenders
#  * Diwani Hur Sari (سريع)  fast cursive cut: strong back-slant, low line
STYLES = [
    # src, family, style, arabic family, transform
    ("Amiri-Regular.ttf", "Diwani Hur", "Regular", "ديواني حُرّ",
     Transform(compress=0.86, slant=0.05, bend=0.09, asc=0.95, desc=1.13)),
    ("Amiri-Bold.ttf", "Diwani Hur", "Bold", "ديواني حُرّ",
     Transform(compress=0.86, slant=0.05, bend=0.09, asc=0.95, desc=1.13)),
    ("Amiri-Bold.ttf", "Diwani Hur Jali", "Bold", "ديواني حُرّ جلي",
     Transform(compress=0.68, slant=0.14, bend=0.26, asc=0.86, desc=1.30)),
    ("Amiri-Regular.ttf", "Diwani Hur Rafie", "Regular", "ديواني حُرّ رفيع",
     Transform(compress=0.76, slant=0.12, bend=0.24, asc=0.99, desc=1.18)),
    ("Amiri-Regular.ttf", "Diwani Hur Sari", "Regular", "ديواني حُرّ سريع",
     Transform(compress=0.82, slant=0.17, bend=0.18, asc=0.88, desc=1.22)),
]


def warp_glyphs(font, tr):
    glyf = font["glyf"]
    for name in font.getGlyphOrder():
        glyph = glyf[name]
        if glyph.numberOfContours == 0:
            continue
        if glyph.isComposite():
            for comp in glyph.components:
                comp.x, comp.y = (round(v) for v in tr.point(comp.x, comp.y))
        else:
            coords, end_pts, flags = glyph.getCoordinates(glyf)
            from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
            glyph.coordinates = GlyphCoordinates(
                [tuple(round(v) for v in tr.point(x, y)) for x, y in coords])
            glyph.endPtsOfContours = list(end_pts)
            glyph.flags = bytearray(flags)
    for name in font.getGlyphOrder():
        glyph = glyf[name]
        if glyph.numberOfContours != 0:
            glyph.recalcBounds(glyf)


def warp_gpos(obj, tr, seen=None):
    """Recursively transform GPOS anchors and value records in place."""
    if seen is None:
        seen = set()
    if id(obj) in seen:
        return
    seen.add(id(obj))
    # Anchor tables carry absolute X/Y.
    if hasattr(obj, "X") and hasattr(obj, "Y") and obj.__class__.__name__ == "Anchor":
        obj.X, obj.Y = (round(v) for v in tr.point(obj.X, obj.Y))
        return
    # ValueRecords carry distances.
    if obj.__class__.__name__ == "ValueRecord":
        for attr in ("XPlacement", "XAdvance"):
            if getattr(obj, attr, None):
                setattr(obj, attr, round(tr.dx(getattr(obj, attr))))
        for attr in ("YPlacement", "YAdvance"):
            if getattr(obj, attr, None):
                setattr(obj, attr, round(tr.dy(getattr(obj, attr))))
        return
    for value in vars(obj).values() if hasattr(obj, "__dict__") else []:
        if isinstance(value, (list, tuple)):
            for item in value:
                if hasattr(item, "__dict__"):
                    warp_gpos(item, tr, seen)
        elif hasattr(value, "__dict__"):
            warp_gpos(value, tr, seen)


def rename(font, family, style, family_ar, bold):
    ps_family = family.replace(" ", "")
    ps_name = f"{ps_family}-{style}"
    full = f"{family} {style}" if style != "Regular" else family
    full_ar = f"{family_ar} عريض" if style == "Bold" else family_ar
    name = font["name"]
    # Drop every inherited record, then write a clean set (en + ar).
    name.names = []
    records = {
        0: COPYRIGHT,
        1: family,
        2: style,
        3: f"{VERSION};OWLS;{ps_name}",
        4: full,
        5: f"Version {VERSION}",
        6: ps_name,
        7: "Diwani-inspired derivative of Amiri (OFL 1.1); see README.md",
        8: "owlsfiles-ai",
        9: "The Diwani Hur Project Authors; original design: The Amiri Project Authors",
        11: "https://github.com/owlsfiles-ai/diwani-font",
        12: "https://github.com/aliftype/amiri",
        13: LICENSE,
        14: "https://openfontlicense.org",
        16: family,
        17: style,
    }
    for nid, text in records.items():
        name.setName(text, nid, 3, 1, 0x409)   # Windows, Unicode BMP, en-US
        name.setName(text, nid, 1, 0, 0)       # Macintosh, Roman, en
    for nid, text in {1: family_ar, 4: full_ar, 16: family_ar}.items():
        name.setName(text, nid, 3, 1, 0x401)   # Windows, ar-SA
    os2 = font["OS/2"]
    os2.achVendID = "OWLS"
    os2.fsType = 0  # installable embedding: documents, web, apps, commercial
    os2.usWeightClass = 700 if bold else 400
    if bold:
        os2.fsSelection = (os2.fsSelection | 0x20) & ~0x40
        font["head"].macStyle |= 0x01
    else:
        os2.fsSelection = (os2.fsSelection | 0x40) & ~0x20
        font["head"].macStyle &= ~0x01
    os2.fsSelection &= ~0x01  # not italic


def build_one(src, family, style, family_ar, tr):
    font = TTFont(os.path.join(SRC, src))
    bold = style == "Bold"
    warp_glyphs(font, tr)
    if "GPOS" in font:
        warp_gpos(font["GPOS"].table, tr)
    # Advances + left side bearings.
    hmtx = font["hmtx"]
    glyf = font["glyf"]
    for name in font.getGlyphOrder():
        adv, _lsb = hmtx[name]
        glyph = glyf[name]
        lsb = glyph.xMin if glyph.numberOfContours != 0 else 0
        hmtx[name] = (round(tr.dx(adv)), lsb)
    # Vertical metrics follow the warp.
    hhea = font["hhea"]
    hhea.ascender = round(hhea.ascender * tr.asc)
    hhea.descender = round(hhea.descender * tr.desc)
    hhea.advanceWidthMax = max(a for a, _ in hmtx.metrics.values())
    os2 = font["OS/2"]
    os2.sTypoAscender = round(os2.sTypoAscender * tr.asc)
    os2.sTypoDescender = round(os2.sTypoDescender * tr.desc)
    os2.usWinAscent = round(os2.usWinAscent * tr.asc)
    os2.usWinDescent = round(os2.usWinDescent * tr.desc)
    os2.sCapHeight = round(getattr(os2, "sCapHeight", 700) * tr.asc)
    os2.sxHeight = round(getattr(os2, "sxHeight", 500) * tr.asc)
    # Hinting bytecode was written for the unwarped outlines: drop it rather
    # than ship instructions that fight the new shapes.
    for tag in ("prep", "fpgm", "cvt ", "DSIG"):
        if tag in font:
            del font[tag]
    font["head"].glyphDataFormat = 0
    rename(font, family, style, family_ar, bold)
    font.recalcBBoxes = True
    os.makedirs(OUT, exist_ok=True)
    base = f"{family.replace(' ', '')}-{style}"
    ttf = os.path.join(OUT, base + ".ttf")
    font.flavor = None
    font.save(ttf)
    font.flavor = "woff2"
    woff2 = os.path.join(OUT, base + ".woff2")
    font.save(woff2)
    print(f"built {base}.ttf / .woff2  glyphs={len(font.getGlyphOrder())}")
    return ttf


def specimen(ttfs):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1800, 1350
    img = Image.new("RGB", (W, H), (250, 246, 238))
    d = ImageDraw.Draw(img)
    ink, accent = (38, 32, 26), (146, 64, 14)
    lines = [
        (ttfs[1], 120, "بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ"),
        (ttfs[0], 92, "الخطُّ الديوانيُّ خطُّ الدواوينِ والفرمانات"),
        (ttfs[2], 104, "ديواني حُرّ — جليّ الديواني"),
        (ttfs[0], 62, "ا ب ت ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ف ق ك ل م ن هـ و ي"),
        (ttfs[1], 84, "في التأني السلامةُ وفي العجلةِ الندامةُ ١٢٣٤٥"),
        (ttfs[0], 64, "Diwani Hur — free Arabic display font (OFL 1.1) 0123456789"),
    ]
    y = 70
    d.text((W - 90, y), "ديواني حُرّ", font=ImageFont.truetype(ttfs[2], 44),
           fill=accent, anchor="ra", direction="rtl", language="ar")
    y += 110
    for path, size, text in lines:
        f = ImageFont.truetype(path, size)
        rtl = any("\u0600" <= c <= "\u06ff" for c in text)
        if rtl:
            d.text((W - 90, y), text, font=f, fill=ink, anchor="ra",
                   direction="rtl", language="ar")
        else:
            d.text((90, y), text, font=f, fill=ink, anchor="la")
        y += int(size * 1.85)
    os.makedirs(SPECIMEN, exist_ok=True)
    out = os.path.join(SPECIMEN, "specimen.png")
    img.save(out)
    print("specimen:", out)


def comparison(ttfs):
    """Same phrase in every cut, labelled — the visible-difference proof."""
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1900, 1620
    img = Image.new("RGB", (W, H), (250, 246, 238))
    d = ImageDraw.Draw(img)
    ink, accent, muted = (38, 32, 26), (146, 64, 14), (120, 105, 88)
    phrase = "الخطُّ الديوانيُّ خطُّ الدواوينِ والفرماناتِ السلطانية"
    rows = [
        (ttfs[0], "عادي — Diwani Hur Regular"),
        (ttfs[1], "عادي عريض — Diwani Hur Bold"),
        (ttfs[2], "جلي — Diwani Hur Jali Bold (كثيف مكدّس)"),
        (ttfs[3], "رفيع — Diwani Hur Rafie (نحيف طويل الصواعد)"),
        (ttfs[4], "سريع — Diwani Hur Sari (ميل شديد)"),
    ]
    y = 60
    d.text((W - 90, y), "مقارنة نسخ ديواني حُرّ — الجملة نفسها بكل نسخة",
           font=ImageFont.truetype(ttfs[1], 52), fill=accent, anchor="ra",
           direction="rtl", language="ar")
    y += 130
    for path, label in rows:
        d.text((W - 90, y), label, font=ImageFont.truetype(ttfs[0], 40),
               fill=muted, anchor="ra", direction="rtl", language="ar")
        y += 62
        d.text((W - 90, y), phrase, font=ImageFont.truetype(path, 88),
               fill=ink, anchor="ra", direction="rtl", language="ar")
        y += 208
        d.line([(90, y - 28), (W - 90, y - 28)], fill=(220, 208, 188), width=2)
    out = os.path.join(SPECIMEN, "comparison.png")
    img.save(out)
    print("comparison:", out)


def main():
    if "--fetch" in sys.argv or not os.path.exists(os.path.join(SRC, SOURCES[0])):
        fetch()
    ttfs = [build_one(*s) for s in STYLES]
    specimen(ttfs)
    comparison(ttfs)


if __name__ == "__main__":
    main()
