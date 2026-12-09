# 8.7.0 · Langue anglaise des écrans élèves (dictionnaire embarqué + couche de traduction)
import json,sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
D=json.load(open('/home/claude/i18n/en.json',encoding='utf-8'))
D={k:v for k,v in D.items() if k!=v}
js=json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
sub('<script type="application/json" id="saved" data-app="1">null</script>',
    '<script type="application/json" id="saved" data-app="1">null</script>\n<script type="application/json" id="i18nEn">'+js+'</script>')
JS=r'''
/* 8.7 · Anglais sur les écrans élèves. Le français reste la langue de référence : la traduction est
   appliquée à l'affichage (texte, attributs, toasts, fenêtres, voix). Noms d'élèves (¤) et nombres (§) conservés. */
let I18N = null, TR_N = 0; const TR_CACHE = {};
function trOn() { return S && S.lang === "en" && !!S.role && isEleve(); }
function trDict() { if (!I18N) { try { I18N = JSON.parse(document.getElementById("i18nEn").textContent); } catch (e) { I18N = {}; } } return I18N; }
const TR_NUM = /\d+(?:[.,]\d+)?½?|½/g, TR_DAY = /\b(lun|mar|mer|jeu|ven|sam|dim)\. (?=§)/g, TR_MON = /§ (janv\.|févr\.|mars|avr\.|mai|juin|juil\.|août|sept\.|oct\.|nov\.|déc\.)(?=\s|$|[·,)])/g;
const TR_DAYS = { lun: "Mon", mar: "Tue", mer: "Wed", jeu: "Thu", ven: "Fri", sam: "Sat", dim: "Sun" };
const TR_MONS = { "janv.": "Jan", "févr.": "Feb", "mars": "Mar", "avr.": "Apr", "mai": "May", "juin": "Jun", "juil.": "Jul", "août": "Aug", "sept.": "Sep", "oct.": "Oct", "nov.": "Nov", "déc.": "Dec" };
let TR_NAMES = null, TR_NKEY = "";
function trNames() {
    const c = typeof cls === "function" && cls(), L = [];
    if (typeof BD_CAST !== "undefined") BD_CAST.forEach(x => L.push(x[0]));
    if (c && c.name) L.push(c.name);
    (c && c.students || []).forEach(x => { if (x.prenom) { if (x.nom) { L.push(x.prenom + " " + x.nom); L.push(x.prenom + " " + x.nom[0] + "."); } L.push(x.prenom); } });
    const k = L.join("|");
    if (k !== TR_NKEY) { TR_NKEY = k; const u = L.filter((v, i) => L.indexOf(v) === i).sort((a, b) => b.length - a.length).map(v => v.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
        TR_NAMES = u.length ? new RegExp("(^|[^A-Za-zÀ-ÿ])(" + u.join("|") + ")(?![A-Za-zÀ-ÿ])", "g") : null; }
    return TR_NAMES;
}
function trNorm(t, withNames) {
    const nm = [], nb = [], dy = [], mo = [];
    if (withNames) { const R = trNames(); if (!R) return null; t = t.replace(R, (m, a, b) => { nm.push(b); return a + "¤"; }); if (!nm.length) return null; }
    t = t.replace(TR_NUM, m => { nb.push(m); return "§"; });
    t = t.replace(TR_DAY, (m, d) => { dy.push(TR_DAYS[d]); return "mer. "; });
    t = t.replace(TR_MON, (m, x) => { mo.push(TR_MONS[x]); return "§ déc."; });
    return { k: t, nm: nm, nb: nb, dy: dy, mo: mo };
}
function trFill(en, o) {
    let i = 0, j = 0, d = 0, m = 0;
    en = en.replace(/\bWed\b/g, w => o.dy.length ? o.dy[d++] || w : w).replace(/\bDec\b/g, w => o.mo.length ? o.mo[m++] || w : w);
    return en.replace(/¤/g, () => o.nm[i++] || "").replace(/§/g, () => { const v = o.nb[j++]; return v === undefined ? "" : v; });
}
/* Traduit une chaîne affichée ; renvoie null si elle n'est pas dans le dictionnaire */
function tr(t) {
    const k0 = t.replace(/\s+/g, " ").trim();
    if (!k0 || !/[A-Za-zÀ-ÿ]/.test(k0)) return null;
    if (k0 in TR_CACHE) return TR_CACHE[k0];
    const Dc = trDict(); let r = null;
    if (Object.prototype.hasOwnProperty.call(Dc, k0)) r = Dc[k0];
    else { let o = trNorm(k0, false); if (o && Object.prototype.hasOwnProperty.call(Dc, o.k)) r = trFill(Dc[o.k], o);
        else { o = trNorm(k0, true); if (o && Object.prototype.hasOwnProperty.call(Dc, o.k)) r = trFill(Dc[o.k], o); } }
    if (++TR_N > 4000) { TR_N = 0; for (const k in TR_CACHE) delete TR_CACHE[k]; }
    TR_CACHE[k0] = r; return r;
}
/* Texte libre (voix, fenêtres) : phrase entière, sinon phrase par phrase */
function trText(t) {
    if (!t) return t; const w = tr(t); if (w !== null) return w;
    return String(t).split(/(\s*[.!?…]\s+|\n+)/).map(p => { if (!/[A-Za-zÀ-ÿ]/.test(p)) return p; let a = tr(p); if (a === null) { a = tr(p + "."); if (a !== null) a = a.replace(/\.$/, ""); } return a === null ? p : a; }).join("");
}
const TR_SKIP = { SCRIPT: 1, STYLE: 1, TEXTAREA: 1, NOSCRIPT: 1 }, TR_ATTR = ["placeholder", "aria-label", "title", "alt"];
function trNode(n) {
    if (n.nodeType === 3) { const p = n.parentNode; if (!p || TR_SKIP[p.nodeName]) return; const v = n.nodeValue; let w = tr(v);
        if (w === null && /[.!?…]\s+\S/.test(v)) { const x = trText(v.trim()); if (x !== v.trim()) w = x; }
        if (w !== null) { const lead = v.match(/^\s*/)[0], tail = v.match(/\s*$/)[0], nv = lead + w + tail; if (nv !== v) n.nodeValue = nv; } return; }
    if (n.nodeType !== 1 || n.nodeName === "SCRIPT" || n.nodeName === "STYLE" || n.hasAttribute("data-notr")) return;
    for (let i = 0; i < TR_ATTR.length; i++) { const a = n.getAttribute(TR_ATTR[i]); if (a) { const w = tr(a); if (w !== null && w !== a) n.setAttribute(TR_ATTR[i], w); } }
    if (n.nodeName === "INPUT" && (n.type === "button" || n.type === "submit") && n.value) { const w = tr(n.value); if (w !== null) n.value = w; }
    if (n.nodeName === "TEXTAREA" && n.value && !n.getAttribute("data-trd")) { const w = tr(n.value); if (w !== null) { n.value = w; n.setAttribute("data-trd", "1"); } }
    if (TR_SKIP[n.nodeName]) return;
    let c = n.firstChild; while (c) { const nx = c.nextSibling; trNode(c); c = nx; }
}
let TR_LAST = false;
function trAll() { TR_LAST = trOn(); document.documentElement.lang = trOn() ? "en" : "fr"; if (trOn()) trNode(document.body); }
let trObs = null;
function trInit() {
    if (trObs || typeof MutationObserver === "undefined") return;
    trObs = new MutationObserver(ms => { if (!trOn()) return; for (let i = 0; i < ms.length; i++) { const m = ms[i];
        if (m.type === "characterData") trNode(m.target);
        else if (m.type === "attributes") trNode(m.target);
        else for (let j = 0; j < m.addedNodes.length; j++) trNode(m.addedNodes[j]); } });
    trObs.observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: TR_ATTR });
    try { const _c = window.confirm, _a = window.alert, _p = window.prompt;
        window.confirm = function (m) { return _c.call(window, trOn() ? trText(m) : m); };
        window.alert = function (m) { return _a.call(window, trOn() ? trText(m) : m); };
        window.prompt = function (m, d) { return _p.call(window, trOn() ? trText(m) : m, d); }; } catch (e) { }
    try { if (window.speechSynthesis) { const ss = window.speechSynthesis, _s = ss.speak.bind(ss);
        ss.speak = function (u) { try { if (trOn() && u && u.text) { u.text = trText(u.text); u.lang = "en-GB"; const v = ss.getVoices().filter(x => /^en/i.test(x.lang));
            u.voice = v.find(x => /^en(-|_)GB/i.test(x.lang)) || v[0] || null; } } catch (e) { } return _s(u); }; } } catch (e) { }
}
'''
sub('/* Bouton « Écouter » (tablette élève) : lit les titres et paragraphes de l\'écran */', JS+'/* Bouton « Écouter » (tablette élève) : lit les titres et paragraphes de l\'écran */')
# action langSet
sub('''        case "fszSet":
            S.fsz = +el.dataset.v || 0;''','''        case "langSet":
            S.lang = el.dataset.v === "en" ? "en" : "fr";
            persist();
            render();
            trAll();
            break;
        case "fszSet":
            S.fsz = +el.dataset.v || 0;''')
# render : langue du document + passe complète
sub('''    syncTab();
    renderTop();
    if (dockOn)''','''    syncTab();
    trInit();
    document.documentElement.lang = trOn() ? "en" : "fr";
    if (trOn() !== TR_LAST) setTimeout(trAll, 0);
    renderTop();
    if (dockOn)''')
# readAloud : la voix choisie est remplacée par une voix anglaise dans la surcouche speak
open(p,'w',encoding='utf-8').write(s); print('ok', len(D))
