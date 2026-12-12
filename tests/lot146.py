# 8.10.0 · Onglet Carnet : page propre (plus dans Mes élèves), en deux temps : « 📤 Avant le cours » (ce qui part sur les
# tablettes) puis « 📥 À la fin du cours » (ce qui est récupéré), et l'aperçu de la tablette en bas
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''        if (view === "carnetcfg")
            return "u1";''','''        if (view === "carnetcfg")
            return "uc";''')
sub('''SECT.u1 = { ico: "👥", t: "Mes élèves", grp: true, tabs: [["eleves", "👥 Classes & élèves", "prep"]] };''','''SECT.u1 = { ico: "👥", t: "Mes élèves", grp: true, tabs: [["eleves", "👥 Classes & élèves", "prep"]] };
SECT.uc = { ico: "📓", t: "Carnet de l'élève", grp: true, tabs: [] };''')
a=s.index('function renderCarnetCfg() {'); b=s.index('\n}\n',a)
body=s[a:b]
def rep(x,y):
    global body; assert body.count(x)==1,x[:60]; body=body.replace(x,y)
rep('''    $("#main").innerHTML = sectHeader() + cnImpHtml() + `<p class="ck-sub">''','''    const PJH = pjProfHtml(), cut = PJH.indexOf('<section class="panel"><div class="row between"><h2>📥 Projets'), pjCfg = cut > 0 ? PJH.slice(0, cut) : PJH, pjRecv = cut > 0 ? PJH.slice(cut) : "";
    $("#main").innerHTML = sectHeader() + `<h2 class="cn-part">📤 Avant le cours <span class="hint">ce qui part sur les tablettes avec le QR de séance</span></h2>` + cnImpHtml() + `<p class="ck-sub">''')
rep('''${pjProfHtml()}<section class="panel"><h2>📓 Carnet de l'élève<''','''${pjCfg}<section class="panel"><h2>📓 Carnet de l'élève<''')
rep('''  </section>
  <section class="panel"><h2>📥 Carnets de séance reç''','''  </section>
  <h2 class="cn-part">📥 À la fin du cours <span class="hint">ce qui est récupéré avec 📥 Récupérer les saisies</span></h2>
  ${pjRecv}
  <section class="panel"><h2>📥 Carnets de séance reç''')
s=s[:a]+body+s[b:]
sub('''.lec-strip{display:none}''','''.cn-part{margin:18px 4px 6px;font-size:20px;color:#082657;border-bottom:3px solid #F08C00;padding-bottom:4px}body.hc .cn-part{color:#fff}
.lec-strip{display:none}''')
open(p,'w',encoding='utf-8').write(s); print('ok')
