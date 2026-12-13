# 8.10.1 · finitions de l'échauffement guidé : titre, pas de bouton Animer/Légende, Animer coupé
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('course: [`Leçon du jour · ${c.name}`, courseSummary(c)]','course: ui.wuOn && isProf() && wuChrW() ? ["Leçon du jour · Échauffement", wuChrW().t + " · " + mmss(wuChrDur(wuChrW()))] : [`Leçon du jour · ${c.name}`, courseSummary(c)]')
sub('''    if (ui.view === "course" && (isProf() || isEleve()) && !on) {''','''    if (ui.view === "course" && (isProf() || isEleve()) && !on && !(ui.wuOn && isProf())) {''')
sub('''            ui.wuOn = !ui.wuOn;
            if (ui.wuOn && !wuChrSt().t0''','''            ui.wuOn = !ui.wuOn;
            ui.animer = false;
            if (ui.wuOn && !wuChrSt().t0''')
sub('''.wu-now{text-align:center;padding:6px 0}''','''.wu-chr .btn-row.center{justify-content:center}.wu-now{text-align:center;padding:6px 0}''')
open(p,'w',encoding='utf-8').write(s); print('ok')
