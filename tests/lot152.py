# 8.12.0 · Retour à la page précédente (historique de navigation enseignant) ; Contrats séparé en deux pages :
# « Attentes de l'enseignant » (projet/contrats) et « Projet de l'élève » (projet/projEl)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
# --- historique
sub('''function profBackBtn() {
    return `<button class="btn small" data-action="go" data-view="home">← ⌂ Accueil</button>`;
}''','''/* Nom court d'une page enseignant, pour le bouton « ← Retour » */
function pgName(v, sb) {
    const F = { home: "Accueil", course: "Chrono", carnetcfg: "Carnet de l'élève", bilans: "Bilans" }, P2 = { lecon: "Leçon du jour", eleves: "Élèves", prog: "Séquence", warm: "Échauffement", courses: "Courses & séries", obs: "Évaluation" };
    if (v === "prep" && P2[sb])
        return P2[sb];
    if (v === "projet")
        return sb === "projEl" ? "Projet de l'élève" : "Attentes de l'enseignant";
    let L = "";
    Object.keys(UNI_REF).forEach(k => UNI_REF[k].forEach(r => { if (!L && r[0] === v && (r[1] || "") === (sb || ""))
        L = r[2].replace(/^\\S+\\s/, ""); }));
    if (L)
        return L;
    if (F[v])
        return F[v];
    const P_ = SECT[sectOf(v, sb)] || SECT[v];
    return P_ ? P_.t : "page précédente";
}
function profBackBtn() {
    const H = ui.hist || [], h = H[H.length - 1];
    return h ? `<button class="btn small" data-action="goBack" title="Revenir à la page précédente">← ${esc(pgName(h.v, h.s))}</button>` : `<button class="btn small" data-action="go" data-view="home">← ⌂ Accueil</button>`;
}''')
sub('''    if (ui.view !== view)
        ui.prevView = ui.view;''','''    if (ui.view !== view)
        ui.prevView = ui.view;
    if (isProf() && !ui._back && ui.view && (ui.view !== view || (sub && ui.sub !== sub))) {
        ui.hist = (ui.hist || []).filter(h => !(h.v === ui.view && h.s === ui.sub));
        ui.hist.push({ v: ui.view, s: ui.sub });
        if (ui.hist.length > 30)
            ui.hist.shift();
    }
    if (view === "home")
        ui.hist = [];''')
sub('''        case "go":
            if (el.dataset.psg)''','''        case "goBack": {
            const h = (ui.hist || []).pop();
            ui._back = true;
            try { go(h ? h.v : "home", h ? h.s : ""); } finally { ui._back = false; }
            break;
        }
        case "go":
            if (el.dataset.psg)''')
# pas de second bouton de retour dans « Je prépare »
sub('''ban = SK === "u2" && isProf() && !isLec ? `<div class="btn-row"><button class="btn small primary" data-action="go" data-view="prep" data-sub="lecon">← Retour à la leçon</button></div>` + leconBanHtml() : "";''','''ban = SK === "u2" && isProf() && !isLec ? leconBanHtml() : "";''')
# --- deux pages
sub('''    ${row("🎯", "Contrats", imposed() ? "contrat imposé par l'enseignant" : "projet choisi par l'élève", "projet", "contrats")}''','''    ${row("🎯", "Attentes de l'enseignant", `attendu en % de VMA · ${(cs.length ? cs : [course()]).map(c => withCourse(c.id, () => { const AC = ctRace().att.c; return esc(cShort(c)) + " " + (AC && ctRng(AC) ? ctAttTxt(AC) : ctSerTxt()) + " %"; })).join(" · ")}${formeList().length ? ` · ${formeList().length} élève(s) en petite forme` : ""}`, "projet", "contrats")}
    ${row("🗒", "Projet de l'élève", imposed() ? "aucun : contrat imposé par l'enseignant" : "choisi par l'élève (tablette ou tableau des élèves), validé ou ajusté par l'enseignant", "projet", "projEl")}''')
sub('''        (ui.sub === "eleve" ? renderPjProf : (ui.sub === "pilotage" || ui.sub === "contrats" || !ui.sub) && isProf() ? renderPilotage : renderVma)();''','''        (ui.sub === "eleve" ? renderPjProf : (ui.sub === "pilotage" || ui.sub === "contrats" || ui.sub === "projEl" || !ui.sub) && isProf() ? renderPilotage : renderVma)();''')
sub('''function renderPilotage() {
    if (ui.sub === "pilotage")
        ui.ctPilOn = true;
    if (ui.sub === "pilotage" || !ui.sub)
        ui.sub = "contrats";''','''function renderPilotage() {
    if (ui.sub === "pilotage") {
        ui.ctPilOn = true;
        ui.sub = "projEl";
    }
    if (!ui.sub)
        ui.sub = "contrats";
    const pageEl = ui.sub === "projEl";
    ui.sub = "contrats";
    try { renderPilotage0(); } finally { ui.sub = pageEl ? "projEl" : "contrats"; }
    const M = $("#main"), nv = M.querySelector(".ct-nav"), fo = M.querySelector('[data-action="formeOpen"]'), foR = fo ? fo.closest(".row") : null, obj = M.querySelector("#ctObj"), att = M.querySelector("#ctAtt");
    if (nv)
        nv.remove();
    if (pageEl) {
        [M.querySelector(".ct-def"), att, foR].forEach(x => { if (x)
            x.remove(); });
        if (!M.querySelector(".pj-val") && obj)
            obj.insertAdjacentHTML("afterend", `<section class="panel"><h2>🗒 Projet de l'élève</h2><p>Contrat imposé par l'enseignant : l'élève court à l'attendu, sans projet à choisir. Pour laisser l'élève choisir son projet, passez le contrat en « choisi par l'élève » dans les Attentes de l'enseignant.</p></section>`);
    }
    else if (obj) {
        if (foR && att)
            att.parentNode.insertBefore(foR, att);
        let x = obj;
        while (x) {
            const n = x.nextElementSibling;
            x.remove();
            x = n;
        }
    }
}
function renderPilotage0() {''')
# titres
sub('''        projet: ["Projet de course", c.name],''','''        projet: [ui.sub === "projEl" ? "Projet de l'élève" : ui.sub === "contrats" ? "Attentes de l'enseignant" : "Projet de course", c.name],''')
sub('''        return sub === "contrats" ? "prepare" : sub;''','''        return sub === "contrats" || sub === "projEl" ? "prepare" : sub;''')
open(p,'w',encoding='utf-8').write(s); print('ok')
