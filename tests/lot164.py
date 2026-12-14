# 8.13.0 · aperçu du carnet (enseignant) : le carnet est désormais dans « Je me prépare »
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''Ce que voit l'élève dans « 📓 Mon carnet d'entraînement », avec les réglages ci-dessus.''','''Ce que voit l'élève dans « Je me prépare » (préparation), « Je cours » (fréquences cardiaques et ressentis) et « Je fais mon bilan », avec les réglages ci-dessus.''')
open(p,'w',encoding='utf-8').write(s); print('ok')
