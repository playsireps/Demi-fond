#!/usr/bin/env python3
"""8.5.0-alpha · numéro de version (index.html, sw.js, version.json)."""
import sys, os, json
d = sys.argv[1]
def rw(f, a, b, n=1):
    p = os.path.join(d, f); s = open(p, encoding="utf-8").read(); c = s.count(a); assert c == n, (f, c, a); open(p, "w", encoding="utf-8").write(s.replace(a, b))
rw("index.html", "Version 8.4.2-alpha · ⓘ", "Version 8.5.0-alpha · ⓘ")
rw("index.html", 'version: "8.4.2-alpha", date: "9 décembre 2026"', 'version: "8.5.0-alpha", date: "9 décembre 2026"')
rw("sw.js", 'const VERSION = "demi-fond-v842a";', 'const VERSION = "demi-fond-v850a";')
json.dump({"version": "8.5.0-alpha", "date": "9 décembre 2026", "notes": "Version expérimentale 8.5.0-alpha : séance ouverte sur plusieurs jours (Avant, Pendant, Après), contenus de séance par catégorie, menu Échauffement, élèves absents et inaptes (responsables de groupes, carnet adapté), type de course « Passage de balise », écran Contrats unique, fiches PDF qui se ferment dans l'application."},
          open(os.path.join(d, "version.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
