# 8.12.0 · titre de la page Projet de l'élève
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''    if (pageEl) {
        [M.querySelector(".ct-def"), att, foR]''','''    if (pageEl) {
        const h2 = M.querySelector(".sect-head h2");
        if (h2)
            h2.textContent = h2.textContent.replace("Attentes de l'enseignant", "Projet de l'élève");
        [M.querySelector(".ct-def"), att, foR]''')
open(p,'w',encoding='utf-8').write(s); print('ok')
