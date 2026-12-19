# 8.15.2 · fiches bilans : date du cours concerné (jour où la course a été lancée), et non date du jour
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''function launch(ts) {
    const c = race().chrono;
    c.acc = 0;
    c.startedAt = ts;''','''function launch(ts) {
    const c = race().chrono;
    c.acc = 0;
    c.startedAt = ts;
    race().day = todayKey(new Date(ts || Date.now()));''')
sub('''function buildResultsPdf() {''','''/* Jour du cours d'une course : enregistré au lancement du chrono ; sinon jour du dernier départ ; sinon aujourd'hui */
function raceDay(k, cid) {
    const r = ((k || cls()).races || {})[cid];
    if (r && r.day)
        return r.day;
    if (r && r.chrono && r.chrono.startedAt)
        return todayKey(new Date(r.chrono.startedAt));
    return todayKey();
}
function sessionDay(k, cs) {
    k = k || cls();
    cs = cs || S.settings.courses.filter(c => hasData(k, c.id));
    const ds = cs.map(c => raceDay(k, c.id)).sort();
    return ds.length ? ds[ds.length - 1] : todayKey();
}
const dayLong = key => { const [y, m, d] = key.split("-").map(Number); return new Date(y, m - 1, d).toLocaleDateString("fr-FR", { weekday: "long", day: "numeric", month: "long", year: "numeric" }); };
function buildResultsPdf() {''')
sub('''    const date = new Date().toLocaleDateString("fr-FR", { weekday: "long", day: "numeric", month: "long", year: "numeric" });
    const doc = new PDFDoc();''','''    const sDay = sessionDay(k, cs), date = dayLong(sDay);
    const doc = new PDFDoc();''')
# titre de chaque course : sa date si elle diffère du jour de la fiche
sub('''            y = sectionTitle(`${c.name} · ${courseSummary(c)}`, y, x.ran ?''','''            y = sectionTitle(`${c.name} · ${courseSummary(c)}${raceDay(k, c.id) !== sDay ? " · " + dateFr(raceDay(k, c.id)) : ""}`, y, x.ran ?''')
sub('''    const name = `demi-fond_fiches_${cls().name.replace(/\\W+/g, "-")}_${new Date().toISOString().slice(0, 10)}.pdf`;''','''    const name = `demi-fond_fiches_${cls().name.replace(/\\W+/g, "-")}_${sessionDay()}.pdf`;''')
sub('''_${all ? "seance" : course().name.replace(/\\W+/g, "-")}_${new Date().toISOString().slice(0, 10)}.csv`''','''_${all ? "seance" : course().name.replace(/\\W+/g, "-")}_${all ? sessionDay() : raceDay(cls(), course().id)}.csv`''')
open(p,'w',encoding='utf-8').write(s); print('ok')
