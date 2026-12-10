#!/usr/bin/env python3
"""Assemble les pages : sources de src/ + polices de src/fonts/ et images de src/img/ intégrées en base64,
générateur de QR code de src/qr.js recopié dans chaque page.

Usage : python3 build.py
  src/page.html     ->  index.html           (Sérénia, le bipeur à l'hôpital)
  src/serenia.html  ->  serenia/index.html   (Sérénia, avant de partir aux urgences)
  src/site.html     ->  _vitrine/index.html  (Sérénia, le site vitrine de l'entreprise ; dossier non suivi par git :
                                             la page est publiée depuis le dépôt Serenia-sante/serenia-sante.github.io)
Chaque fichier produit est autonome (aucune requête externe).

Repères facultatifs dans une source :
  __IMG:equipe/nom.webp__  ->  image de src/img/ intégrée en base64
  /*__EN__*/               ->  contenu de src/<page>.en.js (traductions anglaises)
"""
import base64
import re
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
    ("src/site.html", "_vitrine/index.html", ["Outfit", "Caveat", "Share Tech Mono"]),
]


def font_face(family):
    weight, name = FONTS[family]
    b64 = base64.b64encode((ROOT / "src" / "fonts" / name).read_bytes()).decode()
    return (
        f"@font-face{{font-family:'{family}';font-style:normal;font-weight:{weight};"
        f"font-display:swap;src:url(data:font/woff2;base64,{b64}) format('woff2')}}"
    )


MIME = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg"}


def data_uri(name, mime=None):
    path = ROOT / "src" / "img" / name
    return f"data:{mime or MIME[path.suffix]};base64," + base64.b64encode(path.read_bytes()).decode()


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
    out = re.sub(r"__IMG:([\w./-]+)__", lambda m: data_uri(m.group(1)), out)
    if "/*__EN__*/" in out:
        out = out.replace("/*__EN__*/", (ROOT / src).with_suffix(".en.js").read_text(encoding="utf-8"))
    target = ROOT / dst
    target.parent.mkdir(exist_ok=True)
    target.write_text(out, encoding="utf-8")
    print(f"{dst} : {len(out.encode()) / 1024:.0f} Ko")
