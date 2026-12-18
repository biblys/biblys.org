"""Calcule les chiffres du bilan à partir de result.json (produit par run.py).

Utilisé par aggregate.py (affichage) et dashboard.py (images).
"""
import json
import os
import sqlite3
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))


def to_int(value):
    return 0 if value == "NULL" else int(value)


def load_results():
    with open(os.path.join(HERE, "result.json")) as file:
        return json.load(file)


def yearly_paid_copies(results):
    """Exemplaires vendus par année, sans les exemplaires à 0 €."""
    totals = defaultdict(int)
    for data in results.values():
        for year, count, free in data.get("yearly", []):
            totals[int(year)] += to_int(count) - to_int(free)
    return dict(sorted(totals.items()))


def revenue_cents(year):
    """Chiffre d'affaires de l'année, lu dans le cache du CLI (`biblys report:revenue`)."""
    cache = sqlite3.connect(os.path.expanduser("~/.biblys/cache.db"))
    row = cache.execute("select sum(amount_cents) from revenues where year = ?", (year,)).fetchone()
    return row[0] or 0


def compute(results):
    eans = set()
    orders = defaultdict(lambda: [0, 0])
    by_type = defaultdict(lambda: [0, 0])
    shipping = defaultdict(int)
    countries = defaultdict(int)
    days = defaultdict(lambda: [0, 0])
    free = [0, 0]
    buyers = repeat_buyers = 0

    for data in results.values():
        eans.update(row[0] for row in data.get("ean_active", []))
        for kind, count, amount in data.get("orders", []):
            orders[kind][0] += to_int(count)
            orders[kind][1] += to_int(amount)
        for type_id, count, amount in data.get("sold_by_type", []):
            by_type[type_id][0] += to_int(count)
            by_type[type_id][1] += to_int(amount)
        for count, digital in data.get("free", []):
            free[0] += to_int(count)
            free[1] += to_int(digital)
        for mode, count in data.get("web_shipping", []):
            shipping[mode] += to_int(count)
        for code, count in data.get("countries", []):
            countries[code] += to_int(count)
        for day, count, amount in data.get("days", []):
            days[day][0] += to_int(count)
            days[day][1] += to_int(amount)
        for distinct, repeat, _ in data.get("loyalty", []):
            buyers += to_int(distinct)
            repeat_buyers += to_int(repeat)

    copies = sum(v[0] for v in by_type.values())
    physical_web = sum(n for mode, n in shipping.items() if mode != "aucun")
    total_orders = sum(v[0] for v in orders.values())
    total_amount = sum(v[1] for v in orders.values())
    paid_copies = copies - free[0]
    paid_digital = by_type["2"][0] - free[1]
    best_orders = max(days.items(), key=lambda item: item[1][0])
    best_amount = max(days.items(), key=lambda item: item[1][1])
    return {
        "sites": len(results),
        "copies": copies,
        "paid_copies": paid_copies,
        "free_copies": free[0],
        "references": len(eans),
        "orders": total_orders,
        "orders_web": orders["web"][0],
        "orders_shop": orders["shop"][0],
        "basket": total_amount / 100 / total_orders,
        "basket_web": orders["web"][1] / 100 / orders["web"][0],
        "basket_shop": orders["shop"][1] / 100 / orders["shop"][0],
        "digital": paid_digital,
        "digital_free": free[1],
        "digital_share": paid_digital / paid_copies,
        "pickups": shipping["magasin"],
        "physical_web": physical_web,
        "pickup_share": shipping["magasin"] / physical_web,
        "countries": len(countries),
        "best_orders_day": best_orders[0],
        "best_orders_count": best_orders[1][0],
        "best_amount_day": best_amount[0],
        "best_amount": best_amount[1][1] / 100,
        "buyers": buyers,
        "repeat_buyers": repeat_buyers,
        "repeat_share": repeat_buyers / buyers,
    }
