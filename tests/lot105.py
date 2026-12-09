#!/usr/bin/env python3
"""8.7.0-alpha · Rôle des élèves inaptes donné par l'enseignant (Observation & co-observation) : enregistré, transmis par le QR, affiché dans le carnet."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
sub('''    if (d.stat) {''', '''    if (d.irole) {
        const s0 = cls().students.find(x => x.id === d.irole);
        if (s0) {
            s0.irole = t.value === "" ? null : +t.value;
            persist();
        }
        return;
    }
    if (d.stat) {''')
sub('''k.students.some(s => s.stat) ? { pr: Object.fromEntries(k.students.filter(s => s.stat).map(s => [s.id, s.stat === "inap" ? (s.resp || []) : 0])) } : {}),''',
    '''k.students.some(s => s.stat) ? { pr: Object.fromEntries(k.students.filter(s => s.stat).map(s => [s.id, s.stat === "inap" ? (s.resp || []) : 0])), ir: Object.fromEntries(k.students.filter(s => isInap(s) && s.irole != null).map(s => [s.id, s.irole])) } : {}),''')
sub('''        else if (Array.isArray(v)) {
            x.stat = "inap";
            x.resp = v.slice();
        } });''', '''        else if (Array.isArray(v)) {
            x.stat = "inap";
            x.resp = v.slice();
            const ir = p.cls.ir && p.cls.ir[x.id];
            x.irole = typeof ir === "number" && INAP_ROLES[ir] ? ir : null;
        } });''')
sub('''    ${has("role") ? `<span class="opt-l">🎽 Rôle tenu pendant la leçon</span><div class="seg wrap" role="group">${INAP_ROLES.map((t, j) => `<button data-action="cnRess" data-path="i|role" data-v="${j}" aria-pressed="${I.role === j}">${esc(t)}</button>`).join("")}</div>` : ""}''',
    '''    ${s_.irole != null && INAP_ROLES[s_.irole] ? `<p class="chip good" style="display:inline-block">🎽 Ton rôle : <b>${esc(INAP_ROLES[s_.irole])}</b></p>` : has("role") ? `<span class="opt-l">🎽 Rôle tenu pendant la leçon</span><div class="seg wrap" role="group">${INAP_ROLES.map((t, j) => `<button data-action="cnRess" data-path="i|role" data-v="${j}" aria-pressed="${I.role === j}">${esc(t)}</button>`).join("")}</div>` : ""}''')
# Carnet reçu : rôle donné par l'enseignant si l'élève n'en a pas choisi
sub('''        if (I.role != null)
            L.push(`<p>Rôle : <b>${esc(INAP_ROLES[I.role] || "")}</b></p>`);''', '''        const sx = cls().students.find(y => y.id === sid), rr = I.role != null ? I.role : sx && sx.irole;
        if (rr != null)
            L.push(`<p>Rôle : <b>${esc(INAP_ROLES[rr] || "")}</b></p>`);''')
sub('''        if (isProf() && (ui.view === "vma" || ui.view === "exos"))
            T[0] = "J'anime · " + T[0]; }''', '''        if (isProf() && (ui.view === "vma" || ui.view === "exos") && T[0].indexOf("J'anime") !== 0)
            T[0] = "J'anime · " + T[0]; }''')
open(p, "w", encoding="utf-8").write(s); print("ok")
