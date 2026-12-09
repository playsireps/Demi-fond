#!/usr/bin/env python3
"""8.5.1-alpha · VAL-01 : autotest de l'appareil et grille de validation sur iPad (enseignant et élève).
Vérifications automatiques sur données fictives (aucune donnée d'élève lue ni transmise), grille de contrôles manuels,
rapport à copier, partager ou enregistrer. Accès : Paramètres › Application, et À propos (toutes tablettes)."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

DIAG = r'''
/* =====================================================================
   8.5.1 · VAL-01 · Vérifier cet appareil (iPad mini 2 / iOS 12 en priorité)
   Données fictives uniquement ; les réponses de la grille restent sur la tablette (clé séparée).
   ===================================================================== */
const VAL_KEY = "demifond-val01";
function valStore() { let o = null; try {
    o = JSON.parse(localStorage.getItem(VAL_KEY) || "null");
}
catch (e) {
    o = null;
} if (!o || typeof o !== "object")
    o = {}; o.m = o.m || {}; o.n = o.n || {}; return o; }
function valSave(o) { try {
    localStorage.setItem(VAL_KEY, JSON.stringify(o));
}
catch (e) { } }
const VAL_MAN = [
    ["prof", "🧑‍🏫 Tablette enseignant", [
            ["m1", "Installée sur l'écran d'accueil : l'application s'ouvre en plein écran, sans barre Safari."],
            ["m2", "Mode avion activé : l'application s'ouvre et fonctionne (puis désactiver le mode avion)."],
            ["m3", "Séquence : régler l'ouverture (Avant / Après), dater une séance aujourd'hui, « ▶ Lancer la leçon du jour » ouvre la course."],
            ["m4", "Fiche du cycle (PDF) : elle s'affiche, toutes les pages sont lisibles, « ✕ Fermer » ramène à l'application."],
            ["m5", "Élèves : un absent et un inapte, groupes confiés à l'inapte, « Tout le monde présent »."],
            ["m6", "Échauffement : ajouter une suggestion, modifier une durée, l'imposer."],
            ["m7", "Leçon du jour : chrono, appuis +1 rapides, signaux sonores audibles."],
            ["m8", "QR de séance affiché ; « Récupérer les saisies » lit le QR d'une tablette élève."]
        ]],
    ["eleve", "🧒 Tablette élève", [
            ["e1", "Le QR de séance est lu par la caméra (sinon : « 📷 Mode photo » sur la tablette enseignant)."],
            ["e2", "En EPS : le bandeau Avant / Pendant / Après affiche les bonnes dates."],
            ["e3", "Avant le jour de la séance : « Avant » ouvert, la course reste fermée."],
            ["e4", "Carnet : l'échauffement imposé s'affiche, ou l'élève choisit le sien."],
            ["e5", "Carnet de l'élève inapte : seules les cases demandées, saisie possible."],
            ["e6", "Envoi des saisies : le QR est lu par la tablette enseignant et les données arrivent."],
            ["e7", "Après la séance (J + 1) : « Après » reste ouvert et la saisie fonctionne."],
            ["e8", "Saisie au clavier dans le carnet : le texte reste visible, pas de décalage d'écran."]
        ]]
];
const VAL_ST = { ok: ["✓", "Réussi"], ko: ["✗", "Échec"], na: ["—", "Non testé"] };
function valEnv() {
    const ua = navigator.userAgent || "", m = ua.match(/OS (\d+)_(\d+)(?:_(\d+))?/), ios = m ? m[1] + "." + m[2] + (m[3] ? "." + m[3] : "") : null;
    const inst = !!(window.navigator.standalone || (window.matchMedia && window.matchMedia("(display-mode: standalone)").matches));
    return { ua, ios, inst, scr: screen.width + " × " + screen.height + " (px CSS) · ratio " + (window.devicePixelRatio || 1), now: new Date() };
}
async function valTimed(fn) { const t0 = performance.now(); const r = await fn(); return { r, ms: Math.round((performance.now() - t0) * 10) / 10 }; }
/* QR : fabrication puis lecture d'images, comme une tablette qui scanne (paquet fictif) */
async function valQR(plain) {
    const fake = { k: "T", v: 1, cls: { id: "test", name: "Classe test", st: Array.from({ length: 28 }, (_, i) => ["t" + i, "Élève", "Test " + (i + 1), "Groupe " + (i % 4 + 1), 10 + i % 6, 1]) }, note: "Données fictives · é è à ç · 3 × 500 m" };
    const pay = await encodePacket(fake, plain), parts = chunkQR(pay, "T", plain ? 300 : 700), got = [];
    const cv = document.createElement("canvas"), ctx = cv.getContext("2d");
    for (let i = 0; i < parts.length; i++) {
        const img = new Image();
        await new Promise((ok, ko) => { img.onload = ok; img.onerror = () => ko(new Error("image QR")); img.src = qrDataURL(parts[i]); });
        const r = await decodeImageSource(img, img.width, img.height, cv, ctx, 0, true);
        const pp = r && r.length ? parsePart(r[0]) : null;
        if (!pp)
            throw new Error("QR " + (i + 1) + "/" + parts.length + " non lu");
        got[pp.i - 1] = pp.data;
    }
    const back = await decodePacket(got.join(""));
    if (JSON.stringify(back) !== JSON.stringify(fake))
        throw new Error("contenu différent après lecture");
    return parts.length + " QR · " + (pay[0] === "Z" ? "compressé" : "non compressé");
}
function valPdf() {
    const doc = new PDFDoc();
    [1, 2].forEach(n => { doc.addPage(); doc.text("Fiche de test VAL-01 · page " + n + " / 2", 20, 30, { size: 16, bold: true }); doc.text(n === 1 ? "Faites défiler : la page 2 doit apparaître." : "Page 2 visible : le test est réussi.", 20, 45, { size: 12 }); });
    return doc.blob("Fiche de test VAL-01");
}
async function valRun() {
    const R = [], add = (id, l, st, d) => R.push({ id, l, st, d });
    const E = valEnv();
    add("ios", "Système", E.ios ? (+E.ios.split(".")[0] <= 12 ? "info" : "ok") : "info", E.ios ? "iOS / iPadOS " + E.ios : "pas un iPad ou iPhone : " + E.ua.slice(0, 80));
    add("inst", "Application installée", E.inst ? "ok" : "warn", E.inst ? "ouverte depuis l'écran d'accueil" : "ouverte dans le navigateur : installez-la (Partager › Sur l'écran d'accueil)");
    add("date", "Date et heure de l'appareil", "info", E.now.toLocaleString("fr-FR") + " · à vérifier : la fenêtre Avant / Pendant / Après en dépend");
    try {
        const big = new Array(100001).join("x"), k = VAL_KEY + "-t";
        localStorage.setItem(k, big);
        const ok = localStorage.getItem(k) === big;
        localStorage.removeItem(k);
        const used = (localStorage.getItem("demifond-eps-v1") || "").length;
        add("store", "Enregistrement sur la tablette", ok ? "ok" : "ko", (ok ? "écriture et lecture de 100 Ko réussies" : "lecture différente") + " · données de l'application : " + Math.round(used / 1024) + " Ko");
    }
    catch (e) {
        add("store", "Enregistrement sur la tablette", "ko", "impossible d'écrire : " + e.message + " (navigation privée ou stockage plein ?)");
    }
    try {
        if (!("serviceWorker" in navigator))
            add("sw", "Hors connexion", "ko", "service worker absent");
        else {
            const reg = await navigator.serviceWorker.getRegistration(), keys = window.caches ? await caches.keys() : [], mine = keys.filter(k => /^demi-fond-v/.test(k));
            let idx = false;
            if (mine.length) {
                const c = await caches.open(mine[mine.length - 1]);
                idx = !!(await c.match("./index.html")) || !!(await c.match("./"));
            }
            add("sw", "Hors connexion", reg && idx ? "ok" : "warn", reg ? (idx ? "prêt · cache " + mine.join(", ") : "cache incomplet : ouvrez l'application une fois avec Internet") : "service worker pas encore installé");
        }
    }
    catch (e) {
        add("sw", "Hors connexion", "warn", e.message);
    }
    const F = [["TextEncoder", !!window.TextEncoder], ["Compression QR", !!window.CompressionStream], ["Décompression native", !!window.DecompressionStream], ["WebAssembly", typeof WebAssembly === "object"], ["Lecteur QR rapide (ZXing)", !!zxReady], ["Lecteur QR de secours (jsQR)", typeof jsQR === "function"], ["Détecteur QR du système", "BarcodeDetector" in window], ["Caméra", !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia)], ["Son (Web Audio)", !!(window.AudioContext || window.webkitAudioContext)], ["Partage", !!navigator.share]];
    add("feat", "Fonctions du navigateur", F.some(x => (x[0] === "TextEncoder" || x[0] === "Caméra") && !x[1]) ? "warn" : "ok", F.map(x => (x[1] ? "✓ " : "✗ ") + x[0]).join(" · "));
    for (const plain of [false, true]) {
        try {
            const t = await valTimed(() => valQR(plain));
            add(plain ? "qrP" : "qrZ", plain ? "QR « mode photo » : fabrication et lecture" : "QR de séance : fabrication et lecture", "ok", t.r + " · " + t.ms + " ms");
        }
        catch (e) {
            add(plain ? "qrP" : "qrZ", plain ? "QR « mode photo » : fabrication et lecture" : "QR de séance : fabrication et lecture", plain ? "ko" : "warn", e.message + (plain ? "" : " · le mode photo reste possible"));
        }
    }
    try {
        const t = todayKey(), plus = n => { const d = new Date(); d.setDate(d.getDate() + n); return todayKey(d); };
        const ok = /^\d{4}-\d{2}-\d{2}$/.test(t) && dDiff(plus(3), t) === 3 && dDiff(plus(-2), t) === -2 && dDiff("2027-03-28", "2027-03-27") === 1 && dDiff("2026-10-25", "2026-10-24") === 1 && dDiff("2027-01-01", "2026-12-31") === 1;
        add("win", "Calcul des jours (fenêtre de séance)", ok ? "ok" : "ko", ok ? "aujourd'hui = " + t + " ; écarts justes, changements d'heure compris" : "écart de jours faux : prévenir le développeur");
    }
    catch (e) {
        add("win", "Calcul des jours (fenêtre de séance)", "ko", e.message);
    }
    try {
        const t = await valTimed(() => valPdf());
        add("pdf", "Fabrication d'une fiche PDF", t.r && t.r.size > 500 ? "ok" : "ko", Math.round(t.r.size / 1024) + " Ko · " + t.ms + " ms · ouvrez-la ci-dessous pour vérifier l'affichage");
    }
    catch (e) {
        add("pdf", "Fabrication d'une fiche PDF", "ko", e.message);
    }
    try {
        const t = await valTimed(() => { persist(); });
        add("persist", "Durée d'un enregistrement", t.ms < 60 ? "ok" : "warn", t.ms + " ms (à chaque saisie)");
        const V = isProf() ? [["home", ""], ["prep", "prog"], ["prep", "eleves"], ["projet", "contrats"], ["course", ""], ["bilans", "synthese"]] : [["home", ""], ["eps", ""], ["carnet", ""]];
        const v0 = ui.view, s0 = ui.sub, T = [];
        for (const [v, sb] of V) {
            ui.view = v;
            ui.sub = sb;
            const tt = await valTimed(() => { render(); });
            T.push(v + (sb ? "/" + sb : "") + " " + Math.round(tt.ms) + " ms");
        }
        ui.view = v0;
        ui.sub = s0;
        const worst = Math.max.apply(null, T.map(x => +x.split(" ").slice(-2)[0]));
        add("perf", "Affichage des écrans", worst < 400 ? "ok" : "warn", T.join(" · "));
    }
    catch (e) {
        add("perf", "Affichage des écrans", "warn", e.message);
    }
    return R;
}
function valReport() {
    const E = valEnv(), o = valStore(), R = ui.diag || [];
    const L = ["RunNEPS · Demi-fond · rapport VAL-01", "Version " + APP_INFO.version + " · " + E.now.toLocaleString("fr-FR"), "Tablette : " + (isProf() ? "enseignant" : "élève") + " · " + (E.ios ? "iOS " + E.ios : "autre système") + " · " + E.scr, "Navigateur : " + E.ua, "", "VÉRIFICATIONS AUTOMATIQUES" + (R.length ? "" : " : non lancées")];
    R.forEach(r => L.push("[" + { ok: "OK", ko: "ÉCHEC", warn: "ATTENTION", info: "INFO" }[r.st] + "] " + r.l + " : " + r.d));
    VAL_MAN.forEach(([k, t, items]) => { L.push("", t.replace(/^\S+\s/, "").toUpperCase()); items.forEach(([id, l]) => { const st = o.m[id] || "na"; L.push("[" + VAL_ST[st][1].toUpperCase() + "] " + l + (o.n[id] ? " · Note : " + o.n[id] : "")); }); });
    if (o.n.gen)
        L.push("", "REMARQUES : " + o.n.gen);
    return L.join("\n");
}
function renderDiag() {
    const o = valStore(), R = ui.diag, E = valEnv(), icon = { ok: "✓", ko: "✗", warn: "!", info: "ⓘ" };
    const cnt = st => VAL_MAN.reduce((a, g) => a + g[2].filter(x => (o.m[x[0]] || "na") === st).length, 0);
    $("#main").innerHTML = `<div class="btn-row">${isProf() ? `<button class="btn small" data-action="go" data-view="params">← Paramètres</button>` : `<button class="btn small" data-action="go" data-view="home">← Accueil</button>`}</div>
  <section class="panel"><h2>🩺 Vérifier cet appareil · VAL-01</h2>
    <p class="ck-sub">À faire sur l'iPad mini 2 (iOS 12), sur une tablette enseignant et sur une tablette élève. Les vérifications automatiques utilisent des données fictives : aucune donnée d'élève n'est lue ni envoyée. Le rapport ne contient pas de nom d'élève ; n'en écrivez pas dans les notes.</p>
    <p><b>Cet appareil :</b> ${E.ios ? "iOS " + esc(E.ios) : "autre système"} · ${esc(E.scr)} · ${E.inst ? "application installée" : "ouverte dans le navigateur"} · tablette ${isProf() ? "enseignant" : "élève"}</p>
    <div class="btn-row"><button class="btn primary" data-action="valRun" ${ui.diagBusy ? "disabled" : ""}>${ui.diagBusy ? "⏳ Vérification en cours…" : R ? "↻ Relancer les vérifications" : "▶ Lancer les vérifications automatiques"}</button><button class="btn" data-action="valPdf">📄 Ouvrir la fiche de test (2 pages)</button><button class="btn" data-action="valBeep">🔔 Tester le son</button></div>
    ${R ? `<ul class="val-list">${R.map(r => `<li class="val-${r.st}"><span class="val-i">${icon[r.st]}</span><span><b>${esc(r.l)}</b><br><span class="ck-sub">${esc(r.d)}</span></span></li>`).join("")}</ul>` : ""}
  </section>
  ${VAL_MAN.map(([k, t, items]) => `<section class="panel"><h2>${t}</h2>${k === (isProf() ? "eleve" : "prof") ? `<p class="hint">À faire sur l'autre tablette ; vous pouvez aussi noter ici ce que vous avez observé.</p>` : ""}
    ${items.map(([id, l]) => { const st = o.m[id] || "na"; return `<div class="val-row"><p>${esc(l)}</p><div class="seg" role="group" aria-label="Résultat">${["ok", "ko", "na"].map(v => `<button data-action="valSet" data-id="${id}" data-v="${v}" aria-pressed="${st === v}">${VAL_ST[v][0]} ${VAL_ST[v][1]}</button>`).join("")}</div>
      <input type="text" data-valn="${id}" value="${esc(o.n[id] || "")}" placeholder="Note (ce qui s'est passé, message affiché…)" aria-label="Note"></div>`; }).join("")}</section>`).join("")}
  <section class="panel"><h2>📋 Rapport</h2>
    <p class="ck-sub">Contrôles manuels : ${cnt("ok")} réussi(s), ${cnt("ko")} en échec, ${cnt("na")} non testé(s).</p>
    <label class="f">Remarques générales<textarea rows="3" data-valn="gen">${esc(o.n.gen || "")}</textarea></label>
    <div class="btn-row"><button class="btn primary" data-action="valCopy">📋 Copier le rapport</button>${navigator.share ? `<button class="btn" data-action="valShare">📤 Partager (mail, message…)</button>` : ""}<button class="btn" data-action="valTxt">💾 Enregistrer le rapport</button><button class="btn ghost danger" data-action="valReset">Effacer mes réponses</button></div>
    <textarea id="valOut" rows="8" readonly aria-label="Texte du rapport" style="width:100%;margin-top:8px;font-size:13px">${esc(valReport())}</textarea>
  </section>`;
}
'''
sub("""function renderParams() {""", DIAG + """function renderParams() {""")
sub("""    else if (v === "carnetcfg")""", """    else if (v === "diag")
        renderDiag();
    else if (v === "carnetcfg")""")
sub("""const ELEVE_VIEWS = ["home", """, """const ELEVE_VIEWS = ["diag", "home", """)
sub("""    <div class="btn-row"><button class="btn" data-action="updCheck">🔄 Rechercher une mise à jour</button><button class="btn" data-action="instOpen">📲 Installer l'application</button></div>""",
    """    <div class="btn-row"><button class="btn" data-action="updCheck">🔄 Rechercher une mise à jour</button><button class="btn" data-action="instOpen">📲 Installer l'application</button><button class="btn" data-action="go" data-view="diag">🩺 Vérifier cet appareil</button></div>""")
sub("""    <div class="row"><button class="btn small" data-action="updCheck">🔄 Rechercher une mise à jour</button></div>""",
    """    <div class="row"><button class="btn small" data-action="updCheck">🔄 Rechercher une mise à jour</button><button class="btn small" data-action="valGo">🩺 Vérifier cet appareil</button></div>""")
sub("""        case "about":
            showAbout();
            break;""", """        case "about":
            showAbout();
            break;
        case "valGo":
            closeModal();
            go("diag");
            break;
        case "valRun": {
            if (ui.diagBusy)
                break;
            ui.diagBusy = true;
            renderDiag();
            valRun().then(R => { ui.diag = R; }).catch(e => { ui.diag = [{ id: "err", l: "Vérification interrompue", st: "ko", d: e.message }]; }).then(() => { ui.diagBusy = false; if (ui.view === "diag")
                renderDiag(); });
            break;
        }
        case "valPdf":
            pdfView("fiche-test-VAL-01.pdf", valPdf());
            break;
        case "valBeep":
            tone({ force: true, f: 880, dur: 0.25 });
            setTimeout(() => tone({ force: true, f: 1320, dur: 0.35 }), 350);
            break;
        case "valSet": {
            const o = valStore();
            o.m[el.dataset.id] = el.dataset.v;
            valSave(o);
            const sy = scrollY;
            renderDiag();
            scrollTo(0, sy);
            break;
        }
        case "valCopy": {
            const ta = $("#valOut");
            ta.value = valReport();
            let ok = false;
            try {
                ta.removeAttribute("readonly");
                ta.focus();
                ta.setSelectionRange(0, ta.value.length);
                ok = document.execCommand("copy");
                ta.setAttribute("readonly", "");
            }
            catch (e) { }
            if (!ok && navigator.clipboard)
                navigator.clipboard.writeText(ta.value).then(() => toast("Rapport copié."), () => toast("Sélectionnez le texte du rapport puis copiez-le."));
            else
                toast(ok ? "Rapport copié : collez-le dans un mail ou un message." : "Sélectionnez le texte du rapport puis copiez-le.");
            break;
        }
        case "valShare":
            navigator.share({ title: "Rapport VAL-01 · Demi-fond", text: valReport() }).catch(() => { });
            break;
        case "valTxt":
            download("rapport-VAL-01-" + todayKey() + ".txt", new Blob([valReport()], { type: "text/plain;charset=utf-8" }));
            break;
        case "valReset":
            confirmBox("Effacer mes réponses", "Les réponses et notes de la grille VAL-01 de cette tablette seront effacées.", "Effacer", () => { valSave({}); ui.diag = null; renderDiag(); });
            break;""")
sub("""    if (d.wname) {""", """    if (d.valn) {
        const o = valStore();
        o.n[d.valn] = t.value.trim();
        valSave(o);
        const out = $("#valOut");
        if (out)
            out.value = valReport();
        return;
    }
    if (d.wname) {""")
sub("""/* 8.5 · contrats */""", """/* 8.5.1 · VAL-01 */
.val-list{list-style:none;margin:10px 0 0;padding:0}
.val-list li{display:flex;gap:10px;align-items:flex-start;padding:8px 0;border-top:1px solid var(--line)}
.val-i{flex:0 0 30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;color:#fff;background:#6B7A90}
.val-ok .val-i{background:#1E8E4F}.val-ko .val-i{background:#C62828}.val-warn .val-i{background:#E08600}.val-info .val-i{background:#2B6CB0}
.val-row{border-top:1px solid var(--line);padding:8px 0}.val-row p{margin:0 0 6px}.val-row input{width:100%;margin-top:6px}
/* 8.5 · contrats */""")
sub("""v !== "home" && v !== "uni" && v !== "params" &&""", """v !== "home" && v !== "uni" && v !== "params" && v !== "diag" &&""")
open(p, "w", encoding="utf-8").write(s); print("ok")
