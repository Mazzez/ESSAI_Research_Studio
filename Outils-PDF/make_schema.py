"""Dessine le schéma PESTEL (six facteurs autour du projet) en SVG.

Usage : python3 make_schema.py <sortie.svg>
Script repris de la discussion du 18 novembre 2026 (schéma du PDF du 03).
"""
import math
import sys

W, H = 1000, 430
NAVY, BOX, ARROW = "#1f3a5f", "#2e5c8a", "#8aa4c2"
BW, BH = 256, 70           # taille des boîtes
CX, CY, R = 500, 215, 98   # cercle central

boxes = [  # (lettre, nom, x, y)
    ("P", "Politique", 40, 92),
    ("E", "Économique", (W - BW) / 2, 6),
    ("S", "Socioculturel", W - 40 - BW, 92),
    ("T", "Technologique", 40, 268),
    ("E", "Écologique", (W - BW) / 2, 354),
    ("L", "Légal", W - 40 - BW, 268),
]


def arrow_points(x, y):
    """Flèche du bord de la boîte vers le cercle."""
    bx, by = x + BW / 2, y + BH / 2
    if abs(bx - CX) < 1:                      # boîtes du haut et du bas
        if by < CY:
            return (CX, y + BH + 6), (CX, CY - R - 6)
        return (CX, y - 6), (CX, CY + R + 6)
    edge_x = x + BW if bx < CX else x         # bord intérieur de la boîte
    dx, dy = CX - edge_x, CY - by
    n = math.hypot(dx, dy)
    sx = edge_x + 6 * (1 if dx > 0 else -1)
    sy = by + 6 * dy / abs(dx)
    ex, ey = CX - dx / n * (R + 8), CY - dy / n * (R + 8)
    return (sx, sy), (ex, ey)


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="Les six facteurs du PESTEL autour de Research Studio" '
         f'font-family="Fira Sans, DejaVu Sans, sans-serif">',
         f'<defs><marker id="tete" markerUnits="userSpaceOnUse" markerWidth="20" markerHeight="20" '
         f'refX="15" refY="10" orient="auto"><path d="M2,2 L17,10 L2,18 z" fill="{ARROW}"/></marker></defs>']

for letter, name, x, y in boxes:
    (sx, sy), (ex, ey) = arrow_points(x, y)
    parts.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{ARROW}" '
                 f'stroke-width="7" stroke-linecap="round" marker-end="url(#tete)"/>')

parts.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="{NAVY}"/>')
parts.append(f'<text x="{CX}" y="{CY + 4}" text-anchor="middle" fill="#fff" font-size="44" '
             f'font-weight="800" letter-spacing="1">PESTEL</text>')
parts.append(f'<text x="{CX}" y="{CY + 36}" text-anchor="middle" fill="#cfdbea" font-size="18" '
             f'font-weight="500">Research Studio</text>')

for letter, name, x, y in boxes:
    parts.append(f'<rect x="{x}" y="{y}" width="{BW}" height="{BH}" rx="14" fill="{BOX}"/>')
    parts.append(f'<rect x="{x + 14}" y="{y + 13}" width="44" height="44" rx="9" fill="#fff"/>')
    parts.append(f'<text x="{x + 36}" y="{y + 44}" text-anchor="middle" fill="{NAVY}" font-size="27" '
                 f'font-weight="800">{letter}</text>')
    parts.append(f'<text x="{x + 72}" y="{y + 43}" fill="#fff" font-size="23" font-weight="600">{name}</text>')

parts.append('</svg>')
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(parts))
print("ok")
