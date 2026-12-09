#!/usr/bin/env python3
"""8.6.0-alpha · version, auteurs dans le manifeste, le service worker et le README."""
import sys, os, json
d = sys.argv[1]
def rw(f, a, b):
    p = os.path.join(d, f); s = open(p, encoding="utf-8").read(); assert s.count(a) == 1, (f, a); open(p, "w", encoding="utf-8").write(s.replace(a, b))
rw("index.html", "Version 8.5.3-alpha · ⓘ", "Version 8.6.0-alpha · ⓘ")
rw("index.html", 'version: "8.5.3-alpha"', 'version: "8.6.0-alpha"')
rw("sw.js", 'const VERSION = "demi-fond-v853a";', 'const VERSION = "demi-fond-v860a";')
rw("sw.js", "Emilie BIDAULT, Romain CHAUVIRE et Quentin DELISLE", "Emilie BIDAULT et Quentin DELISLE")
rw("manifest.webmanifest", "Emilie BIDAULT, Romain CHAUVIRE et Quentin DELISLE", "Emilie BIDAULT et Quentin DELISLE")
if os.path.exists(os.path.join(d, "README.md")):
    p = os.path.join(d, "README.md"); s = open(p, encoding="utf-8").read()
    s = s.replace("Auteurs : Emilie BIDAULT, Romain CHAUVIRE et Quentin DELISLE.", "Auteurs : Emilie BIDAULT et Quentin DELISLE. Version d'origine du module Demi-fond : Romain CHAUVIRE.")
    s = s.replace("Emilie BIDAULT, Romain CHAUVIRE et Quentin DELISLE. Interface", "Emilie BIDAULT et Quentin DELISLE (version d'origine du module : Romain CHAUVIRE). Interface")
    open(p, "w", encoding="utf-8").write(s)
json.dump({"version": "8.6.0-alpha", "date": "9 décembre 2026", "notes": "Version expérimentale 8.6.0-alpha : nouvel accueil élève (style jeu vidéo sportif, bandeau compact, tuiles), contrats rangés dans « Je prépare », auteurs Emilie BIDAULT et Quentin DELISLE."}, open(os.path.join(d, "version.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
