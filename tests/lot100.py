#!/usr/bin/env python3
"""8.5.3-alpha · illustrations « gaming » (28 + 8 images des séries du 9 décembre, logos effacés) ; textes de description ; numéro de version."""
import sys, os, json
d = sys.argv[1]
def rw(f, a, b):
    p = os.path.join(d, f); s = open(p, encoding="utf-8").read(); assert s.count(a) == 1, (f, a); open(p, "w", encoding="utf-8").write(s.replace(a, b))
rw("index.html", 'illu("perso-parc", "Des adolescents qui courent dans un parc, entre amis et en famille", "bd2-img")', 'illu("perso-parc", "Un adolescent qui court dans un parc, au bord de l\'eau", "bd2-img")')
rw("index.html", 'illu("outils", "Un élève qui prépare sa séance avec ses outils", "bd2-tools-img")', 'illu("outils", "Le matériel de course : plots, échelle de rythme, cerceaux, gourde et sifflet", "bd2-tools-img")')
rw("index.html", 'illu("perso-parc", "Une sortie course dans un parc", "bd-band-illu")', 'illu("perso-parc", "Un adolescent qui court dans un parc", "bd-band-illu")')
rw("index.html", 'illu("outils", "Un élève qui prépare sa séance", "bd-band-illu")', 'illu("outils", "Le matériel de course posé sur la piste", "bd-band-illu")')
rw("index.html", 'pPage("r-recup", "Des élèves qui récupèrent après la course"', 'pPage("r-recup", "Des élèves qui s\'étirent sur la piste après la course"')
rw("index.html", 'pPage("r-famille", "Une famille qui court ensemble"', 'pPage("r-famille", "Trois générations d\'une même famille qui courent ensemble au bord d\'un lac"')
rw("index.html", "Version 8.5.2-alpha · ⓘ", "Version 8.5.3-alpha · ⓘ")
rw("index.html", 'version: "8.5.2-alpha"', 'version: "8.5.3-alpha"')
rw("sw.js", 'const VERSION = "demi-fond-v852a";', 'const VERSION = "demi-fond-v853a";')
json.dump({"version": "8.5.3-alpha", "date": "9 décembre 2026", "notes": "Version expérimentale 8.5.3-alpha : 38 illustrations passées au style « jeu vidéo » de l'accueil (échauffement, footings, récupération, échelle d'effort, séances, espace personnel, nouveaux écrans)."}, open(os.path.join(d, "version.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("ok")
