# 8.12.0 · le suivi individualisé (projet, validation, réalisé) passe sur la page Projet de l'élève
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''        [M.querySelector(".ct-def"), att, foR].forEach(x => { if (x)
            x.remove(); });''','''        const pil = M.querySelector("#ctPil");
        if (pil) {
            const sec = document.createElement("section");
            sec.className = "panel";
            sec.appendChild(pil);
            M.appendChild(sec);
        }
        [M.querySelector(".ct-def"), att, foR].forEach(x => { if (x)
            x.remove(); });''')
sub('''    else if (obj) {
        if (foR && att)''','''    else if (obj) {
        const pil = M.querySelector("#ctPil");
        if (pil)
            pil.remove();
        if (foR && att)''')
open(p,'w',encoding='utf-8').write(s); print('ok')
