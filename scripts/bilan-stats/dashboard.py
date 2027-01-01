#!/usr/bin/env python3
"""Dessine les deux images « tableau de bord » du bilan (chiffres clés et année en chiffres).

Usage : python3 -I dashboard.py <année> <dossier de sortie>
Produit chiffres-cles.svg et annee-en-chiffres.svg à partir de result.json et du cache du CLI.
"""
import os
import sys
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from figures import compute, load_results, revenue_cents, yearly_paid_copies  # noqa: E402

INK = "#191919"
MUTED = "#666666"
SURFACE = "#ffffff"
TILE = "#f5f6f8"
TILE_BORDER = "#e3e6ea"
BLUE = "#257de0"  # série 1
ORANGE = "#f47230"  # série 2
BLUE_TRACK = "#cce3fd"
GOOD = "#006c10"
MARGIN = 32  # marge blanche autour des tuiles
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONTHS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
NBSP = "\u00a0"


def number(value, decimals=0):
    text = f"{value:,.{decimals}f}".replace(",", NBSP)
    return text.replace(".", ",")


def french_date(iso):
    _, month, day = iso.split("-")
    return f"{int(day)}{NBSP}{MONTHS[int(month) - 1]}"


class Svg:
    def __init__(self, width, height, title, description):
        total_width, total_height = width + 2 * MARGIN, height + 2 * MARGIN
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_width} {total_height}" '
            f'width="{total_width}" height="{total_height}" '
            f'font-family="{FONT}" role="img" aria-labelledby="t d">',
            f'<title id="t">{escape(title)}</title><desc id="d">{escape(description)}</desc>',
            f'<rect width="{total_width}" height="{total_height}" fill="{SURFACE}"/>',
            f'<g transform="translate({MARGIN} {MARGIN})">',
        ]

    def tile(self, x, y, w, h):
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{TILE}" stroke="{TILE_BORDER}"/>'
        )

    def text(self, x, y, content, size, fill=INK, weight="400", anchor="start"):
        self.parts.append(
            f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">'
            f"{escape(content)}</text>"
        )

    def label(self, x, y, content):
        self.text(x, y, content, 15, MUTED)

    def meter(self, x, y, w, share):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="8" rx="4" fill="{BLUE_TRACK}"/>')
        self.parts.append(f'<rect x="{x}" y="{y}" width="{max(w * share, 8):.1f}" height="8" rx="4" fill="{BLUE}"/>')

    def segmented(self, x, y, w, first, second):
        gap = 2
        first_w = (w - gap) * first / (first + second)
        self.parts.append(f'<rect x="{x}" y="{y}" width="{first_w:.1f}" height="8" rx="4" fill="{BLUE}"/>')
        self.parts.append(
            f'<rect x="{x + first_w + gap:.1f}" y="{y}" width="{w - first_w - gap:.1f}" height="8" rx="4" fill="{ORANGE}"/>'
        )

    def dot(self, x, y, color):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')

    def sparkline(self, x, y, w, h, values):
        low, high = min(values), max(values)
        points = [
            (x + w * i / (len(values) - 1), y + h - (h - 8) * (v - low) / (high - low) - 4) for i, v in enumerate(values)
        ]
        line = " ".join(f"{px:.1f},{py:.1f}" for px, py in points)
        self.parts.append(
            f'<polyline points="{line}" fill="none" stroke="#b4b9bf" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>'
        )
        self.parts.append(f'<circle cx="{points[-1][0]:.1f}" cy="{points[-1][1]:.1f}" r="5" fill="{BLUE}" stroke="{TILE}" stroke-width="2"/>')

    def save(self, path):
        with open(path, "w", encoding="utf-8") as file:
            file.write("\n".join(self.parts + ["</g>", "</svg>"]) + "\n")
        print(path)


def key_figures(f, year, years, revenue, output):
    previous = years[year - 1]
    growth = round(100 * (f["paid_copies"] / previous - 1))
    svg = Svg(
        900, 280, f"Chiffres clés {year}",
        f"{number(f['paid_copies'])} livres vendus ({growth:+d} % par rapport à {year - 1}), "
        f"{number(f['buyers'])} client·es uniques, {number(revenue)} € de chiffre d'affaires.",
    )
    svg.tile(0, 0, 500, 280)
    svg.label(32, 52, f"Livres vendus en {year}")
    svg.text(32, 128, number(f["paid_copies"]), 72, weight="600")
    svg.text(32, 168, f"▲ {growth:+d} % par rapport à {year - 1}", 18, GOOD, "600")
    spark_years = [y for y in sorted(years) if year - 5 <= y <= year]
    svg.sparkline(32, 192, 436, 56, [years[y] for y in spark_years])
    svg.text(32, 268, str(spark_years[0]), 13, MUTED)
    svg.text(468, 268, str(spark_years[-1]), 13, MUTED, anchor="end")

    svg.tile(520, 0, 380, 130)
    svg.label(548, 52, "Client·es uniques")
    svg.text(548, 104, number(f["buyers"]), 44, weight="600")
    svg.tile(520, 150, 380, 130)
    svg.label(548, 202, "Chiffre d’affaires")
    svg.text(548, 254, f"{number(revenue)}{NBSP}€", 44, weight="600")
    svg.save(output)


def year_in_figures(f, year, output):
    svg = Svg(
        900, 560, f"{year} en chiffres",
        f"{number(f['orders'])} commandes, panier moyen de {number(f['basket'], 2)} €, "
        f"{number(f['references'])} références, {number(100 * f['digital_share'])} % de livres numériques, "
        f"{number(100 * f['pickup_share'], 1)} % de retraits en magasin, {number(100 * f['repeat_share'])} % de client·es fidèles, "
        f"{f['countries']} pays livrés.",
    )
    columns = [0, 304, 608]
    width, height = 292, 168
    rows = [0, 196, 392]

    def tile(col, row, label, value):
        x, y = columns[col], rows[row]
        svg.tile(x, y, width, height)
        svg.label(x + 24, y + 40, label)
        svg.text(x + 24, y + 90, value, 40, weight="600")
        return x + 24, y

    x, y = tile(0, 0, "Commandes", number(f["orders"]))
    svg.segmented(x, y + 108, width - 48, f["orders_web"], f["orders_shop"])
    svg.dot(x + 5, y + 140, BLUE)
    svg.text(x + 16, y + 145, f"{number(f['orders_web'])} en ligne", 13, MUTED)
    svg.dot(x + 142, y + 140, ORANGE)
    svg.text(x + 153, y + 145, f"{number(f['orders_shop'])} en caisse", 13, MUTED)

    x, y = tile(1, 0, "Panier moyen", f"{number(f['basket'], 2)}{NBSP}€")
    svg.text(x, y + 124, f"{number(f['basket_web'], 2)}{NBSP}€ en ligne", 14, MUTED)
    svg.text(x, y + 146, f"{number(f['basket_shop'], 2)}{NBSP}€ en caisse", 14, MUTED)

    x, y = tile(2, 0, "Références différentes", number(f["references"]))
    svg.text(x, y + 124, "dans les catalogues", 14, MUTED)
    svg.text(x, y + 146, "des boutiques", 14, MUTED)

    x, y = tile(0, 1, "Livres numériques", f"{number(100 * f['digital_share'])}{NBSP}%")
    svg.meter(x, y + 108, width - 48, f["digital_share"])
    svg.text(x, y + 142, f"{number(f['digital'])} exemplaires vendus", 14, MUTED)

    x, y = tile(1, 1, "Retraits en magasin", f"{number(100 * f['pickup_share'], 1)}{NBSP}%")
    svg.meter(x, y + 108, width - 48, f["pickup_share"])
    svg.text(x, y + 142, f"{number(f['pickups'])} commandes retirées", 14, MUTED)

    x, y = tile(2, 1, "Client·es fidèles", f"{number(100 * f['repeat_share'])}{NBSP}%")
    svg.meter(x, y + 108, width - 48, f["repeat_share"])
    svg.text(x, y + 142, f"{number(f['repeat_buyers'])} sur {number(f['buyers'])} ont recommandé", 14, MUTED)

    x, y = tile(0, 2, "Pays livrés", str(f["countries"]))
    svg.text(x, y + 124, "de la Belgique au Japon,", 14, MUTED)
    svg.text(x, y + 146, "du Canada à la Polynésie", 14, MUTED)

    x, y = tile(1, 2, "Record de commandes", number(f["best_orders_count"]))
    svg.text(x, y + 124, f"en une seule journée,", 14, MUTED)
    svg.text(x, y + 146, f"le {french_date(f['best_orders_day'])}", 14, MUTED)

    x, y = tile(2, 2, "Meilleure journée", f"{number(f['best_amount'])}{NBSP}€")
    svg.text(x, y + 124, "de chiffre d’affaires,", 14, MUTED)
    svg.text(x, y + 146, f"le {french_date(f['best_amount_day'])}", 14, MUTED)
    svg.save(output)


if __name__ == "__main__":
    year, folder = int(sys.argv[1]), sys.argv[2]
    results = load_results()
    figures = compute(results)
    years = yearly_paid_copies(results)
    revenue = round(revenue_cents(year) / 100)
    os.makedirs(folder, exist_ok=True)
    key_figures(figures, year, years, revenue, os.path.join(folder, "chiffres-cles.svg"))
    year_in_figures(figures, year, os.path.join(folder, "annee-en-chiffres.svg"))
