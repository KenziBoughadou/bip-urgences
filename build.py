#!/usr/bin/env python3
"""Assemble index.html : src/page.html + polices de src/fonts/ intégrées en base64.

Usage : python3 build.py
Le fichier index.html produit est autonome (aucune requête externe).
"""
import base64
from pathlib import Path

ROOT = Path(__file__).parent
FONTS = [
    ("Inter", "400 700", "Inter.woff2"),
    ("Inter Tight", "500 800", "InterTight.woff2"),
    ("Share Tech Mono", "400", "ShareTechMono.woff2"),
]

css = []
for family, weight, name in FONTS:
    b64 = base64.b64encode((ROOT / "src" / "fonts" / name).read_bytes()).decode()
    css.append(
        f"@font-face{{font-family:'{family}';font-style:normal;font-weight:{weight};"
        f"font-display:swap;src:url(data:font/woff2;base64,{b64}) format('woff2')}}"
    )

page = (ROOT / "src" / "page.html").read_text(encoding="utf-8")
assert "/*__FONTS__*/" in page, "repère des polices introuvable dans src/page.html"
out = page.replace("/*__FONTS__*/", "\n".join(css))
(ROOT / "index.html").write_text(out, encoding="utf-8")
print(f"index.html : {len(out.encode()) / 1024:.0f} Ko")
