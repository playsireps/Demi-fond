# 8.9.2 · Libellé « ⚙ Réglages » partout (messages et bouton de l'accueil)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
for a,b in [("Pensez à exporter une sauvegarde (⚙ Paramètres).","Pensez à exporter une sauvegarde (⚙ Réglages)."),("Pensez à changer le code dans ⚙ Paramètres → Sécurité.","Pensez à changer le code dans ⚙ Réglages → Sécurité."),('>⚙ Paramètres</button></div>','>⚙ Réglages</button></div>')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s); print('ok')
