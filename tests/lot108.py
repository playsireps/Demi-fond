#!/usr/bin/env python3
"""8.7.0-alpha · Classe démo supprimable (et remise sur demande) ; Réglages élèves (⚙) : taille du texte, lecture facilitée,
contraste, écoute des consignes, langue, accès au mode enseignant (code) ; l'enseignant choisit les réglages proposés aux tablettes."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

# ---------- Classe démo ----------
sub("""function classesPanel() {
    return `<section class="panel">""", """function demoBoxHtml() {
    const D = S.classes.filter(k => k.demo);
    return D.length ? `<div class="pres-box demo-box"><div class="row between"><b>🎓 Classe de démonstration</b><button class="btn small danger" data-action="demoDel">🗑 Supprimer la classe démo</button></div>
      <p class="hint">« ${D.map(k => esc(k.name)).join(" », « ")} » contient des élèves fictifs pour découvrir l'application. Supprimez-la quand vous avez créé vos classes : elle est retirée complètement (élèves, courses et historique), et vous pourrez la remettre depuis Paramètres › Données & sauvegardes.</p></div>` : "";
}
function classesPanel() {
    return `<section class="panel">${demoBoxHtml()}""")
sub("""        case "classDelete":""", """        case "demoDel": {
            if (race().chrono.status === "running") {
                toast("Arrêtez le chrono avant de supprimer la classe démo.");
                break;
            }
            confirmBox("Supprimer la classe démo", "La classe de démonstration est retirée complètement : élèves fictifs, courses saisies et historique de cette classe. Vos autres classes ne changent pas.", "Supprimer", () => {
                stopTick();
                const ids = S.classes.filter(k => k.demo).map(k => k.id);
                S.classes = S.classes.filter(k => !k.demo);
                S.history = (S.history || []).filter(h => ids.indexOf(h.classId) < 0);
                if (!S.classes.length)
                    S.classes.push({ id: uid(), name: "Ma classe", students: [], races: {} });
                if (!S.classes.some(k => k.id === S.currentClassId))
                    S.currentClassId = S.classes[0].id;
                ui.undo = [];
                persist();
                render();
                toast("Classe démo supprimée.");
            });
            break;
        }
        case "classDelete":""")
sub("""    <div class="btn-row"><button class="btn lane" data-action="exportJson">💾 Exporter une sauvegarde</button>""",
    """    <h3>🎓 Classe de démonstration</h3>
    <p class="hint">${S.classes.some(k => k.demo) ? "La classe démo est présente. Vous pouvez la retirer complètement." : "La classe démo a été retirée. Vous pouvez la remettre pour une présentation ou une formation."}</p>
    <div class="btn-row">${S.classes.some(k => k.demo) ? `<button class="btn danger" data-action="demoDel">🗑 Supprimer la classe démo</button>` : `<button class="btn" data-action="classDemo">＋ Remettre la classe démo</button>`}</div>
    <h3>💾 Sauvegardes</h3>
    <div class="btn-row"><button class="btn lane" data-action="exportJson">💾 Exporter une sauvegarde</button>""")

# ---------- Réglages élèves ----------
sub("""function renderHomeEleve() {""", """/* 8.7 · Réglages des tablettes élèves : proposés par l'enseignant (Paramètres › Affichage), choisis par l'élève (⚙ Réglages) */
const ELV_DEF = { fs: true, easy: true, hc: true, voice: true, lang: true };
function ELV() { const o = S.settings.elv = S.settings.elv || {}; Object.keys(ELV_DEF).forEach(k => { if (o[k] === undefined)
    o[k] = ELV_DEF[k]; }); return o; }
function applyFs() { document.body.classList.toggle("fs1", S.fsz === 1); document.body.classList.toggle("fs2", S.fsz === 2); }
function renderReglEl() {
    const E = ELV(), sw = (on, act, l, d) => `<button class="rg-sw ${on ? "on" : ""}" data-action="${act}" aria-pressed="${!!on}"><b>${l}</b><small>${d}</small><span class="rg-k">${on ? "Activé" : "Désactivé"}</span></button>`;
    $("#main").innerHTML = `<div class="btn-row"><button class="btn small" data-action="go" data-view="home">← Accueil</button></div>
  <section class="panel"><h2>⚙ Réglages</h2>
    ${E.fs ? `<span class="opt-l">🔠 Taille du texte</span><div class="seg" role="group" aria-label="Taille du texte">${[[0, "Normale"], [1, "Grande"], [2, "Très grande"]].map(([v, l]) => `<button data-action="fszSet" data-v="${v}" aria-pressed="${(S.fsz || 0) === v}">${l}</button>`).join("")}</div>` : ""}
    <div class="rg-sws">
    ${E.easy ? sw(S.easy, "easyToggle", "📖 Lecture facilitée", "Plus d'espace entre les lettres et les lignes") : ""}
    ${E.hc ? sw(S.hc, "hcToggle", "◐ Contraste élevé", "En plein soleil ou pour mieux lire") : ""}
    ${E.voice ? sw(pPrefs().voice, "voiceEl", "🔊 Écouter les consignes", "Un bouton « Écouter » lit l'écran à voix haute") : ""}
    </div>
    ${E.lang ? `<span class="opt-l">🌍 Langue · Language</span><div class="seg" role="group" aria-label="Langue"><button data-action="langSet" data-v="fr" aria-pressed="${(S.lang || "fr") === "fr"}">🇫🇷 Français</button><button data-action="langSet" data-v="en" aria-pressed="${S.lang === "en"}">🇬🇧 English</button></div>` : ""}
    ${!E.fs && !E.easy && !E.hc && !E.voice && !E.lang ? `<p class="hint">Aucun réglage n'est proposé par ton enseignant.</p>` : ""}
  </section>
  <section class="panel"><h2>👩‍🏫 Mode enseignant</h2><p class="hint">Réservé à l'enseignant : le code est demandé.</p>
    <div class="btn-row"><button class="btn" data-action="switchRole">👩‍🏫 Passer en mode enseignant</button></div></section>`;
}
function elvCfgHtml() {
    const E = ELV(), ck = (k, l) => `<label class="ck"><input type="checkbox" data-elv="${k}" ${E[k] ? "checked" : ""}> ${l}</label>`;
    return `<section class="card par-sec"><h2>🧒 Tablettes élèves</h2>
    <p class="hint">Réglages que les élèves peuvent changer dans ⚙ Réglages (en haut de leur écran). Le choix part avec le QR de la séance. Le mode enseignant reste accessible depuis ces réglages, avec le code.</p>
    <div class="ck-list">${ck("fs", "🔠 Taille du texte (normale, grande, très grande)")}${ck("easy", "📖 Lecture facilitée")}${ck("hc", "◐ Contraste élevé")}${ck("voice", "🔊 Écouter les consignes")}${ck("lang", "🌍 Langue : français ou anglais")}</div></section>`;
}
/* Bouton « Écouter » (tablette élève) : lit les titres et paragraphes de l'écran */
function listenBtnHtml() { return isEleve() && pPrefs().voice && ELV().voice ? `<button class="btn small hc-btn" data-action="listen" title="Écouter l'écran" aria-label="Écouter l'écran">🔊</button>` : ""; }
function screenText() { const m = $("#main"); if (!m)
    return ""; return [...m.querySelectorAll("h1,h2,h3,p,li,.gx-h,.gx-tag,.bd-title,label,legend,th")].filter(e => e.offsetParent !== null).map(e => e.innerText.trim()).filter(Boolean).slice(0, 40).join(". "); }
function renderHomeEleve() {""")
# Bandeau élève : ⚙ Réglages remplace « Mode enseignant », Aa et ◐ passent dans les réglages
sub("""        : isEleve() ? (ui.view === "home" ? "" : `<button class="btn small" data-action="go" data-view="home">⌂ Accueil</button>`) + `<button class="btn small prof-btn" data-action="switchRole" title="Mode enseignant (code)">👩‍🏫 Mode enseignant</button>`""",
    """        : isEleve() ? (ui.view === "home" ? "" : `<button class="btn small" data-action="go" data-view="home">⌂ Accueil</button>`) + listenBtnHtml() + `<button class="btn small prof-btn" data-action="go" data-view="reglEl" title="Réglages : texte, contraste, écoute, langue, mode enseignant" aria-label="Réglages">⚙ Réglages</button>`""")
sub("""        $("#tbNav").insertAdjacentHTML("afterbegin", `${isEleve() ? `<button class="btn small hc-btn" data-action="easyToggle" aria-pressed="${!!S.easy}" title="Lecture facilitée">Aa</button>` : ""}<button class="btn small hc-btn" data-action="hcToggle\"""",
    """        $("#tbNav").insertAdjacentHTML("afterbegin", `${isEleve() ? "" : `<button class="btn small hc-btn" data-action="hcToggle\"""")
s_idx = s.index("""$("#tbNav").insertAdjacentHTML("afterbegin", `${isEleve() ? "" : `<button class="btn small hc-btn" data-action="hcToggle\"""")
e_idx = s.index("`);", s_idx)
seg = s[s_idx:e_idx]
assert seg.endswith("</button>"), seg[-80:]
s = s[:e_idx] + "`}" + s[e_idx:]
sub("""    document.body.classList.toggle("easy", !!S.easy);""", """    document.body.classList.toggle("easy", !!S.easy);
    applyFs();""")
sub("""const ELEVE_VIEWS = ["diag", """, """const ELEVE_VIEWS = ["reglEl", "diag", """)
sub("""    else if (v === "diag")
        renderDiag();""", """    else if (v === "diag")
        renderDiag();
    else if (v === "reglEl")
        renderReglEl();""")
sub("""        case "easyToggle":
            S.easy = !S.easy;
            persist();
            renderTop();""", """        case "fszSet":
            S.fsz = +el.dataset.v || 0;
            persist();
            renderTop();
            if (ui.view === "reglEl")
                renderReglEl();
            break;
        case "voiceEl":
            pPrefs().voice = !pPrefs().voice;
            persoSave();
            renderTop();
            renderReglEl();
            break;
        case "listen":
            readAloud(screenText());
            break;
        case "easyToggle":
            S.easy = !S.easy;
            persist();
            renderTop();
            if (ui.view === "reglEl")
                renderReglEl();""")
sub("""        case "hcToggle":
            S.hc = !S.hc;
            persist();
            renderTop();""", """        case "hcToggle":
            S.hc = !S.hc;
            persist();
            renderTop();
            if (ui.view === "reglEl")
                renderReglEl();""")
sub("""    if (d.succ) {""", """    if (d.elv) {
        ELV()[d.elv] = !!t.checked;
        persist();
        return;
    }
    if (d.succ) {""")
# Paramètres › Affichage : cette tablette + tablettes élèves
sub("""        eleves: `<section class="card strong par-sec">
    <h2>🖥 Affichage et accessibilité</h2>""", """        eleves: elvCfgHtml() + `<section class="card strong par-sec">
    <h2>🖥 Cette tablette (enseignant)</h2>""")
sub('''["params", "eleves", "🧒 Affichage & accessibilité des élèves", "Taille du texte, contraste, écoute des consignes, langue"]''',
    '''["params", "eleves", "🧒 Affichage & accessibilité", "Réglages proposés aux élèves (texte, contraste, écoute, langue) et affichage de cette tablette"]''')
# QR de séance
sub("""snd: SND(), ev: EVC(), pj: PJ(), om: obsMap(), wu: wuPacket() },""", """snd: SND(), ev: EVC(), pj: PJ(), om: obsMap(), wu: wuPacket(), el: ELV() },""")
sub("""    st.wuEl = s_.wu && Array.isArray(s_.wu.L) ? s_.wu : null;""", """    st.wuEl = s_.wu && Array.isArray(s_.wu.L) ? s_.wu : null;
    if (s_.el && typeof s_.el === "object")
        st.elv = s_.el;""")
# Textes qui parlaient de l'ancien bouton
sub("""Pour revenir : bouton « 👩‍🏫 Mode enseignant » en haut à droite, puis le code.""", """Pour revenir : bouton « ⚙ Réglages » en haut à droite, puis « Mode enseignant » et le code.""")
sub("""/* 8.7 · grilles de ressentis */""", """/* 8.7 · réglages élèves */
body.fs1 #main{font-size:115%}body.fs2 #main{font-size:130%}
body.fs1 #main h2,body.fs2 #main h2{font-size:1.25em}
.rg-sws{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px;margin:10px 0}
.rg-sw{display:flex;flex-direction:column;align-items:flex-start;gap:2px;padding:12px 14px;border:2px solid var(--line);border-radius:14px;background:#fff;font:inherit;text-align:left;cursor:pointer;min-height:64px}
.rg-sw small{color:var(--muted)}.rg-sw .rg-k{margin-top:4px;font-size:13px;font-weight:800;color:var(--muted)}
.rg-sw.on{border-color:var(--good);background:var(--good-soft)}.rg-sw.on .rg-k{color:var(--good)}
.demo-box{border-color:#F59A1B;background:#FFF7EA}
/* 8.7 · grilles de ressentis */""")
open(p, "w", encoding="utf-8").write(s); print("ok")
