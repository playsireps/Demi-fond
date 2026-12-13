# 8.12.0 · liens « projets » vers la page Projet de l'élève
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''${ckBtn("projet", "contrats", "⚙ Projets série par série")}''','''${ckBtn("projet", "projEl", "⚙ Projets série par série")}''')
sub('''contrat(s) renseigné(s)`, "", ckBtn("projet", "contrats", "🎯 Contrats"))}''','''contrat(s) renseigné(s)`, "", imposed() ? ckBtn("projet", "contrats", "🎯 Attentes") : ckBtn("projet", "projEl", "🗒 Projets"))}''')
open(p,'w',encoding='utf-8').write(s); print('ok')
