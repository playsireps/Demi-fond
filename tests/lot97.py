#!/usr/bin/env python3
"""8.5.1-alpha · numéro de version."""
import sys, os, json
d = sys.argv[1]
def rw(f, a, b):
    p = os.path.join(d, f); s = open(p, encoding="utf-8").read(); assert s.count(a) == 1, (f, a); open(p, "w", encoding="utf-8").write(s.replace(a, b))
rw("index.html", "Version 8.5.0-alpha · ⓘ", "Version 8.5.1-alpha · ⓘ")
rw("index.html", 'version: "8.5.0-alpha"', 'version: "8.5.1-alpha"')
rw("sw.js", 'const VERSION = "demi-fond-v850a";', 'const VERSION = "demi-fond-v851a";')
json.dump({"version": "8.5.1-alpha", "date": "9 décembre 2026", "notes": "Version expérimentale 8.5.1-alpha : « Vérifier cet appareil » (VAL-01), autotest et grille de validation pour l'iPad mini 2, avec rapport à partager."}, open(os.path.join(d, "version.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
