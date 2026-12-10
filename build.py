#!/usr/bin/env python3
"""Assemble les pages : sources de src/ + polices de src/fonts/ et logo de src/img/ intégrés en base64,
générateur de QR code de src/qr.js recopié dans chaque page.

Usage : python3 build.py
  src/page.html     ->  index.html           (Sérénia, le bipeur à l'hôpital)
  src/serenia.html  ->  serenia/index.html   (Sérénia, avant de partir aux urgences)
  src/site.html     ->  site/index.html      (Sérénia, le site vitrine de l'entreprise)
Chaque fichier produit est autonome (aucune requête externe).
"""
import base64
from pathlib import Path

ROOT = Path(__file__).parent
FONTS = {
    "Geist": ("400 700", "Geist.woff2"),
    "Share Tech Mono": ("400", "ShareTechMono.woff2"),
    "Outfit": ("400 700", "Outfit.woff2"),
    "Caveat": ("400 700", "Caveat.woff2"),
}
PAGES = [
    ("src/page.html", "index.html", ["Geist", "Share Tech Mono"]),
    ("src/serenia.html", "serenia/index.html", ["Outfit"]),
    ("src/site.html", "site/index.html", ["Outfit", "Caveat", "Share Tech Mono"]),
]


def font_face(family):
    weight, name = FONTS[family]
    b64 = base64.b64encode((ROOT / "src" / "fonts" / name).read_bytes()).decode()
    return (
        f"@font-face{{font-family:'{family}';font-style:normal;font-weight:{weight};"
        f"font-display:swap;src:url(data:font/woff2;base64,{b64}) format('woff2')}}"
    )


def data_uri(name, mime):
    return f"data:{mime};base64," + base64.b64encode((ROOT / "src" / "img" / name).read_bytes()).decode()


LOGO_CSS = f".logo{{background:url({data_uri('logo.webp', 'image/webp')}) center/contain no-repeat}}"
ICON = data_uri("logo-icon.png", "image/png")

for src, dst, families in PAGES:
    page = (ROOT / src).read_text(encoding="utf-8")
    assert "/*__FONTS__*/" in page, f"repère des polices introuvable dans {src}"
    for mark in ("/*__LOGO__*/", "__ICON__", "/*__QR__*/"):
        assert mark in page, f"repère {mark} introuvable dans {src}"
    out = page.replace("/*__FONTS__*/", "\n".join(font_face(f) for f in families))
    out = out.replace("/*__LOGO__*/", LOGO_CSS).replace("__ICON__", ICON)
    out = out.replace("/*__QR__*/", (ROOT / "src" / "qr.js").read_text(encoding="utf-8"))
    target = ROOT / dst
    target.parent.mkdir(exist_ok=True)
    target.write_text(out, encoding="utf-8")
    print(f"{dst} : {len(out.encode()) / 1024:.0f} Ko")
