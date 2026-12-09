#!/usr/bin/env python3
"""8.7.0-alpha · Réussite d'une série réglable par l'enseignant (Paramètres › Barème & pénalités) :
critère « écart au contrat en plots » ou « écart en % de la distance », seuils vert et orange réglables ;
légendes, critères de réussite des élèves et fiches suivent le réglage ; transmis par le QR de séance."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
sub("""function contractStatus(n, t) { const d = Math.abs(n - t); return d < 0.25 ? "ok" : d <= 1.0001 ? "near" : "far"; }""",
"""/* 8.7 · Réussite d'une série : écart en plots (défaut identique à l'ancienne règle : moins d'un quart de plot = vert, jusqu'à 1 plot = orange ; le seuil vert s'ajoute à cette marge d'un quart de plot) ou en % de la distance */
function SUCC() { const sc = S.settings.scoring, o = sc.succ = sc.succ && typeof sc.succ === "object" ? sc.succ : {}; if (o.mode !== "pct")
    o.mode = "plots"; if (!(o.okP >= 0))
    o.okP = 0; if (!(o.nearP >= 0))
    o.nearP = 1; if (!(o.okPct >= 0))
    o.okPct = 5; if (!(o.nearPct >= 0))
    o.nearPct = 12; if (o.mode === "plots" && o.nearP < o.okP)
    o.nearP = o.okP; if (o.nearPct < o.okPct)
    o.nearPct = o.okPct; return o; }
function contractStatus(n, t) { const o = SUCC(), d = Math.abs(n - t); if (o.mode === "pct") {
    const q = t > 0 ? d / t * 100 : (d ? 100 : 0);
    return q <= o.okPct + 1e-9 ? "ok" : q <= o.nearPct + 1e-9 ? "near" : "far";
} return d < o.okP + 0.25 ? "ok" : d <= o.nearP + 1e-4 ? "near" : "far"; }
function succTxt() { const o = SUCC(), pl = v => fmt(v, v % 1 ? 1 : 0) + " plot" + (v > 1 ? "s" : "");
    if (o.mode === "pct")
        return { ok: "Contrat atteint", okD: "écart de " + fmt(o.okPct, 0) + " % au plus", near: "À " + fmt(o.nearPct, 0) + " % près", far: "Plus de " + fmt(o.nearPct, 0) + " % d'écart", nearS: "à " + fmt(o.nearPct, 0) + " %", farS: "plus de " + fmt(o.nearPct, 0) + " %" };
    return { ok: "Contrat atteint", okD: o.okP ? "écart de " + pl(o.okP) + " au plus" : "moins d'un quart de plot d'écart", near: "À " + pl(o.nearP) + " près", far: "Plus de " + pl(o.nearP) + " d'écart", nearS: "à " + pl(o.nearP), farS: "plus de " + pl(o.nearP) }; }
function succCfgHtml() {
    const o = SUCC(), T = succTxt();
    return `<h3>Réussite d'une série (code couleur)</h3>
    <div class="seg" role="group" aria-label="Critère de réussite"><button data-action="succMode" data-v="plots" aria-pressed="${o.mode === "plots"}">Écart au contrat en plots</button><button data-action="succMode" data-v="pct" aria-pressed="${o.mode === "pct"}">Écart en % de la distance</button></div>
    <div class="row" style="margin-top:6px">${o.mode === "pct" ? `<label class="f">🟢 Vert si écart ≤ (%)<input type="number" data-succ="okPct" value="${o.okPct}" min="0" step="1" style="width:90px"></label><label class="f">🟠 Orange si écart ≤ (%)<input type="number" data-succ="nearPct" value="${o.nearPct}" min="0" step="1" style="width:90px"></label>`
        : `<label class="f">🟢 Vert si écart ≤ (plots)<input type="number" data-succ="okP" value="${o.okP}" min="0" step="0.5" style="width:90px"></label><label class="f">🟠 Orange si écart ≤ (plots)<input type="number" data-succ="nearP" value="${o.nearP}" min="0" step="0.5" style="width:90px"></label>`}</div>
    <div class="legend"><span><i style="border-color:var(--good);background:var(--good-soft)"></i>${T.ok} · ${T.okD}</span><span><i style="border-color:var(--warn);background:var(--warn-soft)"></i>${T.near}</span><span><i style="border-color:var(--bad);background:var(--bad-soft)"></i>${T.far}</span></div>
    <p class="hint">${o.mode === "pct" ? "Exemple : 20 plots prévus, vert à 5 % = 1 plot d'écart au plus, orange à 12 % = 2 plots et demi." : "Avec les soucoupes (demi-plots), un seuil de 0,5 plot compte une soucoupe comme réussie."} Les courses sur distance gardent leurs propres seuils en % du temps (plus bas). Le réglage part avec le QR de la séance.</p>`;
}""")
sub("""    <div class="legend"><span><i style="border-color:var(--good);background:var(--good-soft)"></i>Contrat atteint</span><span><i style="border-color:var(--warn);background:var(--warn-soft)"></i>À 1 plot près</span><span><i style="border-color:var(--bad);background:var(--bad-soft)"></i>Plus d'un plot d'écart</span></div>""",
    """    ${succCfgHtml()}""")
sub("""      <label class="f" for="nearPts">Points « à 1 plot près »<input""", """      <label class="f" for="nearPts">Points « presque » (orange)<input""")
sub("""<span><i style="border-color:var(--good);background:var(--good-soft)"></i>Contrat atteint</span><span><i style="border-color:var(--warn);background:var(--warn-soft)"></i>À 1 plot</span><span><i style="border-color:var(--bad);background:var(--bad-soft)"></i>Plus d'1 plot</span>""",
    """<span><i style="border-color:var(--good);background:var(--good-soft)"></i>Contrat atteint</span><span><i style="border-color:var(--warn);background:var(--warn-soft)"></i>${succTxt().near}</span><span><i style="border-color:var(--bad);background:var(--bad-soft)"></i>${succTxt().far}</span>""")
sub("""const EPS_CTR = { ok: ["ok", "Contrat tenu"], near: ["near", "À un plot près"], far: ["far", "Écart de plus d'un plot"] };""",
    """const EPS_CTR = { ok: ["ok", "Contrat tenu"], get near() { return ["near", succTxt().near]; }, get far() { return ["far", succTxt().far]; } };""")
sub("""<p class="hint">Contrat tenu : écart de moins d'un quart de plot. À un plot près : proche.</p>""", """<p class="hint">Contrat tenu : ${succTxt().okD}. ${succTxt().near} : proche.</p>""")
sub("""<li><b>Contrat tenu</b> : moins d'un quart de plot d'écart avec mon objectif.</li>""", """<li><b>Contrat tenu</b> : ${succTxt().okD} par rapport à mon objectif.</li>""")
sub("""        out.unshift(`Contrat : ${ok} série(s) tenue(s), ${near} à un plot près, ${far} avec plus d'un plot d'écart.`);""",
    """        out.unshift(`Contrat : ${ok} série(s) tenue(s), ${near} ${succTxt().nearS} près, ${far} avec ${succTxt().farS} d'écart.`);""")
sub("""[["ok", "atteint"], ["near", "à 1 plot"], ["far", "plus d'1 plot"]]""", """[["ok", "atteint"], ["near", succTxt().nearS], ["far", succTxt().farS]]""")
sub("""✓ vert = contrat atteint, orange = à 1 plot près, rouge = écart de plus d'un plot (en plots""", """✓ vert = contrat atteint (${succTxt().okD}), orange = ${succTxt().near.toLowerCase()}, rouge = ${succTxt().far.toLowerCase()} (en plots""")
# Transmission aux tablettes
sub("""            tol: [st.scoring.tolOk, st.scoring.tolNear],""", """            tol: [st.scoring.tolOk, st.scoring.tolNear], sc: SUCC(),""")
sub("""    if (s_.tol) {""", """    if (s_.sc && typeof s_.sc === "object")
        st.scoring.succ = s_.sc;
    if (s_.tol) {""")
# Actions
sub("""        case "cnRess": {""", """        case "succMode":
            SUCC().mode = el.dataset.v === "pct" ? "pct" : "plots";
            persist();
            render();
            break;
        case "cnRess": {""")
sub("""    if (d.rgt) {""", """    if (d.succ) {
        const v = parseNum(t.value);
        SUCC()[d.succ] = v == null || v < 0 ? 0 : v;
        SUCC();
        persist();
        const sy = scrollY;
        render();
        scrollTo(0, sy);
        return;
    }
    if (d.rgt) {""")
open(p, "w", encoding="utf-8").write(s); print("ok")
