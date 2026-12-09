#!/usr/bin/env python3
"""8.5.0-alpha · Lot E (Classe) : élèves absents et inaptes dans la liste de classe ; un inapte peut être responsable
d'un ou plusieurs groupes ; transmis par le QR de séance ; carnet de l'élève inapte avec les cases choisies par l'enseignant."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

# --- Données et aides ---
sub("""const CN_DEF = { on: true,""", """const CN_DEF = { inap: ["role", "grp", "obs", "appris"], on: true,""")
sub("""function cnData(k, date) {""", """/* 8.5 · Présence : s.stat = "abs" (absent) ou "inap" (inapte) ; s.resp = groupes (clés d'équipe) dont l'inapte est responsable */
const STAT_L = { "": "Présent", abs: "Absent", inap: "Inapte" };
const isInap = s_ => !!s_ && s_.stat === "inap";
function setStat(s_, v) {
    v = v === "abs" || v === "inap" ? v : "";
    const was = s_.stat || "";
    if (was === v)
        return;
    if (!was)
        s_._runs = s_.runs !== false;
    s_.stat = v || undefined;
    if (v) {
        s_.runs = false;
        s_.statD = todayKey();
    }
    else {
        s_.runs = s_._runs !== false;
        delete s_._runs;
        delete s_.statD;
    }
    if (v !== "inap")
        delete s_.resp;
}
function respNames(s_) { return (s_.resp || []).map(k => teamLabel(k)).filter(Boolean); }
/* Élèves des groupes dont l'inapte est responsable */
function respMembers(s_) { const R = s_.resp || []; return sortStudents(cls().students.filter(x => x.id !== s_.id && x.stat !== "abs" && R.includes(teamKey(x.equipe))), "nom"); }
const INAP_CASES = [["role", "🎽 Rôle tenu pendant la leçon"], ["grp", "👥 Suivi des élèves de mes groupes (une remarque par élève)"], ["obs", "👀 Ce que j'ai observé"], ["conseil", "💬 Conseil donné à un camarade"], ["appris", "📚 Ce que j'ai appris"], ["aime", "🙂 As-tu aimé la leçon ?"]];
const INAP_ROLES = ["Chronométreur", "Juge de balise", "Observateur", "Coach", "Responsable du matériel", "Aide à l'échauffement"];
function presenceHtml() {
    const k = cls(), ab = k.students.filter(x => x.stat === "abs"), ia = k.students.filter(isInap), teams = classTeams();
    return `<div class="pres-box"><div class="row between"><b>Présence du jour</b>${ab.length || ia.length ? `<button class="btn small ghost" data-action="statClear">Tout le monde présent</button>` : ""}</div>
    <p class="ck-sub">${ab.length ? `🚫 Absent${ab.length > 1 ? "s" : ""} : <b>${ab.map(x => esc(x.prenom) + " " + esc((x.nom || "")[0] || "") + ".").join(", ")}</b>` : "Aucun absent."} · ${ia.length ? `🩹 Inapte${ia.length > 1 ? "s" : ""} : <b>${ia.map(x => esc(x.prenom) + " " + esc((x.nom || "")[0] || "") + "." + (respNames(x).length ? " (responsable : " + respNames(x).map(esc).join(", ") + ")" : "")).join(", ")}</b>` : "aucun inapte."}</p>
    ${ia.length && !teams.length ? `<p class="hint">Formez des équipes ou des groupes (plus bas) pour confier un ou plusieurs groupes à un élève inapte.</p>` : ""}
    <p class="hint">Un élève absent ou inapte ne court pas. Un élève inapte garde son carnet sur la tablette, avec les cases réglées dans « Carnet & projet de l'élève ».</p></div>`;
}
function respCell(s_) {
    if (!isInap(s_))
        return "";
    const T = classTeams();
    return T.length ? `<div class="resp-g"><span class="hint">Responsable de</span>${T.map(t => `<button class="pg-chip ${(s_.resp || []).includes(t.key) ? "on" : ""}" data-action="stuResp" data-sid="${s_.id}" data-k="${esc(t.key)}">${esc(t.label)}</button>`).join("")}</div>` : "";
}
function cnData(k, date) {""")
# --- Liste de classe : colonne Présence ---
sub("""    <p class="hint">Décochez « Court » pour un élève absent, dispensé ou observateur : il n'apparaîtra pas dans la grille de course. L'équipe est facultative.</p>""",
    """    <p class="hint">Indiquez les élèves absents ou inaptes dans la colonne « Présence » ; décochez « Court » pour un élève présent qui ne court pas (observateur…). L'équipe est facultative.</p>
    ${presenceHtml()}""")
sub("""        <td><input type="checkbox" id="run-${s.id}" data-field="runs" data-sid="${s.id}" ${s.runs !== false ? "checked" : ""} aria-label="${esc(s.prenom)} court"></td>""",
    """        <td><input type="checkbox" id="run-${s.id}" data-field="runs" data-sid="${s.id}" ${s.runs !== false ? "checked" : ""} ${s.stat ? "disabled" : ""} aria-label="${esc(s.prenom)} court"></td>
        <td><select data-stat="${s.id}" aria-label="Présence de ${esc(s.prenom)}" class="stat-${s.stat || "ok"}">${Object.keys(STAT_L).map(v => `<option value="${v}" ${(s.stat || "") === v ? "selected" : ""}>${STAT_L[v]}</option>`).join("")}</select>${respCell(s)}</td>""")
sub("""<button class="btn small ghost" data-action="runsAll" data-v="0" title="Aucun élève ne court">Aucun</button></div></th><th>Nom</th>""",
    """<button class="btn small ghost" data-action="runsAll" data-v="0" title="Aucun élève ne court">Aucun</button></div></th><th>Présence</th><th>Nom</th>""")
sub("""    const ncol = 7 + (sa ? 4 : 0) + (rf ? 5 : 0);""", """    const ncol = 8 + (sa ? 4 : 0) + (rf ? 5 : 0);""")
# runsAll ne doit pas faire courir un absent ou un inapte
i = s.index('case "runsAll"'); j = s.index("break;", i)
seg = s[i:j]
assert "s.runs =" in seg or "runs =" in seg, seg[:300]
sub("""            cls().students.forEach(x => { x.runs = el.dataset.v === "1"; });""", """            cls().students.forEach(x => { if (!x.stat)
                x.runs = el.dataset.v === "1"; });""")
# --- Saisie du statut ---
sub("""    if (d.field) {
        const s = cls().students.find(x => x.id === d.sid);""", """    if (d.stat) {
        const s0 = cls().students.find(x => x.id === d.stat);
        if (s0) {
            setStat(s0, t.value);
            persist();
            const sy = scrollY;
            renderEleves();
            scrollTo(0, sy);
        }
        return;
    }
    if (d.cninap) {
        const L = CN().inap = (CN().inap || []).filter(x => x !== d.cninap);
        if (t.checked)
            L.push(d.cninap);
        persist();
        return;
    }
    if (d.field) {
        const s = cls().students.find(x => x.id === d.sid);""")
sub("""        case "cnRess": {""", """        case "stuResp": {
            const s0 = cls().students.find(x => x.id === el.dataset.sid), kk = el.dataset.k;
            if (s0) {
                const R = s0.resp || [];
                s0.resp = R.includes(kk) ? R.filter(x => x !== kk) : R.concat([kk]);
                persist();
                const sy = scrollY;
                renderEleves();
                scrollTo(0, sy);
            }
            break;
        }
        case "statClear":
            cls().students.forEach(x => setStat(x, ""));
            persist();
            renderEleves();
            break;
        case "cnRess": {""")
# --- QR de séance : présence ---
sub("""        cls: { id: k.id, name: k.name, st: k.students.map(s => [s.id, s.nom, s.prenom, s.equipe || "", s.vma || 0, s.runs === false ? 0 : 1, ...(s.sexe ? [s.sexe] : [])]) },""",
    """        cls: Object.assign({ id: k.id, name: k.name, st: k.students.map(s => [s.id, s.nom, s.prenom, s.equipe || "", s.vma || 0, s.runs === false ? 0 : 1, ...(s.sexe ? [s.sexe] : [])]) }, k.students.some(s => s.stat) ? { pr: Object.fromEntries(k.students.filter(s => s.stat).map(s => [s.id, s.stat === "inap" ? (s.resp || []) : 0])) } : {}),""")
sub("""    let k = S.classes.find(x => x.id === p.cls.id);
    if (!k) {
        k = { id: p.cls.id, name: p.cls.name, students, races: {} };""", """    if (p.cls.pr && typeof p.cls.pr === "object")
        students.forEach(x => { const v = p.cls.pr[x.id]; if (v === 0)
            x.stat = "abs";
        else if (Array.isArray(v)) {
            x.stat = "inap";
            x.resp = v.slice();
        } });
    let k = S.classes.find(x => x.id === p.cls.id);
    if (!k) {
        k = { id: p.cls.id, name: p.cls.name, students, races: {} };""")
# --- Saisies : le carnet de l'inapte est transmis ---
sub("""        Object.keys(cnT).forEach(id => { if (runners().some(s => s.id === id) && cnT[id].ts) {""",
    """        Object.keys(cnT).forEach(id => { if ((runners().some(s => s.id === id) || k.students.some(s => s.id === id && isInap(s))) && cnT[id].ts) {""")
# --- Carnet élève : l'inapte peut ouvrir son carnet ---
sub("""function renderCarnet() {
    const o = CN(), R = runners(), sid = S.cnSid && R.some(x => x.id === S.cnSid) ? S.cnSid : null;""",
"""function cnInapHtml(s_, D) {
    const o = CN(), C = o.inap || [], I = D.i = D.i || {}, has = k => C.includes(k), M = respMembers(s_);
    const txt = (path, val, lab) => `<label class="f">${lab}<textarea rows="3" data-cn="${path}">${esc(val || "")}</textarea></label>`;
    return `<section class="panel cn-inap"><h2>🩹 Je suis inapte aujourd'hui</h2>
    <p class="ck-sub">${respNames(s_).length ? `Tu es responsable de : <b>${respNames(s_).map(esc).join(", ")}</b>.` : "Ton enseignant te confie un rôle pendant la leçon."}</p>
    ${has("role") ? `<span class="opt-l">🎽 Rôle tenu pendant la leçon</span><div class="seg wrap" role="group">${INAP_ROLES.map((t, j) => `<button data-action="cnRess" data-path="i|role" data-v="${j}" aria-pressed="${I.role === j}">${esc(t)}</button>`).join("")}</div>` : ""}
    ${has("grp") ? (M.length ? `<h3>👥 Les élèves de mes groupes</h3>${M.map(x => `<label class="f">${esc(x.prenom)} ${esc(x.nom)}${x.equipe ? ` <small class="hint">${esc(x.equipe)}</small>` : ""}<textarea rows="2" data-cn="i|g|${x.id}" placeholder="Régularité, allure, attitude, conseils…">${esc((I.g || {})[x.id] || "")}</textarea></label>`).join("")}` : `<p class="hint">👥 Aucun groupe ne t'a été confié.</p>`) : ""}
    ${has("obs") ? txt("i|obs", I.obs, "👀 Ce que j'ai observé") : ""}
    ${has("conseil") ? txt("i|conseil", I.conseil, "💬 Conseil que j'ai donné à un camarade") : ""}
    ${has("appris") ? txt("i|appris", I.appris, "📚 Ce que j'ai appris") : ""}
    ${has("aime") ? `<span class="opt-l">🙂 As-tu aimé la leçon ?</span><div class="seg wrap" role="group">${["J'ai beaucoup aimé", "J'ai aimé", "Moyennement", "Je n'ai pas aimé"].map((t, j) => `<button data-action="cnRess" data-path="i|aime" data-v="${j}" aria-pressed="${I.aime === j}">${t}</button>`).join("")}</div>` : ""}
    ${C.length ? "" : `<p class="hint">Aucune case demandée par ton enseignant.</p>`}
  </section>`;
}
function renderCarnet() {
    const o = CN(), R = runners().concat(sortStudents(cls().students.filter(isInap), "nom")), sid = S.cnSid && R.some(x => x.id === S.cnSid) ? S.cnSid : null;""")
sub("""    const s_ = R.find(x => x.id === sid), D = cnStu(sid), fcr = +D.fcr || +s_.fcr || null, fcm = cnFcMax(s_, D);
    const pw = fcePct(fcr, fcm, +D.fcw), sm = cnSummary(sid), cs = cnCourses();""", """    const s_ = R.find(x => x.id === sid), D = cnStu(sid), fcr = +D.fcr || +s_.fcr || null, fcm = cnFcMax(s_, D);
    if (isInap(s_)) {
        $("#main").innerHTML = `<div class="btn-row">${backBtn()}</div><section class="panel"><h2>📓 Mon carnet d'entraînement</h2>${pick}</section>${cnInapHtml(s_, D)}
  <div class="btn-row"><button class="btn primary" data-action="go" data-view="send">📤 Envoyer mon carnet et mes saisies</button></div>`;
        const pk0 = $("#cnPick");
        if (pk0)
            pk0.onchange = () => { S.cnSid = pk0.value || null; persist(); renderCarnet(); };
        return;
    }
    const pw = fcePct(fcr, fcm, +D.fcw), sm = cnSummary(sid), cs = cnCourses();""")
sub("""<option value="${s_.id}" ${s_.id === sid ? "selected" : ""}>${esc(s_.prenom)} ${esc(s_.nom)}</option>`).join("")}</select>""",
    """<option value="${s_.id}" ${s_.id === sid ? "selected" : ""}>${esc(s_.prenom)} ${esc(s_.nom)}${isInap(s_) ? " (inapte)" : ""}</option>`).join("")}</select>""")
# --- Enseignant : réglage des cases et lecture ---
sub("""  ${pjProfHtml()}
  <section class="panel"><h2>📥 Carnets reçus aujourd'hui</h2>""", """  <section class="panel"><h2>🩹 Carnet de l'élève inapte</h2>
    <p class="ck-sub">Cases visibles pour un élève déclaré inapte dans la liste de classe (Élèves). Il est responsable des groupes que vous lui confiez.</p>
    <div class="ck-list">${INAP_CASES.map(([k, l]) => `<label class="ck"><input type="checkbox" data-cninap="${k}" ${(o.inap || []).includes(k) ? "checked" : ""}> ${l}</label>`).join("")}</div>
  </section>
  ${pjProfHtml()}
  <section class="panel"><h2>📥 Carnets reçus aujourd'hui</h2>""")
sub("""    const D = cnData(), R = runners();
    $("#main").innerHTML = sectHeader() + `<p class="ck-sub">Éléments demandés aux élèves""", """    const D = cnData(), R = runners().concat(cls().students.filter(isInap));
    $("#main").innerHTML = sectHeader() + `<p class="ck-sub">Éléments demandés aux élèves""")
sub("""    const f = D.f || {};
    return `<h2>📓 ${esc(s_.prenom || "")} ${esc(s_.nom || "")}</h2>""", """    const f = D.f || {}, I = D.i || {};
    if (Object.keys(I).length) {
        const L = [];
        if (I.role != null)
            L.push(`<p>Rôle : <b>${esc(INAP_ROLES[I.role] || "")}</b></p>`);
        Object.keys(I.g || {}).forEach(id => { const x = cls().students.find(y => y.id === id); if (I.g[id])
            L.push(`<p><b>${esc(x ? x.prenom + " " + x.nom : "Élève")}</b> : ${esc(I.g[id])}</p>`); });
        [["obs", "Observé"], ["conseil", "Conseil donné"], ["appris", "Appris"]].forEach(([k_, l]) => { if (I[k_])
            L.push(`<p>${l} : ${esc(I[k_])}</p>`); });
        if (I.aime != null)
            L.push(`<p>Leçon : ${["J'ai beaucoup aimé", "J'ai aimé", "Moyennement", "Je n'ai pas aimé"][I.aime] || ""}</p>`);
        rows.push(`<div class="cn-v"><b>🩹 Carnet de l'élève inapte</b>${L.join("")}</div>`);
    }
    return `<h2>📓 ${esc(s_.prenom || "")} ${esc(s_.nom || "")}</h2>""")
sub("""/* 8.5 · séquence */""", """/* 8.5 · présence */
.pres-box{border:1px solid var(--line);border-radius:12px;padding:8px 10px;margin:8px 0;background:#F7FAFE}
.stu-t select.stat-abs{background:#FDECEC;color:#9B1C1C;font-weight:700}
.stu-t select.stat-inap{background:#FFF4E0;color:#8A4B00;font-weight:700}
.resp-g{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px;max-width:260px}
.resp-g .pg-chip{font-size:12px;padding:2px 8px}
/* 8.5 · séquence */""")
open(p, "w", encoding="utf-8").write(s); print("ok")
