#!/usr/bin/env python3
"""Assemble les pages : sources de src/ + polices de src/fonts/ intégrées en base64.

Usage : python3 build.py
  src/page.html     ->  index.html           (Bip'Urgences, le bipeur à l'hôpital)
  src/serenia.html  ->  serenia/index.html   (Sérénia, avant de partir aux urgences)
Chaque fichier produit est autonome (aucune requête externe).
"""
import base64
from pathlib import Path

ROOT = Path(__file__).parent
FONTS = {
    "Geist": ("400 700", "Geist.woff2"),
    "Share Tech Mono": ("400", "ShareTechMono.woff2"),
    "Outfit": ("400 700", "Outfit.woff2"),
}
PAGES = [
    ("src/page.html", "index.html", ["Geist", "Share Tech Mono"]),
    ("src/serenia.html", "serenia/index.html", ["Outfit"]),
]


def font_face(family):
    weight, name = FONTS[family]
    b64 = base64.b64encode((ROOT / "src" / "fonts" / name).read_bytes()).decode()
    return (
        f"@font-face{{font-family:'{family}';font-style:normal;font-weight:{weight};"
        f"font-display:swap;src:url(data:font/woff2;base64,{b64}) format('woff2')}}"
    )


for src, dst, families in PAGES:
    page = (ROOT / src).read_text(encoding="utf-8")
    assert "/*__FONTS__*/" in page, f"repère des polices introuvable dans {src}"
    out = page.replace("/*__FONTS__*/", "\n".join(font_face(f) for f in families))
    target = ROOT / dst
    target.parent.mkdir(exist_ok=True)
    target.write_text(out, encoding="utf-8")
    print(f"{dst} : {len(out.encode()) / 1024:.0f} Ko")
