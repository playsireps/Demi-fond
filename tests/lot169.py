# 8.14.0 · Animer sur téléphone : chronomètre compact, bandeau de la leçon replié (touchable), outils de saisie derrière un bouton
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''const strip = (A.prog || A.pil) ? `<div class="lec-strip">''','''const strip = (A.prog || A.pil) ? `<div class="lec-strip${ui.lecStripOpen ? " open" : ""}" data-action="lecStripT" role="button" aria-expanded="${!!ui.lecStripOpen}">''')
sub('''      <div class="ctrls">${ctrl}</div>
    </div>''','''      <div class="ctrls">${ctrl}${ui.animer && ui.view === "course" && isProf() ? `<button class="btn dk-tools-t" data-action="dkToolsT" aria-pressed="${!!ui.dkTools}">🛠 Saisie</button>` : ""}</div>
    </div>''')
sub('''        case "animerOff":''','''        case "lecStripT":
            ui.lecStripOpen = !ui.lecStripOpen;
            { const x = $(".lec-strip"); if (x) {
                x.classList.toggle("open", ui.lecStripOpen);
                x.setAttribute("aria-expanded", String(ui.lecStripOpen));
            } }
            if ($("#tiles"))
                fitTiles();
            break;
        case "dkToolsT":
            ui.dkTools = !ui.dkTools;
            document.body.classList.toggle("dk-tools-on", ui.dkTools);
            el.setAttribute("aria-pressed", String(ui.dkTools));
            { const d = $("#dock"); if (d)
                document.documentElement.style.setProperty("--dh", d.offsetHeight + "px"); }
            if ($("#tiles"))
                fitTiles();
            break;
        case "animerOff":''')
sub('''    document.body.classList.toggle("animer", on);''','''    document.body.classList.toggle("animer", on);
    document.body.classList.toggle("dk-tools-on", !!ui.dkTools);''')
sub('''\n.sp-time{''','''\n.dk-tools-t{display:none}
@media (max-width:600px){
  body.animer .dk-chrono{padding:6px 8px!important;gap:2px 8px}
  body.animer .dk-chrono svg,body.animer .dk-chrono .sub,body.animer .dk-chrono .dk-course{display:none}
  body.animer .dk-chrono .time{font-size:30px!important}
  body.animer .dk-chrono .phase{font-size:13px}
  body.animer .dk-chrono .timeline{height:6px}
  body.animer .dk-chrono .ctrls{margin-top:2px}
  body.animer .dk-chrono .btn{min-height:38px;padding:4px 10px;font-size:14px}
  body.animer .dk-tools-t{display:inline-block}
  body.animer:not(.dk-tools-on) .dk-tools{display:none!important}
  body.animer .dk-track,body.animer .dk-legend{display:none!important}
  body.animer .lec-strip{cursor:pointer;padding:4px 8px!important;font-size:13px}
  body.animer .lec-strip:not(.open){flex-wrap:nowrap}
  body.animer .lec-strip:not(.open)>div{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0;flex:1 1 auto}
  body.animer .lec-strip:not(.open)>div+div{display:none}
  body.animer .lec-strip:not(.open)::after{content:"▾";margin-left:6px}
  body.animer .animer-head .ah-t{font-size:15px}
  body.animer .animer-head .ah-t span{display:none}
  body.animer .animer-head .ah-q{display:none}
  body.animer .animer-head .btn{min-height:38px!important}
}
.sp-time{''')
sub('<button class="btn" data-action="animerOff">✕ Quitter le mode Animer</button>','<button class="btn" data-action="animerOff">✕ Quitter<span class="ah-q"> le mode Animer</span></button>')
open(p,'w',encoding='utf-8').write(s); print('ok')
