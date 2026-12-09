# 8.7.5 · Projet choisi par l'élève : plots (ou temps) ⇄ % de VMA ; suivi individualisé rangé dans les attendus
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# ---- Suivi individualisé dans la partie « Attendus de l'enseignant » ----
sub('''    <p class="ck-sub">Attendus individualisés (un élève en particulier) : dans le suivi individualisé, bouton « ▾ Analyse ».</p>
  </section>
  ${!ui.ctPilOn ? `<section class="panel" id="ctPil"><div class="row between"><h2>📋 Suivi individualisé</h2><button class="btn" data-action="ctPilOn">📋 Ouvrir le tableau de pilotage</button></div>
    <p class="hint">Pour suivre un élève en particulier : projet, attendu individualisé, validation ou ajustement, réalisé et régularité. Facultatif quand toute la classe est validée.</p></section>` : `
  <section class="panel" id="ctPil">
    <div class="row between"><h2>📋 Suivi individualisé</h2><button class="btn small ghost" data-action="ctPilOn">▴ Fermer</button>''',
'''  ${!ui.ctPilOn ? `<div class="ct-suivi" id="ctPil"><div class="row between"><h3>📋 Suivi individualisé</h3><button class="btn" data-action="ctPilOn">📋 Ouvrir le suivi individualisé</button></div>
    <p class="hint">Pour un élève en particulier : attendu individualisé, projet, validation ou ajustement, réalisé et régularité (bouton « ▾ Analyse »). Facultatif quand toute la classe est validée.</p></div></section>` : `
  <div class="ct-suivi" id="ctPil">
    <div class="row between"><h3>📋 Suivi individualisé</h3><button class="btn small ghost" data-action="ctPilOn">▴ Fermer</button>''')
sub('''    <tbody>${trs || `<tr><td colspan="8" class="empty">Aucun élève pour ce filtre.</td></tr>`}</tbody></table></div>
  </section>`}`;''','''    <tbody>${trs || `<tr><td colspan="8" class="empty">Aucun élève pour ce filtre.</td></tr>`}</tbody></table></div>
  </div></section>`}`;''')
sub('''<a class="btn small ghost" href="#ctObj">📝 Projet choisi par l'élève</a><a class="btn small ghost" href="#ctPil">📋 Suivi individualisé</a>''','''<a class="btn small ghost" href="#ctPil">📋 Suivi individualisé</a><a class="btn small ghost" href="#ctObj">📝 Projet choisi par l'élève</a>''')

# ---- Projet choisi par l'élève : saisie en plots (ou temps) ou en % de VMA, l'autre valeur est calculée ----
sub('''function pjValHtml() {''','''function pjCellsHtml(s, v) {
    const dist = isDist(), r = race();
    return `<div class="pj-ser">${P().map((p, i) => {
        const pct = v[i], own = ctProj(s, i);
        if (dist) {
            const tt = ((r.timeTargets || {})[s.id] || [])[i], sec = tt > 0 ? tt : (s.vma && pct ? p.dist / (s.vma * pct / 100 / 3.6) : null);
            return `<div class="pj-r"><span class="pj-l">F${i + 1} · ${p.dist} m</span><label class="pj-in"><input type="text" inputmode="numeric" data-pjp="${i}" data-u="t" data-sid="${s.id}" value="${sec ? mmss(sec) : ""}" placeholder="m:s" aria-label="Temps visé ${esc(s.prenom)} fraction ${i + 1}"><small>temps</small></label><span aria-hidden="true">⇄</span><label class="pj-in"><input type="number" inputmode="decimal" data-pjp="${i}" data-u="pct" data-sid="${s.id}" value="${pct != null ? Math.round(pct) : ""}" min="30" max="140" aria-label="% de VMA ${esc(s.prenom)} fraction ${i + 1}"><small>% VMA</small></label>${own ? "" : `<small class="pj-auto">auto</small>`}</div>`;
        }
        const pl = ownPlotTarget(s.id, i), plv = pl != null ? pl : (s.vma && pct != null ? roundPl(plotsIn(s.vma, pct, p.dur)) : null);
        return `<div class="pj-r"><span class="pj-l">S${i + 1} · ${durLabel(p.dur)}</span><label class="pj-in"><input type="number" inputmode="decimal" data-pjp="${i}" data-u="pl" data-sid="${s.id}" value="${plv != null ? plv : ""}" min="0" step="${step()}" aria-label="Plots ${esc(s.prenom)} série ${i + 1}"><small>plots</small></label><span aria-hidden="true">⇄</span><label class="pj-in"><input type="number" inputmode="decimal" data-pjp="${i}" data-u="pct" data-sid="${s.id}" value="${pct != null ? Math.round(pct) : ""}" min="30" max="140" aria-label="% de VMA ${esc(s.prenom)} série ${i + 1}"><small>% VMA</small></label>${own ? "" : `<small class="pj-auto">auto</small>`}</div>`;
    }).join("")}${s.vma ? `<small class="hint">VMA ${fmt(s.vma)} km/h</small>` : `<small class="chip warn">VMA manquante : % non calculable</small>`}</div>`;
}
function pjValHtml() {''')
sub('''    <p class="hint">Chaque élève choisit son projet (sur sa tablette ou avec vous). Tant qu'il ne l'a pas fait, la valeur affichée est <b>proposée automatiquement</b> : l'objectif de la série, d'après sa VMA. Validez chaque projet, ou tous d'un coup ; le détail sert seulement à modifier une valeur.</p>''',
'''    <p class="hint">Chaque élève choisit son projet (sur sa tablette ou avec vous). Saisissez ${isDist() ? "le <b>temps visé</b>" : "le <b>nombre de plots</b>"} ou le <b>% de VMA</b> : l'autre valeur se calcule d'après la VMA de l'élève. « auto » = valeur proposée automatiquement (objectif de la série), tant que rien n'est saisi ; videz une case pour y revenir. Validez chaque projet, ou tous d'un coup.</p>''')
sub('''<span class="ct-v">${ctFmtL(x.ok && x.r.val ? x.r.val : x.v)}</span><span class="ct-src">${x.own ? "choisi par l'élève" : "proposé automatiquement"}''','''${pjCellsHtml(x.s, x.v)}<span class="ct-src">${x.own ? "choisi par l'élève" : "proposé automatiquement"}${x.ok && x.r.val ? " · validé : " + ctFmtL(x.r.val) : ""}''')
sub('''    if (d.tgt != null) {''','''    if (d.pjp != null && d.pjp !== "") {
        const i = +d.pjp, sid = d.sid, r = race(), sv = cls().students.find(x => x.id === sid), n = P().length, blank = String(t.value).trim() === "";
        if (!sv)
            return;
        ctTrace(sid);
        const arr = (o, k) => { o[k] = o[k] || P().map(() => null); while (o[k].length < n)
            o[k].push(null); return o[k]; };
        r.targets = r.targets || {};
        r.plotTargets = r.plotTargets || {};
        r.timeTargets = r.timeTargets || {};
        const A = arr(r.targets, sid), B = arr(r.plotTargets, sid), C = arr(r.timeTargets, sid);
        A[i] = null;
        B[i] = null;
        C[i] = null;
        if (!blank) {
            if (d.u === "pct") {
                const v = parseNum(t.value);
                if (v != null && v >= 20 && v <= 150)
                    A[i] = Math.round(v * 10) / 10;
                else
                    toast("% de VMA entre 20 et 150.");
            }
            else if (d.u === "pl") {
                const v = parseNum(t.value);
                if (v != null && v >= 0) {
                    B[i] = roundPl(v);
                    r.tgV = r.tgV || {};
                    r.tgV[sid] = sv.vma;
                }
            }
            else if (d.u === "t") {
                const v = parseTime(t.value);
                if (v > 0)
                    C[i] = Math.round(v);
                else
                    toast("Temps au format m:s, par exemple 3:45.");
            }
        }
        persist();
        const sy = scrollY;
        render();
        scrollTo(0, sy);
        const nx = document.querySelector(`[data-pjp="${i}"][data-u="${d.u === "pct" ? (isDist() ? "t" : "pl") : "pct"}"][data-sid="${sid}"]`);
        if (nx) {
            nx.classList.add("pj-flash");
            setTimeout(() => nx.classList.remove("pj-flash"), 900);
        }
        return;
    }
    if (d.tgt != null) {''')
sub('''.pj-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));''','''.pj-ser{display:flex;flex-direction:column;gap:4px;margin:4px 0}.pj-r{display:flex;align-items:center;gap:6px;flex-wrap:wrap}.pj-l{font-weight:800;min-width:72px;font-size:14px}.pj-in{display:flex;align-items:center;gap:3px}.pj-in input{width:68px;min-height:38px}.pj-in small,.pj-auto{color:var(--muted);font-size:12px}.pj-auto{font-style:italic}.pj-flash{outline:3px solid var(--good)}
.ct-suivi{margin-top:12px;padding-top:10px;border-top:2px dashed var(--line)}
.pj-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));''')
sub('Version 8.7.4-alpha · ⓘ','Version 8.7.5-alpha · ⓘ')
sub('version: "8.7.4-alpha", date: "9 décembre 2026"','version: "8.7.5-alpha", date: "9 décembre 2026"')
open(p,'w',encoding='utf-8').write(s); print('ok')
