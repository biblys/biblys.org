#!/usr/bin/env python3
"""Exécute queries.sql en lecture seule sur chaque site Biblys et écrit result.json.

Prérequis : le CLI `biblys` (liste des sites) et son cache ~/.biblys/cache.db, dont la table
`credentials` contient les accès aux bases (remplie par `biblys report:sales`).
Usage : python3 -I run.py [site-a-exclure ...]   (le site de test est exclu par défaut)
"""
import json
import os
import sqlite3
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
excluded = set(sys.argv[1:]) or {"paronymie"}

db = sqlite3.connect(os.path.expanduser("~/.biblys/cache.db"))
listing = subprocess.run(["biblys", "sites"], capture_output=True, text=True).stdout
sites = {}
for line in listing.splitlines():
    columns = line.split()
    if len(columns) >= 3:
        sites[columns[0]] = columns[1]

results = {}
for name, server in sites.items():
    if name in excluded:
        continue
    row = db.execute(
        "select host, port, user, pass, base_name from credentials where site_name = ?", (name,)
    ).fetchone()
    if not row:
        print("pas d'accès enregistré pour", name, file=sys.stderr)
        continue
    host, port, user, password, base = row
    password_arg = f"-p'{password}'" if password else ""
    command = f"mysql -h {host} -P {port} -u {user} {password_arg} {base} --batch --skip-column-names"
    with open(os.path.join(HERE, "queries.sql")) as queries:
        run = subprocess.run(["ssh", server, command], stdin=queries, capture_output=True, text=True, timeout=300)
    if run.returncode:
        message = run.stderr.replace(password, "***") if password else run.stderr
        print(name, "ERREUR", message, file=sys.stderr)
        continue
    data = {}
    for line in run.stdout.splitlines():
        fields = line.split("\t")
        if fields[0].startswith("##"):
            data.setdefault(fields[0][2:], []).append(fields[1:])
    results[name] = data
    print("ok", name, file=sys.stderr)

with open(os.path.join(HERE, "result.json"), "w") as output:
    json.dump(results, output)
