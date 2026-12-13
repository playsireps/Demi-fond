# 8.12.0 · univers : deux entrées (attentes de l'enseignant, projet de l'élève)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''["projet", "contrats", "🎯 Contrats", "Attendus de l'enseignant, projet choisi par l'élève, validation, suivi individualisé"]''','''["projet", "contrats", "🎯 Attentes de l'enseignant", "Attendu en % de VMA pour la classe, les groupes ou un élève, forme du jour, contrat imposé ou choisi"], ["projet", "projEl", "🗒 Projet de l'élève", "Projet choisi par l'élève, validation, ajustement, suivi individualisé"]''')
open(p,'w',encoding='utf-8').write(s); print('ok')
