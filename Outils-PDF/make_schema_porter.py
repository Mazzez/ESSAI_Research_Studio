"""Dessine le schéma des 5 forces de Porter (avec l'intensité de chaque force) en SVG.

Usage : python3 make_schema_porter.py <sortie.svg>
Même style que le schéma du PESTEL.
Script repris de la discussion du 19 novembre 2026 (schéma du PDF du 04).
"""
import sys

W, H = 1000, 470
NAVY, BOX, ARROW = "#1f3a5f", "#2e5c8a", "#8aa4c2"
PILL = {"forte": ("#f8d6d2", "#8f1d17"), "moyenne": ("#fff0d1", "#7a4b00"),
        "faible": ("#d4eedd", "#14532d")}
CX, CY = 500, 235
C = dict(x=360, y=165, w=280, h=140)          # boîte centrale

boxes = [  # (nom, x, y, largeur, hauteur, intensité)
    ("Nouveaux entrants", 340, 6, 320, 92, "moyenne"),
    ("Fournisseurs", 10, 189, 260, 92, "moyenne"),
    ("Clients", 730, 189, 260, 92, "forte"),
    ("Produits de substitution", 340, 372, 320, 92, "forte"),
]
arrows = [((CX, 104), (CX, 155)), ((CX, 366), (CX, 315)),
          ((276, CY), (350, CY)), ((724, CY), (650, CY))]


def pill(cx, y, level):
    bg, fg = PILL[level]
    return (f'<rect x="{cx - 85}" y="{y}" width="170" height="28" rx="14" fill="{bg}"/>'
            f'<text x="{cx}" y="{y + 19.5}" text-anchor="middle" fill="{fg}" font-size="15" '
            f'font-weight="700">intensité {level}</text>')


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="Les cinq forces de Porter autour de Research Studio, avec leur intensité" '
         f'font-family="Fira Sans, DejaVu Sans, sans-serif">',
         f'<defs><marker id="tete5" markerUnits="userSpaceOnUse" markerWidth="20" markerHeight="20" '
         f'refX="15" refY="10" orient="auto"><path d="M2,2 L17,10 L2,18 z" fill="{ARROW}"/></marker></defs>']

for (sx, sy), (ex, ey) in arrows:
    parts.append(f'<line x1="{sx}" y1="{sy}" x2="{ex}" y2="{ey}" stroke="{ARROW}" stroke-width="7" '
                 f'stroke-linecap="round" marker-end="url(#tete5)"/>')

# Centre : la concurrence
parts.append(f'<rect x="{C["x"]}" y="{C["y"]}" width="{C["w"]}" height="{C["h"]}" rx="18" fill="{NAVY}"/>')
parts.append(f'<text x="{CX}" y="{C["y"] + 50}" text-anchor="middle" fill="#fff" font-size="32" '
             f'font-weight="800">Concurrence</text>')
parts.append(f'<text x="{CX}" y="{C["y"] + 78}" text-anchor="middle" fill="#cfdbea" font-size="15" '
             f'font-weight="500">entre les outils d\'aide à l\'étude</text>')
parts.append(pill(CX, C["y"] + 95, "forte"))

# Les quatre forces autour
for name, x, y, w, h, level in boxes:
    cx = x + w / 2
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{BOX}"/>')
    parts.append(f'<text x="{cx}" y="{y + 37}" text-anchor="middle" fill="#fff" font-size="21" '
                 f'font-weight="700">{name}</text>')
    parts.append(pill(cx, y + 52, level))

parts.append('</svg>')
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(parts))
print("ok")
