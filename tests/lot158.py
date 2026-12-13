# 8.12.1 · suivi individualisé avec les attentes de l'enseignant ; projet de l'élève à activer avant de le régler
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''        const pil = M.querySelector("#ctPil");
        if (pil) {
            const sec = document.createElement("section");
            sec.className = "panel";
            sec.appendChild(pil);
            M.appendChild(sec);
        }
        [M.querySelector(".ct-def"), att, foR]''','''        [M.querySelector(".ct-def"), att, foR]''')
sub('''        if (!M.querySelector(".pj-val") && obj)
            obj.insertAdjacentHTML("afterend", `<section class="panel"><h2>🗒 Projet de l'élève</h2><p>Contrat imposé par l'enseignant : l'élève court à l'attendu, sans projet à choisir. Pour laisser l'élève choisir son projet, passez le contrat en « choisi par l'élève » dans les Attentes de l'enseignant.</p></section>`);''','''        if (imposed() && obj) {
            let x = obj.nextElementSibling;
            while (x) {
                const n = x.nextElementSibling;
                x.remove();
                x = n;
            }
            obj.insertAdjacentHTML("afterend", `<section class="panel pj-off"><h2>🗒 Projet de l'élève · désactivé</h2><p>Le contrat est imposé par l'enseignant : chaque élève court à l'attendu, sans projet à choisir. Activez le projet de l'élève pour qu'il choisisse son objectif sur sa tablette ou dans le tableau des élèves, puis le régler ici.</p><div class="btn-row"><button class="btn primary" data-action="ckCmode" data-v="choisi">Activer le projet de l'élève</button></div></section>`);
        }''')
sub('''    else if (obj) {
        const pil = M.querySelector("#ctPil");
        if (pil)
            pil.remove();
        if (foR && att)''','''    else if (obj) {
        if (foR && att)''')
sub('''    ${row("🗒", "Projet de l'élève", imposed() ? "aucun : contrat imposé par l'enseignant" : "choisi par l'élève (tablette ou tableau des élèves), validé ou ajusté par l'enseignant", "projet", "projEl")}''','''    <div class="lec-step"><span class="lec-i" aria-hidden="true">🗒</span><div><b>Projet de l'élève</b><div class="hint">${imposed() ? "désactivé · contrat imposé par l'enseignant : l'élève court à l'attendu" : "activé · choisi par l'élève (tablette ou tableau des élèves), validé ou ajusté par l'enseignant"}</div></div><div class="lec-b"><button class="sto-sw" data-action="ckCmode" data-v="${imposed() ? "choisi" : "impose"}" aria-pressed="${!imposed()}" aria-label="Projet de l'élève : ${imposed() ? "activer" : "désactiver"}">${imposed() ? "Désactivé" : "Activé"}</button>${imposed() ? "" : `<button class="btn small" data-action="go" data-view="projet" data-sub="projEl">Régler</button>`}</div></div>''')
open(p,'w',encoding='utf-8').write(s); print('ok')
