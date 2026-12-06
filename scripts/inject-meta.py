#!/usr/bin/env python3
"""Injeta metadados de compartilhamento e o link da pagina "Sobre" no jogo.

Uso:
    python3 scripts/inject-meta.py                # URLs relativas
    python3 scripts/inject-meta.py https://dominio  # URLs absolutas (canonical/og)

O codigo do jogo nao e alterado: apenas o <head> e o cartao de lancamento
recebem os elementos do site.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "public" / "index.html"
IMAGE = "/capa.jpg"

TITLE = "RRT 3D — Cidade de Prazeres"
DESCRIPTION = (
    "Jogo 3D de cidade aberta no navegador: explore a cidade, dirija, monte sua "
    "gangue, cumpra missões e jogue online com amigos."
)

FAVICON = (
    "data:image/svg+xml,"
    "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
    "%3Crect width='64' height='64' rx='14' fill='%230d0f1a'/%3E"
    "%3Ctext x='32' y='45' font-family='monospace' font-size='30' font-weight='bold' "
    "text-anchor='middle' fill='%23ff3d71'%3ERRT%3C/text%3E%3C/svg%3E"
)


def build_meta(origin: str) -> str:
    image = f"{origin}{IMAGE}" if origin else IMAGE
    canonical = f'<link rel="canonical" href="{origin}/">\n' if origin else ""
    og_url = f'<meta property="og:url" content="{origin}/">\n' if origin else ""
    return (
        f'<meta name="description" content="{DESCRIPTION}">\n'
        '<meta name="keywords" content="jogo 3D online, cidade aberta, jogo de navegador, '
        'jogo de gangue, GTA de navegador, RRT 3D, Studio E">\n'
        '<meta name="theme-color" content="#0d0f1a">\n'
        '<meta name="robots" content="index,follow">\n'
        f"{canonical}"
        '<meta property="og:type" content="website">\n'
        f'<meta property="og:site_name" content="{TITLE}">\n'
        f'<meta property="og:title" content="{TITLE}">\n'
        f'<meta property="og:description" content="{DESCRIPTION}">\n'
        f'<meta property="og:image" content="{image}">\n'
        '<meta property="og:image:width" content="1600">\n'
        '<meta property="og:image:height" content="900">\n'
        '<meta property="og:locale" content="pt_BR">\n'
        f"{og_url}"
        '<meta name="twitter:card" content="summary_large_image">\n'
        f'<meta name="twitter:title" content="{TITLE}">\n'
        f'<meta name="twitter:description" content="{DESCRIPTION}">\n'
        f'<meta name="twitter:image" content="{image}">\n'
        f'<link rel="icon" href="{FAVICON}">\n'
    )


ABOUT_LINK = (
    '<a class="launch-about" href="sobre.html">📖 Sobre o jogo e controles</a>'
)
ABOUT_CSS = (
    "<style>#launch .launch-about{display:inline-block;margin-top:14px;color:#9fd6ff;"
    "font-size:13px;text-decoration:none;border-bottom:1px dotted #9fd6ff88}"
    "#launch .launch-about:hover{color:#fff;border-color:#fff}</style>"
)


def main() -> None:
    origin = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else ""
    html = TARGET.read_text(encoding="utf-8")

    # Remove uma injecao anterior para poder rodar o script novamente.
    html = re.sub(
        r'<meta name="description".*?<link rel="icon"[^>]*>\n',
        "",
        html,
        flags=re.S,
    )
    html = re.sub(r'<style>#launch \.launch-about\{.*?</style>', "", html, flags=re.S)
    html = html.replace(ABOUT_LINK, "")

    viewport = '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
    if viewport not in html:
        raise SystemExit("marcador de viewport nao encontrado")
    html = html.replace(viewport, viewport + build_meta(origin), 1)

    html = html.replace("</style>", "</style>" + ABOUT_CSS, 1)
    html = html.replace(
        "Crie sua conta para começar • Seu progresso fica salvo neste aparelho</p>",
        "Crie sua conta para começar • Seu progresso fica salvo neste aparelho</p>"
        + ABOUT_LINK,
        1,
    )

    TARGET.write_text(html, encoding="utf-8")
    print(f"metadados aplicados (origin={origin or 'relativo'}) em {TARGET}")


if __name__ == "__main__":
    main()
