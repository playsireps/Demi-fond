# 8.9.0 · Retouches : plots entiers sans « ,0 », libellés du mode du carnet, colonne Carnet des bilans sans séparateur en trop
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''const CN_PARTS = [["wu", "🔥", "L'échauffement"], ["crs", "🏃", "Les courses : séries, % de VMA, récupération"], ["test", "⚡", "Les tests VMA"], ["jeu", "🎲", "Les jeux"], ["bil", "🏁", "Le bilan de fin de leçon"]];''','''const CN_PARTS = [["wu", "🔥", "L'échauffement", "l'échauffement"], ["crs", "🏃", "Les courses : séries, % de VMA, récupération", "les courses"], ["test", "⚡", "Les tests VMA", "les tests VMA"], ["jeu", "🎲", "Les jeux", "les jeux"], ["bil", "🏁", "Le bilan de fin de leçon", "le bilan"]];''')
sub('''.map(x => x[2].split(" :")[0].toLowerCase()).join(", "); }''','''.map(x => x[3]).join(", "); }''')
sub('''· ${fmt(roundPl(d / pd), 1)} plots''','''· ${fmt(roundPl(d / pd), roundPl(d / pd) % 1 ? 1 : 0)} plots''')
sub('''                car = `<td>${sm.bal[1] ? `balise ${sm.bal[0]}/${sm.bal[1]}` : ""}${sm.fce[1] ? ` · FCE ${sm.fce[0]}/${sm.fce[1]}` : ""}${bt ? ` · effort ${esc(bt)}` : ""}${(D.f || {}).appris || (D.f || {}).an || (D.f || {}).libre ? " · bilan ✓" : ""}${plSummary(D) ? " · entraînement préparé ✓" : ""}${!sm.bal[1] && !sm.fce[1] && !bt ? "reçu" : ""}</td>`;''','''                const parts = [sm.bal[1] ? `balise ${sm.bal[0]}/${sm.bal[1]}` : "", sm.fce[1] ? `FCE ${sm.fce[0]}/${sm.fce[1]}` : "", bt ? `effort ${esc(bt)}` : "", (D.f || {}).appris || (D.f || {}).an || (D.f || {}).libre ? "bilan ✓" : "", plSummary(D) ? "entraînement préparé ✓" : ""].filter(Boolean);
                car = `<td>${parts.join(" · ") || "reçu"}</td>`;''')
open(p,'w',encoding='utf-8').write(s); print('ok')
