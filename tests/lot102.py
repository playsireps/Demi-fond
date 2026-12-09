#!/usr/bin/env python3
"""8.6.0-alpha · Les contrats rejoignent « Je prépare » (onglet après « Courses & séries ») ; l'univers séparé « Les contrats » est retiré.
Même écran, mêmes actions ; les anciens liens (projet/contrats, projet/pilotage, uni/contrats) mènent au même endroit."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
sub("""SECT.u2 = { ico: "🗓️", t: "Je prépare", grp: true, tabs: [["prog", "🗓️ Séquence", "prep"], ["warm", "🔥 Échauffement", "prep"], ["courses", "⏱ Courses & séries", "prep"],""",
    """SECT.u2 = { ico: "🗓️", t: "Je prépare", grp: true, tabs: [["prog", "🗓️ Séquence", "prep"], ["warm", "🔥 Échauffement", "prep"], ["courses", "⏱ Courses & séries", "prep"], ["contrats", "🎯 Contrats", "projet"],""")
sub("""    if (view === "projet")
        return "contrats";""", """    if (view === "projet")
        return "prepare";""")
i = s.index("function sectOf(view, sub) {")
j = s.index("""        if (view === "projet")
            return "u3";""", i)
s = s[:j] + """        if (view === "projet")
            return "u2";""" + s[j + len("""        if (view === "projet")
            return "u3";"""):]
# Univers « Je prépare » : la carte Contrats après Courses & séries ; plus d'univers séparé
i = s.index("""    prepare: [["prep", "prog", "🗓️ Séquence",""")
j = s.index("""["prep", "courses", "⏱ Courses & séries", "Durées, distances, séries, récupérations, départs, modèles"]""", i)
k = j + len("""["prep", "courses", "⏱ Courses & séries", "Durées, distances, séries, récupérations, départs, modèles"]""")
s = s[:k] + """, ["projet", "contrats", "🎯 Contrats", "Attendus de l'enseignant, projets des élèves, validation, écarts, objectifs par série et forme du jour"]""" + s[k:]
sub("""    contrats: [["projet", "contrats", "🎯 Contrats", "Attendus de l'enseignant, projets des élèves, validation, écarts, objectifs par série et forme du jour"]],
""", "")
sub("""    const u = UNI[ui.sub] ? ui.sub : "eleves", U = UNI[u];""", """    const u = UNI_REF[ui.sub] ? ui.sub : ui.sub === "contrats" ? "prepare" : "eleves", U = UNI[u];""")
open(p, "w", encoding="utf-8").write(s); print("ok")
