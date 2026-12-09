#!/usr/bin/env python3
"""8.5.2-alpha · Illustrations v8.5 : 27 images remplacées (même style que l'accueil, sans texte dans l'image)
et 6 nouvelles images placées dans Échauffement, Séquence, Présence, Carnet de l'inapte, Passage de balise et Contrats."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
# Bandeau illustré, discret : à droite sur grand écran, en haut sur téléphone
sub("""function hubBack(to, label) {""", """function bandIllu(name, alt) { return illu(name, alt, "bd-illu pg-illu"); }
function hubBack(to, label) {""")
sub("""/* 8.5.1 · VAL-01 */""", """/* 8.5.2 · illustrations des écrans enseignant */
.pg-illu{width:100%;height:170px;border-radius:14px;box-shadow:0 2px 8px rgba(8,38,87,.15);margin:2px 0 6px}
.pg-illu img{object-position:50% 35%}
@media (max-width:640px){.pg-illu{height:140px}}
/* 8.5.1 · VAL-01 */""")
# Échauffement (enseignant) et carnet élève
sub("""    $("#main").innerHTML = sectHeader() + `<section class="panel"><h2>🔥 Échauffement de la leçon</h2>""",
    """    $("#main").innerHTML = sectHeader() + `<section class="panel"><h2>🔥 Échauffement de la leçon</h2>${bandIllu("w-echauffement", "La classe s'échauffe en cercle autour de l'enseignant")}""")
sub("""        return `<section class="panel"><h2>🔥 Mon échauffement</h2><p class="ck-sub">Échauffement de la leçon""", """        return `<section class="panel"><h2>🔥 Mon échauffement</h2>${bandIllu("w-echauffement", "La classe s'échauffe en cercle")}<p class="ck-sub">Échauffement de la leçon""")
sub("""    return `<section class="panel"><h2>🔥 Mon échauffement</h2><p class="ck-sub">Choisis ton échauffement""", """    return `<section class="panel"><h2>🔥 Mon échauffement</h2>${bandIllu("w-echauffement", "La classe s'échauffe en cercle")}<p class="ck-sub">Choisis ton échauffement""")
# Séquence
sub("""    <p class="ck-sub">${plan.length} séance(s) (nombre réglé dans « Paramétrage du cycle »).""", """    ${bandIllu("seq-sequence", "L'enseignant et deux élèves devant le tableau des séances")}<p class="ck-sub">${plan.length} séance(s) (nombre réglé dans « Paramétrage du cycle »).""")
# Présence
sub("""    return `<div class="pres-box"><div class="row between"><b>Présence du jour</b>""", """    return `<div class="pres-box">${bandIllu("pres-appel", "L'enseignant fait l'appel au bord de la piste")}<div class="row between"><b>Présence du jour</b>""")
sub(""".pres-box{border:1px solid var(--line);border-radius:12px;padding:8px 10px;margin:8px 0;background:#F7FAFE}""", """.pres-box{border:1px solid var(--line);border-radius:12px;padding:8px 10px;margin:8px 0;background:#F7FAFE;overflow:hidden}
.pres-box .pg-illu{height:120px}""")
# Carnet de l'élève inapte
sub("""    return `<section class="panel cn-inap"><h2>🩹 Je suis inapte aujourd'hui</h2>""", """    return `<section class="panel cn-inap"><h2>🩹 Je suis inapte aujourd'hui</h2>${bandIllu("inap-role", "Un élève au bord de la piste, chronomètre et planchette en main, conseille deux coureurs")}""")
# Passage de balise
sub("""  ${isBal(c) ? `<div class="sub-blk"><h3>🎯 Passage de balise</h3>""", """  ${isBal(c) ? `<div class="sub-blk"><h3>🎯 Passage de balise</h3>${bandIllu("bal-balise", "Des coureurs passent chacun leur plot au coup de sifflet")}""")
# Contrats
sub("""  <section class="panel" id="ctAtt">
    <div class="row between"><h2>🎯 Attendus de l'enseignant · ${esc(course().name)}</h2>""", """  <section class="panel" id="ctAtt">
    <div class="row between"><h2>🎯 Attendus de l'enseignant · ${esc(course().name)}</h2>""")
i = s.index("""  <section class="panel" id="ctAtt">""")
j = s.index("</h2>", i) + 5
j = s.index("\n", j)
s = s[:j] + """\n    ${bandIllu("ct-contrat", "Un élève et son enseignant se mettent d'accord sur un objectif")}""" + s[j:]
# Textes de remplacement mis à jour
sub("""illu("secu", "Un élève qui vérifie sa check-list avant de partir", "pp-secb-img")""", """illu("secu", "Un élève qui refait ses lacets, sa gourde à côté de lui", "pp-secb-img")""")
sub("""pPage("secu", "Un élève qui se prépare avant de sortir courir",""", """pPage("secu", "Un élève qui refait ses lacets avant de courir, sa gourde à côté de lui",""")
sub("""pPage("r-choix", "Des élèves qui choisissent leur séance",""", """pPage("r-choix", "Un élève devant plusieurs chemins de parc",""")
open(p, "w", encoding="utf-8").write(s); print("ok")
