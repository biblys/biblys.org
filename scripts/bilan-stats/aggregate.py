#!/usr/bin/env python3
"""Affiche les chiffres du bilan à partir de result.json (produit par run.py)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from figures import compute, load_results, yearly_paid_copies


def spaced(number):
    return f"{number:,.0f}".replace(",", " ")


f = compute(load_results())
years = yearly_paid_copies(load_results())

print(f"Sites interrogés : {f['sites']}")
print(f"Exemplaires vendus : {spaced(f['paid_copies'])} sans gratuits ({spaced(f['copies'])} avec)")
print("Évolution annuelle (sans gratuits) :", {year: count for year, count in years.items() if year >= 2021})
print(f"Références distinctes (EAN) : {spaced(f['references'])}")
print(f"Commandes : {spaced(f['orders'])} ({spaced(f['orders_web'])} en ligne, {spaced(f['orders_shop'])} en caisse)")
print(f"Panier moyen : {f['basket']:.2f} € ({f['basket_web']:.2f} € en ligne, {f['basket_shop']:.2f} € en caisse)")
print(f"Numérique payant : {spaced(f['digital'])} ({100 * f['digital_share']:.1f} %), {spaced(f['digital_free'])} offerts")
print(f"Retraits en magasin : {f['pickups']} sur {f['physical_web']} commandes avec envoi physique ({100 * f['pickup_share']:.1f} %)")
print(f"Pays livrés : {f['countries']}")
print(f"Record en commandes : {f['best_orders_day']} ({f['best_orders_count']})")
print(f"Record en montant : {f['best_amount_day']} ({f['best_amount']:.0f} €)")
print(f"Client·es en ligne : {spaced(f['buyers'])}, dont {spaced(f['repeat_buyers'])} ont commandé plusieurs fois ({100 * f['repeat_share']:.1f} %)")
