# 8.7.4 · Séquence vierge : aucun titre ni contenu proposé ; l'enseignant les ajoute
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''function defaultPlan(n) {''','''/* Anciennes propositions (avant 8.7.4) : reconnues pour être retirées si l'enseignant ne les a pas modifiées */
const OLD_PLAN = [["Test VMA et premier contrat", ["resp"]], ["Zombie Frac' (fractionné court) et jeu de relais", ["fou"]], ["Contrat de course et Gare aux loups", ["allure"]], ["Zombie Frac' (fractionné long) et jeu de relais", ["att"]], ["Kart'Endurance et auto-évaluation", ["resp", "att"]], ["Zombie Frac' (fractionné long) et Gare aux loups", ["allure", "fou"]], ["Bats tes perfs : nouveau test VMA", ["projet"]], ["Évaluation de fin de cycle", ["resp", "att", "fou", "allure", "projet"]]];
function emptySeance() { return { title: "", date: "", items: [], pil: [], note: "" }; }
function defaultPlan(n) { return Array.from({ length: n }, emptySeance); }
function oldDefaultPlan(n) {''')
sub('''    if (!cy.plan)
        cy.plan = defaultPlan(n);
    while (cy.plan.length < n)
        cy.plan.push({ title: "Séance " + (cy.plan.length + 1), date: "", items: [], pil: [], note: "" });''','''    if (!cy.plan)
        cy.plan = defaultPlan(n);
    if (cy.planV !== 2) {
        cy.planV = 2;
        cy.plan.forEach((q, i) => { const o = OLD_PLAN[i], untouched = !q.date && !(q.note || "").trim() && !q.ok;
            if (untouched && o && q.title === o[0] && JSON.stringify(q.pil || []) === JSON.stringify(o[1])) {
                q.title = "";
                q.items = [];
                q.pil = [];
            }
            else if (untouched && q.title === "Séance " + (i + 1) && !(q.items || []).length && !(q.pil || []).length)
                q.title = ""; });
    }
    while (cy.plan.length < n)
        cy.plan.push(emptySeance());''')
sub('''<label class="f" style="min-width:300px;flex:1">Titre<input data-pg="title" data-i="${i}" value="${esc(p.title || "")}"></label>''','''<label class="f" style="min-width:300px;flex:1">Titre<input data-pg="title" data-i="${i}" value="${esc(p.title || "")}" placeholder="Titre de la séance ${i + 1}"></label>''')
sub('''<button class="btn small" data-action="progReset">↺ Séquence par défaut</button>''','''<button class="btn small" data-action="progReset">🗑 Vider la séquence</button>''')
sub('''            confirmBox("Séquence par défaut", "La séquence des séances sera remplacée par une proposition type.", "Remplacer", () => { CY().plan = defaultPlan(CY().nbSeances || 8); persist(); render(); });''','''            confirmBox("Vider la séquence", "Dates, titres, contenus, piliers et remarques de toutes les séances seront effacés.", "Vider", () => { CY().plan = defaultPlan(CY().nbSeances || 8); CY().planV = 2; persist(); render(); });''')
sub('Version 8.7.3-alpha · ⓘ','Version 8.7.4-alpha · ⓘ')
sub('version: "8.7.3-alpha", date: "9 décembre 2026"','version: "8.7.4-alpha", date: "9 décembre 2026"')
open(p,'w',encoding='utf-8').write(s); print('ok')
