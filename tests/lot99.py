#!/usr/bin/env python3
"""8.5.2-alpha · numéro de version, nouvelles images en cache hors connexion."""
import sys, os, json
d = sys.argv[1]
def rw(f, a, b):
    p = os.path.join(d, f); s = open(p, encoding="utf-8").read(); assert s.count(a) == 1, (f, a); open(p, "w", encoding="utf-8").write(s.replace(a, b))
rw("index.html", "Version 8.5.1-alpha · ⓘ", "Version 8.5.2-alpha · ⓘ")
rw("index.html", 'version: "8.5.1-alpha"', 'version: "8.5.2-alpha"')
rw("sw.js", 'const VERSION = "demi-fond-v851a";', 'const VERSION = "demi-fond-v852a";')
rw("sw.js", '  "./img/secu.webp"\n];', '  "./img/secu.webp",\n  "./img/w-echauffement.webp",\n  "./img/seq-sequence.webp",\n  "./img/pres-appel.webp",\n  "./img/inap-role.webp",\n  "./img/bal-balise.webp",\n  "./img/ct-contrat.webp"\n];')
json.dump({"version": "8.5.2-alpha", "date": "9 décembre 2026", "notes": "Version expérimentale 8.5.2-alpha : illustrations harmonisées (27 remplacées, sans texte dans l'image) et 6 nouvelles images pour l'échauffement, la séquence, la présence, l'élève inapte, le passage de balise et les contrats."}, open(os.path.join(d, "version.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
