# 8.9.0 · Boîte à outils simplifiée (outils réunis, « à quoi ça sert »), outil « Ma vitesse » (départ et arrivée au clic),
# outil « Ma fréquence cardiaque » (pouls au repos expliqué, comptage, tapotement, caméra indicative) et FCE en pourcentages
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# ---------- boîte à outils : 6 familles, chaque outil dit à quoi il sert
a=s.index('const TB_CATS = ['); b=s.index('const tbKey',a)
s=s[:a]+'''const TB_CATS = [["🧮 Calculer", "Pour connaître ma vitesse et préparer mes allures", [{ t: "🏃 Ma vitesse", d: "Je rentre la distance, je touche Départ puis Arrivée : l'outil calcule ma vitesse, mon allure et mon % de VMA.", v: "tSpeed", k: "speed" }, { t: "🧮 Les calculateurs", d: "Vitesse, allure, distance ou durée ; % de VMA et vitesse cible ; temps de passage ; repères sur la piste.", a: "tCalc", k: "base", subs: [["base", "Vitesse, allure, distance, durée"], ["vma", "% VMA et vitesse cible"], ["pass", "Temps de passage"], ["piste", "Repères sur la piste"]] }], "c1"],
    ["⏱ Chronométrer", "Pour mesurer un temps et rythmer ma course", [{ t: "⏱ Chronomètre", d: "Pour mesurer un temps, avec des temps intermédiaires.", v: "tSw" }, { t: "⏲ Minuteur, intervalles et signaux", d: "Pour courir une durée, alterner effort et récupération, ou garder une allure régulière avec un signal sonore.", a: "tTimeOpen", k: "min", subs: [["min", "Minuteur et compte à rebours"], ["int", "Programmateur d'intervalles"], ["sig", "Générateur de signaux"]] }], "c2"],
    ["❤️ Mon cœur et mon effort", "Pour connaître mon cœur et doser mon effort", [{ t: "❤️ Ma fréquence cardiaque", d: "Je mesure mon pouls au repos, je calcule ma FC max et les fréquences à viser selon l'effort (FCE).", v: "tFc", k: "fc" }, { t: "😮‍💨 Mon échelle de ressenti", d: "Respiration, parole, effort : je sais à quel niveau je cours.", v: "tRpe" }], "c3"],
    ["🗓 Mes séances personnelles", "Pour m'entraîner seul, en dehors de l'EPS", [{ t: "🧱 Constructeur de séances", d: "J'assemble mes blocs : échauffement, course, récupération.", v: "pBuilder" }, { t: "▶ Chronomètre de séance", d: "Il joue ma séance personnelle, avec les signaux et les annonces.", a: "pRunOpen", v: "pRun" }], "c2"],
    ["📖 Fiches pratiques", "Pour pratiquer en sécurité", [{ t: "🔥 Les échauffements", d: "Des exercices et des échauffements guidés.", v: "pEchauf" }, { t: "🧘 La récupération", d: "Des fiches pour le retour au calme.", v: "pRecup" }, { t: "🦺 La sécurité", d: "Avant de partir, et quand s'arrêter.", v: "pSecu" }, { t: "🔤 Le lexique du coureur", d: "Les mots du demi-fond expliqués.", v: "tLex" }], "c4"],
    ["🎓 Comprendre en jouant", "Pour apprendre à mon rythme", [{ t: "💬 Les mini-BD", d: "11 histoires courtes pour comprendre.", v: "tBdList" }, { t: "❓ Les quiz", d: "Des situations, des réponses expliquées.", v: "tQuizList" }, { t: "🧠 Mes connaissances", d: "Ce que j'ai lu et ce que je sais.", v: "tKnow" }, { t: "🃏 Mes cartes de compétences", d: "Ma collection, sans classement.", a: "cdOpen", v: "tCards" }], "c4"]];
/* Un outil réuni reste visible si au moins une de ses parties est proposée par l'enseignant */
function tbVisible(o, off) { return o.subs ? o.subs.some(x => off.indexOf(x[0]) < 0) : off.indexOf(tbKey(o)) < 0; }
function tbFirstKey(o, off) { const x = o.subs ? o.subs.find(y => off.indexOf(y[0]) < 0) : null; return x ? x[0] : o.k; }
'''+s[b:]
sub('''    const cat = (t, sub, items, cl) => { items = items.filter(o => off.indexOf(tbKey(o)) < 0);''','''    const cat = (t, sub, items, cl) => { items = items.filter(o => tbVisible(o, off)).map(o => o.subs ? Object.assign({}, o, { k: tbFirstKey(o, off) }) : o);''')
sub('''<h2 class="bd-title">Je deviens autonome</h2><p>Les mêmes outils pour l'EPS et pour mon entraînement personnel.</p></div></header>''','''<h2 class="bd-title">Je deviens autonome</h2><p>Les mêmes outils pour l'EPS et pour mon entraînement personnel. Chaque outil dit à quoi il sert.</p></div></header>''')
sub('''    ${TB_CATS.map(c => `<h3>${esc(c[0])}</h3><div class="prog-chips">${c[2].map(o => `<button class="pg-chip ${off.indexOf(tbKey(o)) < 0 ? "on" : ""}" data-action="tbTog" data-k="${tbKey(o)}">${off.indexOf(tbKey(o)) < 0 ? "✓ " : ""}${esc(o.t)}</button>`).join("")}</div>`).join("")}''','''    ${TB_CATS.map(c => `<h3>${esc(c[0])}</h3><div class="prog-chips">${c[2].map(o => (o.subs || [[tbKey(o), o.t]]).map(([k, l]) => `<button class="pg-chip ${off.indexOf(k) < 0 ? "on" : ""}" data-action="tbTog" data-k="${k}">${off.indexOf(k) < 0 ? "✓ " : ""}${esc(l)}</button>`).join("")).join("")}</div>`).join("")}''')
# onglets des calculateurs et des minuteurs : seulement ceux proposés
sub('''<div class="seg wrap tb-tabs" role="tablist">${[["base", "Vitesse, allure, distance, durée"], ["vma", "% VMA et vitesse cible"], ["pass", "Temps de passage"], ["piste", "Repères sur la piste"]].map(''','''<div class="seg wrap tb-tabs" role="tablist">${[["base", "Vitesse, allure, distance, durée"], ["vma", "% VMA et vitesse cible"], ["pass", "Temps de passage"], ["piste", "Repères sur la piste"]].filter(x => !isEleve() || tbOff().indexOf(x[0]) < 0 || x[0] === tab).map(''')
sub('''<div class="seg wrap tb-tabs" role="tablist">${[["min", "Minuteur et compte à rebours"], ["int", "Intervalles"], ["sig", "Signaux sonores"]].map(''','''<div class="seg wrap tb-tabs" role="tablist">${[["min", "Minuteur et compte à rebours"], ["int", "Intervalles"], ["sig", "Signaux sonores"]].filter(x => !isEleve() || tbOff().indexOf(x[0]) < 0 || x[0] === k).map(''')

# ---------- nouveaux écrans
sub('''"tCalc", "tTime", "tSw", "tRpe", "tLex",''','''"tCalc", "tTime", "tSw", "tSpeed", "tFc", "tRpe", "tLex",''', 2)
sub('''    else if (v === "tSw")
        renderTSw();''','''    else if (v === "tSw")
        renderTSw();
    else if (v === "tSpeed")
        renderTSpeed();
    else if (v === "tFc")
        renderTFc();''')

sub('''/* ---------- Échelle de ressenti en cinq niveaux ---------- */''','''/* ---------- 8.9 · Ma vitesse : distance saisie, départ et arrivée au clic ---------- */
function spMe() { const sid = S.cnSid || (typeof epsMe === "function" && epsMe() ? epsMe().id : null), s_ = sid ? cls().students.find(x => x.id === sid) : null; return s_ || null; }
function spState() { const P_ = perso(); return P_.sp || (P_.sp = { d: "", vma: "", t0: null, t: null, h: [] }); }
let spTimer = null;
function spRes(d, t, vma) {
    if (!(d > 0) || !(t > 0))
        return null;
    const kmh = d / t * 3.6;
    return { kmh, ms: d / t, pace: 3600 / kmh, pct: vma > 0 ? kmh / vma * 100 : null };
}
function renderTSpeed() {
    const w = spState(), me = spMe(), vma = parseNum(w.vma) || (me && me.vma) || null, d = parseNum(w.d), run = !!w.t0 && w.t == null;
    const el = w.t != null ? w.t : run ? Math.max(0, (Date.now() - w.t0) / 1000) : 0, R = w.t != null ? spRes(d, w.t, vma) : null;
    $("#main").innerHTML = `${tBack()}<div class="bd-page tb">
    <header class="tb-h"><span class="bd-tag">Calculer</span><h2 class="bd-title">🏃 Ma vitesse</h2><p>À quoi ça sert : connaître la vitesse à laquelle je viens de courir une distance. Je rentre la distance, je touche « Départ » quand je pars et « Arrivée » quand je passe la ligne : l'outil calcule tout seul.</p></header>
    <section class="tb-card">
      <div class="tb-row"><label class="f tb-f">Distance<span class="tb-in"><input type="number" inputmode="decimal" data-sp="d" value="${esc(w.d)}" placeholder="ex. 400"><em>m</em></span></label>
        <label class="f tb-f">Ma VMA (facultatif)<span class="tb-in"><input type="number" inputmode="decimal" step="0.5" data-sp="vma" value="${esc(w.vma)}" placeholder="${me && me.vma ? fmt(me.vma) : "ex. 12"}"><em>km/h</em></span></label></div>
      <div class="ep2-chips">${[50, 100, 200, 400, 800, 1000].map(x => `<button class="ep2-chip" data-action="spD" data-v="${x}" aria-pressed="${d === x}">${x} m</button>`).join("")}</div>
      ${S.settings.plotDist ? `<p class="hint">Sur la piste de l'EPS : un plot tous les ${fmt(S.settings.plotDist)} m, un tour = ${fmt(S.settings.trackLen || 200)} m.</p>` : ""}
      <div class="sp-time" id="spT" aria-live="off">${swFmt(el)}</div>
      <div class="prun-ctl">${run ? `<button class="prun-b sp-stop" data-action="spStop">■ Arrivée</button>` : `<button class="prun-b sp-go" data-action="spGo">▶ Départ</button>`}<button class="prun-b sec" data-action="spReset" ${w.t0 || w.t != null ? "" : "disabled"}>↺ Recommencer</button></div>
      ${R ? `<div class="sp-res" role="status"><div><span>Vitesse</span><b>${fmt(R.kmh, 1)} km/h</b></div><div><span>soit</span><b>${fmt(R.ms, 2)} m/s</b></div><div><span>Allure</span><b>${tbPace(R.pace)} min/km</b></div>${R.pct != null ? `<div><span>% de ma VMA</span><b>${Math.round(R.pct)} %</b></div>` : ""}</div>` : w.t != null ? `<p class="hint" role="status">Rentre la distance pour obtenir ta vitesse.</p>` : `<p class="hint">Vitesse (km/h) = distance (m) ÷ temps (s) × 3,6.</p>`}
    </section>
    ${w.h.length ? `<section class="tb-card"><h4>Mes dernières mesures</h4><table class="sw-laps"><thead><tr><th>Distance</th><th>Temps</th><th>Vitesse</th><th>% VMA</th></tr></thead><tbody>${w.h.slice(-8).reverse().map(x => { const r = spRes(x.d, x.t, x.vma); return `<tr><td>${fmt(x.d, 0)} m</td><td>${swFmt(x.t)}</td><td>${r ? fmt(r.kmh, 1) + " km/h" : "–"}</td><td>${r && r.pct != null ? Math.round(r.pct) + " %" : "–"}</td></tr>`; }).join("")}</tbody></table><div class="btn-row"><button class="btn small ghost" data-action="spClear">Effacer les mesures</button></div></section>` : ""}
  </div>`;
    if (spTimer)
        clearInterval(spTimer);
    spTimer = null;
    if (run)
        spTimer = setInterval(() => { const W = spState(); if (ui.view !== "tSpeed" || !W.t0 || W.t != null) {
            clearInterval(spTimer);
            spTimer = null;
            return;
        } const e = document.getElementById("spT"); if (e)
            e.textContent = swFmt(Math.max(0, (Date.now() - W.t0) / 1000)); }, 100);
}
/* ---------- 8.9 · Ma fréquence cardiaque : au repos (pouls, tapotement, caméra), FC max, FCE ---------- */
function fcState() { const P_ = perso(); return P_.fc || (P_.fc = { rest: "", max: "", age: "", pcts: [60, 70, 80], dur: 30, beats: "" }); }
/* Mesure par la caméra : moyenne du rouge d'une petite image, doigt posé sur l'objectif. Indicative. */
let fcCam = null;
function fcBpmFrom(smp) {
    /* smp : [[t(ms), rouge]] ; rééchantillonnage à 30 Hz, tendance retirée, autocorrélation entre 40 et 200 battements/min */
    if (!smp || smp.length < 60)
        return null;
    const t0 = smp[0][0], tN = smp[smp.length - 1][0], fs = 30, n = Math.floor((tN - t0) / 1000 * fs);
    if (n < 150)
        return null;
    const x = [];
    let j = 0;
    for (let i = 0; i < n; i++) {
        const t = t0 + i * 1000 / fs;
        while (j < smp.length - 2 && smp[j + 1][0] < t)
            j++;
        const a = smp[j], b = smp[j + 1], u = b[0] > a[0] ? (t - a[0]) / (b[0] - a[0]) : 0;
        x.push(a[1] + (b[1] - a[1]) * Math.max(0, Math.min(1, u)));
    }
    const ma = (arr, w) => { const o = [], h = Math.floor(w / 2); let acc = 0, cnt = 0; const pre = [0]; arr.forEach(v => pre.push(pre[pre.length - 1] + v)); for (let i = 0; i < arr.length; i++) {
        const lo = Math.max(0, i - h), hi = Math.min(arr.length, i + h + 1);
        o.push((pre[hi] - pre[lo]) / (hi - lo));
    } return o; };
    const tr = ma(x, fs), y0 = x.map((v, i) => v - tr[i]), y = ma(y0, 5);
    const mean = y.reduce((a, v) => a + v, 0) / y.length, z = y.map(v => v - mean), e0 = z.reduce((a, v) => a + v * v, 0);
    if (!(e0 > 0))
        return null;
    let best = 0, lag = 0;
    const lo = Math.round(fs * 60 / 200), hi = Math.round(fs * 60 / 40), ac = [];
    for (let L = lo; L <= hi && L < z.length - 10; L++) {
        let c = 0;
        for (let i = 0; i + L < z.length; i++)
            c += z[i] * z[i + L];
        c = c / e0 * z.length / (z.length - L);
        ac[L] = c;
        if (c > best) {
            best = c;
            lag = L;
        }
    }
    if (!lag)
        return null;
    /* affinage parabolique autour du pic */
    let L2 = lag;
    if (ac[lag - 1] != null && ac[lag + 1] != null) {
        const a = ac[lag - 1], b = ac[lag], c = ac[lag + 1], dd = a - 2 * b + c;
        if (dd < 0)
            L2 = lag + 0.5 * (a - c) / dd;
    }
    return { bpm: Math.round(60 * fs / L2), q: best };
}
function fcCamStop() {
    if (!fcCam)
        return;
    clearInterval(fcCam.timer);
    try {
        fcCam.st.getTracks().forEach(t => t.stop());
    }
    catch (e) { }
    fcCam = null;
}
function fcCamStart() {
    fcCamStop();
    ui.fcCam = { on: true, msg: "Pose le bout de ton index sur l'objectif arrière (et sur le flash), sans appuyer fort, et ne bouge plus.", res: null };
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
        ui.fcCam = { on: false, err: "La caméra n'est pas disponible dans cette application sur cet appareil (sur les anciens iPad, ouvre l'application dans Safari). Mesure ton pouls avec le comptage." };
        render();
        return;
    }
    render();
    navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment", width: { ideal: 320 }, height: { ideal: 240 } }, audio: false }).then(st => {
        if (ui.view !== "tFc" || !ui.fcCam || !ui.fcCam.on) {
            st.getTracks().forEach(t => t.stop());
            return;
        }
        const v = document.createElement("video");
        v.setAttribute("playsinline", "");
        v.setAttribute("muted", "");
        v.muted = true;
        v.srcObject = st;
        const pr = v.play();
        if (pr && pr.catch)
            pr.catch(() => { });
        const tr = st.getVideoTracks()[0];
        let torch = false;
        try {
            const cap = tr.getCapabilities ? tr.getCapabilities() : {};
            if (cap && cap.torch) {
                tr.applyConstraints({ advanced: [{ torch: true }] }).catch(() => { });
                torch = true;
            }
        }
        catch (e) { }
        const cv = document.createElement("canvas");
        cv.width = 32;
        cv.height = 24;
        const cx = cv.getContext("2d"), DUR = 25;
        fcCam = { st, v, t0: Date.now(), smp: [], torch, timer: null, bad: 0 };
        ui.fcCam.torch = torch;
        const lab = document.getElementById("fcCamMsg");
        if (lab)
            lab.textContent = torch ? "Flash allumé. Pose le bout de ton index sur l'objectif et le flash, sans appuyer fort, et ne bouge plus." : "Pose le bout de ton index sur l'objectif arrière, face à une lumière (fenêtre, lampe), sans appuyer fort, et ne bouge plus.";
        fcCam.timer = setInterval(() => {
            if (ui.view !== "tFc" || !fcCam) {
                fcCamStop();
                return;
            }
            if (v.readyState < 2)
                return;
            cx.drawImage(v, 0, 0, 32, 24);
            const D = cx.getImageData(0, 0, 32, 24).data;
            let r = 0, g = 0;
            for (let i = 0; i < D.length; i += 4) {
                r += D[i];
                g += D[i + 1];
            }
            const n = D.length / 4, el = (Date.now() - fcCam.t0) / 1000;
            r /= n;
            g /= n;
            const finger = r > 40 && r > g * 1.6;
            if (!finger)
                fcCam.bad++;
            if (el > 3)
                fcCam.smp.push([Date.now(), r]);
            fcDraw(fcCam.smp);
            const left = Math.max(0, Math.ceil(DUR - el)), lb = document.getElementById("fcCamMsg");
            if (lb)
                lb.textContent = finger ? `Mesure en cours… ne bouge plus (${left} s)` : `Je ne vois pas ton doigt : couvre bien l'objectif${fcCam.torch ? " et le flash" : ", face à une lumière"} (${left} s)`;
            if (el >= DUR) {
                const smp = fcCam.smp, badPart = fcCam.bad / Math.max(1, smp.length + 90);
                fcCamStop();
                const R = badPart < 0.35 ? fcBpmFrom(smp) : null;
                ui.fcCam = R && R.q > 0.3 ? { on: false, res: R.bpm, q: R.q } : { on: false, err: "Signal trop faible : je n'ai pas pu compter tes battements. Couvre bien l'objectif, reste immobile, ou mesure ton pouls avec le comptage." };
                render();
            }
        }, 33);
    }).catch(() => {
        ui.fcCam = { on: false, err: "La caméra n'a pas pu s'ouvrir (autorisation refusée ou caméra occupée). Mesure ton pouls avec le comptage." };
        render();
    });
}
function fcDraw(smp) {
    const c = document.getElementById("fcWave");
    if (!c || !c.getContext)
        return;
    const g = c.getContext("2d"), W = c.width, H = c.height, last = smp.slice(-150);
    g.clearRect(0, 0, W, H);
    if (last.length < 3)
        return;
    let lo = Infinity, hi = -Infinity;
    last.forEach(x => { lo = Math.min(lo, x[1]); hi = Math.max(hi, x[1]); });
    const rg = Math.max(0.5, hi - lo);
    g.strokeStyle = "#D6336C";
    g.lineWidth = 2;
    g.beginPath();
    last.forEach((x, i) => { const px = i / 149 * W, py = H - 4 - (x[1] - lo) / rg * (H - 8); if (i)
        g.lineTo(px, py);
    else
        g.moveTo(px, py); });
    g.stroke();
}
let fcCountT = null;
function fcAge(me) { const F = fcState(); if (parseNum(F.age))
    return parseNum(F.age); if (me && me.naiss) {
    const b = new Date(me.naiss), n = new Date();
    let a = n.getFullYear() - b.getFullYear();
    if (n.getMonth() < b.getMonth() || (n.getMonth() === b.getMonth() && n.getDate() < b.getDate()))
        a--;
    return a > 5 && a < 100 ? a : null;
} return null; }
function renderTFc() {
    const F = fcState(), me = spMe(), D = me ? (cnData()[me.id] || {}) : {};
    const rest = parseNum(F.rest) || +D.fcr || (me && +me.fcr) || null, age = fcAge(me), maxCalc = age ? Math.round(208 - 0.7 * age) : null;
    const max = parseNum(F.max) || +D.fcm || (me && +me.fcm) || maxCalc || null, C = ui.fcCam || {}, cnt = ui.fcCnt || {};
    const pcts = (F.pcts || []).slice().sort((a, b) => a - b);
    const tapN = (ui.fcTap || []).length, tapBpm = fcTapBpm();
    $("#main").innerHTML = `${tBack()}<div class="bd-page tb">
    <header class="tb-h"><span class="bd-tag">Mon cœur et mon effort</span><h2 class="bd-title">❤️ Ma fréquence cardiaque</h2><p>À quoi ça sert : connaître ma fréquence cardiaque (FC) au repos, puis calculer les fréquences à viser pendant l'effort (FCE) pour courir à la bonne intensité.</p></header>
    <section class="tb-card"><h3>1. Ma FC au repos</h3>
      <p>C'est le nombre de battements de mon cœur en une minute quand je suis au calme.</p>
      <ol class="fc-how"><li>Je m'assois ou je m'allonge, au calme, pendant 5 minutes.</li><li>Je pose l'index et le majeur (pas le pouce, qui a son propre pouls) à l'intérieur du poignet, côté pouce, ou sur le côté du cou, sous la mâchoire, sans appuyer fort.</li><li>Je compte les battements pendant 30 secondes et je multiplie par 2 (ou 15 secondes et je multiplie par 4).</li><li>Le meilleur moment : le matin, au réveil, avant de me lever.</li></ol>
      <div class="fc-m"><h4>⏱ Je compte avec le minuteur</h4>
        <div class="seg" role="group" aria-label="Durée du comptage"><button data-action="fcDur" data-v="15" aria-pressed="${+F.dur === 15}">15 s (× 4)</button><button data-action="fcDur" data-v="30" aria-pressed="${+F.dur !== 15}">30 s (× 2)</button></div>
        <div class="row" style="gap:8px;align-items:center;margin-top:6px">${cnt.t0 && !cnt.done ? `<span class="sp-time sm" id="fcCnt">${Math.max(0, Math.ceil((+F.dur || 30) - (Date.now() - cnt.t0) / 1000))} s</span><button class="btn" data-action="fcCntStop">■ Arrêter</button>` : `<button class="btn primary" data-action="fcCntGo">▶ Départ du comptage</button>`}
          <label class="f tb-f" style="max-width:220px">Battements comptés<span class="tb-in"><input type="number" inputmode="numeric" data-fc="beats" value="${esc(F.beats)}" placeholder="ex. 36"></span></label>
          ${parseNum(F.beats) ? `<span class="chip good">= ${Math.round(parseNum(F.beats) * 60 / (+F.dur || 30))} battements/min</span><button class="btn small" data-action="fcUse" data-v="${Math.round(parseNum(F.beats) * 60 / (+F.dur || 30))}">Garder comme FC de repos</button>` : ""}</div>
        <p class="hint">Un signal sonore marque le départ et la fin. Compte dans ta tête, puis rentre le nombre.</p></div>
      <div class="fc-m"><h4>👆 Je tape à chaque battement</h4><p class="hint">Les doigts sur le pouls, je touche le gros bouton à chaque battement, pendant 15 secondes environ.</p>
        <div class="row" style="gap:8px;align-items:center"><button class="fc-tap" data-action="fcTap" aria-label="Un battement">❤️<small>${tapN ? tapN + " battement(s)" : "Touche à chaque battement"}</small></button>
          ${tapBpm ? `<span class="chip good">≈ ${tapBpm} battements/min</span><button class="btn small" data-action="fcUse" data-v="${tapBpm}">Garder comme FC de repos</button>` : ""}${tapN ? `<button class="btn small ghost" data-action="fcTapReset">↺</button>` : ""}</div></div>
      <div class="fc-m"><h4>📷 Avec la caméra et la lumière du téléphone <small class="chip">indicatif</small></h4>
        <p class="hint">Comme certaines applications : la caméra voit la couleur du doigt changer à chaque battement. Le flash s'allume si l'appareil le permet (sur iPhone et iPad, il reste éteint : mets-toi face à une lumière). Ce n'est pas un appareil médical : vérifie avec ton pouls.</p>
        ${C.on ? `<p id="fcCamMsg" class="fc-msg" role="status">${esc(C.msg || "")}</p><canvas id="fcWave" width="320" height="90" class="fc-wave" aria-label="Signal du pouls"></canvas><div class="btn-row"><button class="btn" data-action="fcCamStop">■ Arrêter</button></div>`
        : `${C.res ? `<p><span class="chip good">≈ ${C.res} battements/min (mesure indicative)</span> <button class="btn small" data-action="fcUse" data-v="${C.res}">Garder comme FC de repos</button></p>` : ""}${C.err ? `<p class="hint warn" role="alert">${esc(C.err)}</p>` : ""}<div class="btn-row"><button class="btn" data-action="fcCamGo">📷 Mesurer avec la caméra (25 s)</button></div>`}</div>
      <label class="f tb-f" style="max-width:260px">Ma FC de repos<span class="tb-in"><input type="number" inputmode="numeric" data-fc="rest" value="${esc(F.rest || (rest || ""))}" placeholder="ex. 65"><em>batt./min</em></span></label>
    </section>
    <section class="tb-card"><h3>2. Ma FC maximale</h3>
      <p>C'est la fréquence la plus haute que mon cœur peut atteindre. Elle se calcule avec mon âge : FC max = 208 − 0,7 × âge.</p>
      <div class="tb-row"><label class="f tb-f">Mon âge<span class="tb-in"><input type="number" inputmode="numeric" data-fc="age" value="${esc(F.age || (age || ""))}" placeholder="ex. 13"><em>ans</em></span></label>
        <label class="f tb-f">Ma FC max<span class="tb-in"><input type="number" inputmode="numeric" data-fc="max" value="${esc(F.max || (max || ""))}" placeholder="${maxCalc || "ex. 199"}"><em>batt./min</em></span></label></div>
      ${maxCalc ? `<p class="hint">Avec ${age} ans : 208 − 0,7 × ${age} = ${maxCalc} battements/min.</p>` : ""}
    </section>
    <section class="tb-card"><h3>3. Ma FC d'entraînement (FCE) pour gérer mon effort</h3>
      <p>La FCE dit à quelle fréquence mon cœur doit battre pour un pourcentage d'effort : FCE = FC repos + % × (FC max − FC repos).</p>
      <div class="ep2-chips">${[50, 55, 60, 65, 70, 75, 80, 85, 90, 95].map(x => `<button class="ep2-chip" data-action="fcPct" data-v="${x}" aria-pressed="${pcts.indexOf(x) >= 0}">${x} %</button>`).join("")}</div>
      ${rest && max && max > rest ? `<table class="sw-laps fc-t"><thead><tr><th>Effort</th><th>FC à viser</th><th>Battements en 15 s</th></tr></thead><tbody>${pcts.map(x => { const b = fceBpm(rest, max, x); return `<tr><td><b>${x} %</b></td><td><b>${b}</b> batt./min</td><td>${Math.round(b / 4)}</td></tr>`; }).join("") || `<tr><td colspan="3" class="hint">Choisis un ou plusieurs pourcentages.</td></tr>`}</tbody></table>
        <p class="hint">Exemple : ${pcts[0] || 70} % → ${rest} + ${(pcts[0] || 70) / 100} × (${max} − ${rest}) = ${fceBpm(rest, max, pcts[0] || 70)}. Pendant l'effort, compte ton pouls 15 secondes et compare à la dernière colonne. Ton enseignant indique la FCE visée de chaque course dans ta leçon du jour.</p>` : `<p class="hint">Rentre ta FC de repos et ta FC max pour obtenir le tableau.</p>`}
      ${me && rest ? `<div class="btn-row"><button class="btn primary" data-action="fcSave">💾 Enregistrer dans mon carnet (${esc(me.prenom)})</button></div>` : ""}
    </section></div>`;
    if (fcCountT)
        clearInterval(fcCountT);
    fcCountT = null;
    if (cnt.t0 && !cnt.done)
        fcCountT = setInterval(() => { const c = ui.fcCnt, F2 = fcState(); if (ui.view !== "tFc" || !c || c.done) {
            clearInterval(fcCountT);
            fcCountT = null;
            return;
        } const left = (+F2.dur || 30) - (Date.now() - c.t0) / 1000, e = document.getElementById("fcCnt"); if (e)
            e.textContent = Math.max(0, Math.ceil(left)) + " s"; if (left <= 0) {
            c.done = true;
            pSignal("long");
            render();
        } }, 200);
}
function fcTapBpm() { const T = ui.fcTap || []; if (T.length < 6)
    return null; const d = []; for (let i = 1; i < T.length; i++)
    d.push(T[i] - T[i - 1]); d.sort((a, b) => a - b); const m = d[Math.floor(d.length / 2)]; return m > 250 && m < 2000 ? Math.round(60000 / m) : null; }
/* ---------- Échelle de ressenti en cinq niveaux ---------- */''')

# actions
sub('''        case "pbTest":''','''        case "spD":
            spState().d = el.dataset.v;
            persist();
            render();
            break;
        case "spGo": {
            pUnlock();
            const w = spState();
            w.t0 = Date.now();
            w.t = null;
            pSignal("bip");
            persist();
            render();
            break;
        }
        case "spStop": {
            const w = spState();
            if (!w.t0)
                break;
            w.t = Math.max(0.1, (Date.now() - w.t0) / 1000);
            pSignal("double");
            const me = spMe(), dd = parseNum(w.d);
            w.h.push({ d: dd || 0, t: w.t, vma: parseNum(w.vma) || (me && me.vma) || null, at: Date.now() });
            if (w.h.length > 30)
                w.h.splice(0, w.h.length - 30);
            persist();
            render();
            break;
        }
        case "spReset": {
            const w = spState();
            w.t0 = null;
            w.t = null;
            persist();
            render();
            break;
        }
        case "spClear":
            spState().h = [];
            persist();
            render();
            break;
        case "fcDur":
            fcState().dur = +el.dataset.v === 15 ? 15 : 30;
            ui.fcCnt = null;
            persist();
            render();
            break;
        case "fcCntGo":
            pUnlock();
            pSignal("bip");
            ui.fcCnt = { t0: Date.now(), done: false };
            render();
            break;
        case "fcCntStop":
            ui.fcCnt = null;
            render();
            break;
        case "fcTap": {
            const T = ui.fcTap = ui.fcTap || [], now = Date.now();
            if (T.length && now - T[T.length - 1] > 3000)
                T.length = 0;
            T.push(now);
            if (T.length > 40)
                T.shift();
            const b = el.querySelector("small"), r = fcTapBpm();
            if (b)
                b.textContent = T.length + " battement(s)";
            if (r && T.length % 3 === 0)
                render();
            break;
        }
        case "fcTapReset":
            ui.fcTap = [];
            render();
            break;
        case "fcCamGo":
            fcCamStart();
            break;
        case "fcCamStop":
            fcCamStop();
            ui.fcCam = null;
            render();
            break;
        case "fcUse":
            fcState().rest = el.dataset.v;
            persist();
            toast("✓ FC de repos : " + el.dataset.v + " battements/min");
            render();
            break;
        case "fcPct": {
            const F = fcState(), v = +el.dataset.v, i = F.pcts.indexOf(v);
            if (i >= 0)
                F.pcts.splice(i, 1);
            else
                F.pcts.push(v);
            persist();
            render();
            break;
        }
        case "fcSave": {
            const me = spMe(), F = fcState();
            if (!me)
                break;
            const D = cnStu(me.id), r = parseNum(F.rest), m = parseNum(F.max);
            if (r)
                D.fcr = r;
            if (m)
                D.fcm = m;
            D.ts = Date.now();
            persist();
            toast("✓ Enregistré dans ton carnet : FC de repos" + (m ? " et FC max" : ""));
            break;
        }
        case "pbTest":''')
# champs
sub('''    if (d.cn && S.cnSid && ui.view === "carnet") {''','''    if (d.sp) {
        spState()[d.sp] = t.value;
        persist();
        setTimeout(render, 0);
        return;
    }
    if (d.fc) {
        fcState()[d.fc] = t.value;
        persist();
        setTimeout(render, 0);
        return;
    }
    if (d.cn && S.cnSid && ui.view === "carnet") {''')
# CSS
sub('''.att-th small{font-size:11px}''','''.att-th small{font-size:11px}
.sp-time{font-size:64px;font-weight:900;text-align:center;font-variant-numeric:tabular-nums;margin:10px 0;color:#082657}.sp-time.sm{font-size:28px;margin:0}
.sp-go{background:#2b8a3e!important}.sp-stop{background:#c92a2a!important}
.sp-res{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px;margin-top:8px}.sp-res div{background:#F2F7FD;border:1px solid #D4E3F5;border-radius:12px;padding:8px 10px}.sp-res span{display:block;font-size:13px;color:#45607F;font-weight:700}.sp-res b{font-size:24px;color:#082657}
.fc-how{margin:6px 0 10px;padding-left:22px}.fc-how li{margin:4px 0}.fc-m{border-top:1px dashed #c6d6ea;padding-top:8px;margin-top:10px}.fc-m h4{margin:0 0 6px}
.fc-tap{font-size:40px;min-width:150px;min-height:110px;border-radius:20px;border:3px solid #D6336C;background:#FFF0F6;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;touch-action:manipulation}.fc-tap small{font-size:13px;font-weight:700;color:#7a1f45}
.fc-wave{width:100%;max-width:420px;height:90px;background:#fff;border:1px solid #D4E3F5;border-radius:10px;display:block}.fc-msg{font-weight:700}.fc-t td,.fc-t th{text-align:left}
body.hc .sp-res div{background:#000;border-color:#fff}body.hc .sp-res b,body.hc .sp-time{color:#fff}body.hc .fc-tap{background:#000;color:#fff;border-color:#fff}''')
open(p,'w',encoding='utf-8').write(s); print('ok')
