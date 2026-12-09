#!/usr/bin/env python3
"""8.5.0-alpha · Lot C (Courses & séries) : 3 types de course (durée fixe, distance fixe, passage de balise),
retrait des exemples de course et des modèles de jeux (insérés depuis la Séquence), modèles affichés seulement s'il y en a, sinon proposition du bac."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

# Type « Passage de balise » : course au temps avec signal. Anciennes courses avec signal réglé = type balise.
sub("""const balOn = c => { c = c || course(); return c.type !== "dist" && !c.bac; };""",
"""const isBal = c => { c = c || course(); return c.type !== "dist" && !c.bac && (c.bal === true || (c.bal !== false && (+c.balT > 0 || !!c.ar))); };
const balOn = c => isBal(c);""")
sub("""    <button data-action="courseType" data-v="time" aria-pressed="${!d}" ${locked ? "disabled" : ""}>⏱ Durée fixe · on compte les plots</button>
    <button data-action="courseType" data-v="dist" aria-pressed="${d}" ${locked ? "disabled" : ""}>📏 Distance fixe · on chronomètre</button></div></div>`;""",
"""    <button data-action="courseType" data-v="time" aria-pressed="${!d && !isBal()}" ${locked ? "disabled" : ""}>⏱ Durée fixe · on compte les plots</button>
    <button data-action="courseType" data-v="dist" aria-pressed="${d}" ${locked ? "disabled" : ""}>📏 Distance fixe · on chronomètre</button>
    <button data-action="courseType" data-v="bal" aria-pressed="${isBal()}" ${locked || course().bac ? "disabled" : ""}>🎯 Passage de balise · signal régulier</button></div></div>`;""")
sub("""        case "courseType": {
            const v = el.dataset.v, c = course();
            if ((c.type || "time") === v)
                break;""",
"""        case "courseType": {
            const v = el.dataset.v, c = course();
            /* Durée fixe ⇄ Passage de balise : même structure de séries, rien n'est effacé */
            if (c.type !== "dist" && v !== "dist") {
                if (v === "bal" && !isBal(c)) {
                    c.bal = true;
                    c.balT = +c._balT || 60;
                }
                else if (v === "time" && isBal(c)) {
                    c.bal = false;
                    c._balT = +c.balT || 0;
                    c.balT = 0;
                    c.ar = false;
                }
                persist();
                render();
                break;
            }
            if ((c.type || "time") === v || (v === "bal" && c.type !== "dist"))
                break;""")
sub("""                c.type = v === "dist" ? "dist" : "time";
                if (v === "dist") {""", """                c.type = v === "dist" ? "dist" : "time";
                if (v === "bal") {
                    c.bal = true;
                    c.balT = +c._balT || 60;
                }
                if (v === "dist") {
                    c.bal = false;
                    c.balT = 0;
                    c.ar = false;""")
# Réglages de balise seulement pour ce type ; la FCE visée reste pour toutes les courses au temps
sub("""  <div class="sub-blk"><h3>⏱ Passage de balise</h3>""", """  ${isBal(c) ? `<div class="sub-blk"><h3>🎯 Passage de balise</h3>""")
i = s.index("""function courseOptsHtml(c, locked) {""")
j = s.rindex("""  </div>`;
}""", 0, i)
s = s[:j] + """  </div>` : ""}`;
}""" + s[j + len("""  </div>`;
}"""):]
sub("""    return opt + (balOn(c) ? arOptsHtml(c) : "");""", """    return opt + (c.type !== "dist" && !c.bac ? arOptsHtml(c) : "");""")
sub("""<input type="number" id="balT" value="${t}" min="0" step="5" style="width:80px"> s pendant les séries <span class="hint">(0 = pas de signal)</span></label>""",
    """<input type="number" id="balT" value="${t}" min="5" step="5" style="width:80px"> s pendant les séries</label>""")
sub("""        course().balT = Math.max(0, parseNum(t.value) || 0);""", """        course().balT = Math.max(0, parseNum(t.value) || 0);
        if (course().bal && !course().balT)
            course().balT = 60;""")
# Exemples de course retirés (durée et distance)
a = s.index("""    <div class="sub-blk"><h3>Exemples de course</h3><div class="presets">""")
b = s.index("</div></div>", a) + len("</div></div>")
s = s[:a] + s[b + 1:]
sub("""    <div class="sub-blk"><h3>Exemples de course</h3>
    <div class="presets">${DIST_PRESETS.map(([l], i) => `<button class="btn small" data-action="distPreset" data-i="${i}" ${locked ? "disabled" : ""}>${l}</button>`).join("")}</div></div>
""", "")
# Modèles de jeux retirés de Courses & séries (ils s'ajoutent depuis Jeux, dans la Séquence)
sub("""    blocks.courses = gameModelsPanel(locked) + blocks.courses + courseModelsPanel(locked);""", """    blocks.courses = blocks.courses + courseModelsPanel(locked);""")
# Modèles de course : liste seulement s'il y en a, sinon proposition du bac
sub("""    </tbody></table></div>` : `<p class="hint">Aucun modèle pour l'instant.</p>`}""",
    """    </tbody></table></div>` : `<div class="row"><span class="hint">Aucun modèle enregistré.</span>${S.settings.courses.some(c => c.bac) ? "" : `<button class="btn small" data-action="bacNew" ${locked ? "disabled" : ""}>＋ Course du bac (3 × 500 m)</button>`}</div>`}""")
sub("""    <p class="hint">Un modèle garde tous les réglages de la course : séries ou fractions, récupération, départs, soucoupes, pénalités et projet de l'élève. Il sert à recréer la course en un geste.</p>""",
    """    <p class="hint">Un modèle garde tous les réglages de la course : séries ou fractions, récupération, départs, balise, soucoupes, pénalités et projet de l'élève. Il sert à recréer la course en un geste. Les jeux s'ajoutent depuis le menu Jeux, dans la Séquence.</p>""")
open(p, "w", encoding="utf-8").write(s); print("ok")
