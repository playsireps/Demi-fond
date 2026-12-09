#!/usr/bin/env python3
"""8.7.0-alpha · Grilles de ressentis enrichissables par l'enseignant : modifier le titre et les niveaux, ajouter ou retirer
des niveaux, créer ou supprimer des grilles, revenir aux grilles d'origine. Les grilles partent avec le QR de séance (CN().rg)."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
sub("""const CN_ST = {""", """/* Grilles de ressentis en vigueur : celles de l'enseignant si modifiées (CN().rg), sinon les grilles d'origine */
function RG() { const g = CN().rg; return g && typeof g === "object" && Object.keys(g).length ? g : RESS; }
function rgEdit() { const o = CN(); if (!o.rg || !Object.keys(o.rg).length)
    o.rg = JSON.parse(JSON.stringify(RESS)); return o.rg; }
function ressEditHtml(o) {
    const G = RG(), mod = !!(o.rg && Object.keys(o.rg).length);
    return `<h3>Grilles des ressentis proposées</h3>
    <p class="hint">Cochez les grilles proposées aux élèves. Vous pouvez modifier les titres et les niveaux, en ajouter ou en retirer, ou créer vos propres grilles. Elles partent avec le QR de la séance.</p>
    <div class="rg-list">${Object.keys(G).map(g => `<div class="rg-card">
      <div class="row" style="gap:8px;align-items:center"><label class="ck" style="margin:0"><input type="checkbox" data-cnress="${g}" ${o.ress.indexOf(g) >= 0 ? "checked" : ""} aria-label="Proposer ${esc(G[g].t)}"></label>
        <input class="rg-t" data-rgt="${g}" value="${esc(G[g].t)}" aria-label="Titre de la grille">
        <button class="btn small ghost danger" data-action="rgDel" data-g="${g}" aria-label="Supprimer la grille">🗑</button></div>
      <ol class="rg-o">${G[g].o.map((t, j) => `<li><input data-rgo="${g}|${j}" value="${esc(t)}" aria-label="Niveau ${j + 1}"><button class="btn small ghost danger" data-action="rgODel" data-g="${g}" data-i="${j}" ${G[g].o.length <= 2 ? "disabled" : ""} aria-label="Retirer ce niveau">✕</button></li>`).join("")}</ol>
      <button class="btn small" data-action="rgOAdd" data-g="${g}">＋ Niveau</button></div>`).join("")}</div>
    <div class="row" style="margin-top:6px"><button class="btn small primary" data-action="rgNew">＋ Nouvelle grille</button>${mod ? `<button class="btn small ghost" data-action="rgReset">↺ Revenir aux grilles d'origine</button>` : ""}</div>`;
}
const CN_ST = {""")
sub("""      ${o.ress.length ? `<div class="cn-ress">${o.ress.filter(g => RESS[g]).map(g => `<div><span class="opt-l">${RESS[g].t}</span><div class="seg wrap" role="group">${RESS[g].o.map((t, j) =>""",
    """      ${o.ress.length ? `<div class="cn-ress">${o.ress.filter(g => RG()[g]).map(g => `<div><span class="opt-l">${esc(RG()[g].t)}</span><div class="seg wrap" role="group">${RG()[g].o.map((t, j) =>""")
sub("""    <h3>Grilles des ressentis proposées</h3>
    <div class="ck-list">${Object.keys(RESS).map(g => `<label class="ck"><input type="checkbox" data-cnress="${g}" ${o.ress.indexOf(g) >= 0 ? "checked" : ""}> ${RESS[g].t}</label>`).join("")}</div>""",
    """    ${ressEditHtml(o)}""")
sub("""${d.r ? Object.keys(d.r).map(g => RESS[g] ? `<span class="chip">${esc(RESS[g].o[d.r[g]] || "")}</span>` : "").join(" ") : ""}""",
    """${d.r ? Object.keys(d.r).map(g => RG()[g] ? `<span class="chip">${esc(RG()[g].o[d.r[g]] || "")}</span>` : "").join(" ") : ""}""")
# Actions
sub("""        case "cnRess": {""", """        case "rgNew": {
            const G = rgEdit(), id = "g" + uid().slice(0, 6);
            G[id] = { t: "Nouvelle grille", o: ["Niveau 1", "Niveau 2", "Niveau 3"] };
            persist();
            render();
            break;
        }
        case "rgDel": {
            const g = el.dataset.g;
            confirmBox("Supprimer la grille", "« " + RG()[g].t + " » ne sera plus proposée aux élèves. Les réponses déjà reçues restent enregistrées.", "Supprimer", () => {
                const G = rgEdit();
                delete G[g];
                CN().ress = CN().ress.filter(x => x !== g);
                if (!Object.keys(G).length)
                    G.vide = { t: "Ressenti", o: ["Facile", "Moyen", "Difficile"] };
                persist();
                render();
            });
            break;
        }
        case "rgOAdd": {
            const G = rgEdit(), g = el.dataset.g;
            if (G[g]) {
                G[g].o.push("Nouveau niveau");
                persist();
                const sy = scrollY;
                render();
                scrollTo(0, sy);
            }
            break;
        }
        case "rgODel": {
            const G = rgEdit(), g = el.dataset.g;
            if (G[g] && G[g].o.length > 2) {
                G[g].o.splice(+el.dataset.i, 1);
                persist();
                const sy = scrollY;
                render();
                scrollTo(0, sy);
            }
            break;
        }
        case "rgReset":
            confirmBox("Revenir aux grilles d'origine", "Vos titres, niveaux et grilles personnelles seront remplacés par les cinq grilles d'origine.", "Revenir", () => { delete CN().rg; CN().ress = CN().ress.filter(g => RESS[g]); persist(); render(); });
            break;
        case "cnRess": {""")
sub("""    if (d.cninap) {""", """    if (d.rgt) {
        const G = rgEdit();
        if (G[d.rgt]) {
            G[d.rgt].t = t.value.trim() || G[d.rgt].t;
            persist();
        }
        return;
    }
    if (d.rgo) {
        const [g, j] = d.rgo.split("|"), G = rgEdit();
        if (G[g] && G[g].o[+j] != null) {
            G[g].o[+j] = t.value.trim() || G[g].o[+j];
            persist();
        }
        return;
    }
    if (d.cninap) {""")
sub("""/* 8.5.1 · VAL-01 */""", """/* 8.7 · grilles de ressentis */
.rg-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}
.rg-card{border:1px solid var(--line);border-radius:12px;padding:8px 10px;background:#F7FAFE}
.rg-t{flex:1;min-width:0;font-weight:800}
.rg-o{margin:6px 0 6px 18px;padding:0}.rg-o li{display:flex;gap:6px;align-items:center;margin:3px 0}.rg-o input{flex:1;min-width:0}
/* 8.5.1 · VAL-01 */""")
open(p, "w", encoding="utf-8").write(s); print("ok")
