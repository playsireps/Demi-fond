#!/usr/bin/env python3
"""8.6.0-alpha · Refonte graphique de l'accueil élève (« Sport gaming ») : bandeau panoramique compact sans slogan,
tuiles de sélection (bento), typographie condensée système, micro-interactions ; styles isolés sous .gx.
Auteurs affichés : Emilie BIDAULT et Quentin DELISLE (crédit historique de Romain CHAUVIRE gardé dans « À propos »)."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

# ---------- Accueil élève : mêmes intitulés, mêmes actions, mêmes illustrations ----------
a = s.index("""    $("#main").innerHTML = `<div class="bd2">
    <div class="bd2-planche">""")
b = s.index("""  </div>`;
}""", a) + len("""  </div>`;
}""")
s = s[:a] + """    $("#main").innerHTML = `<div class="gx">
    <header class="gx-hero">
      ${illu("accueil-heros", "Des élèves qui courent ensemble, du stade vers le parc", "gx-hero-img")}
      <div class="gx-hero-txt"><span class="gx-brand">N'EPS numérique</span><h2 class="gx-name">Demi-fond</h2></div>
    </header>
    <div class="gx-grid">
      <button class="gx-tile gx-eps" data-action="go" data-view="eps">
        ${illu("eps-piste", "Des élèves en cours d'EPS sur la piste d'athlétisme", "gx-img")}
        <span class="gx-cap">
          <span class="gx-tag">En EPS</span>
          <span class="gx-h">J'apprends avec ma classe.</span>
          <span class="gx-steps"><b>Avant</b><i>·</i><b>Pendant</b><i>·</i><b>Après</b></span>
          <span class="gx-chip${today ? " on" : ""}">${lecon}</span>
        </span>
        <span class="gx-go" aria-hidden="true">›</span>
      </button>
      <button class="gx-tile gx-perso" data-action="go" data-view="perso">
        ${illu("perso-parc", "Un adolescent qui court dans un parc, au bord de l'eau", "gx-img")}
        <span class="gx-cap">
          <span class="gx-tag">Mon entraînement</span>
          <span class="gx-h">Je cours pour moi.</span>
          <span class="gx-steps"><b>Je choisis</b><i>·</i><b>Je pratique</b><i>·</i><b>Je progresse</b></span>
          <span class="gx-chip">Pour toi seul · rien n'est envoyé à ton enseignant</span>
        </span>
        <span class="gx-go" aria-hidden="true">›</span>
      </button>
      <button class="gx-tile gx-tools" data-action="boxOpen" data-from="home">
        ${illu("outils", "Le matériel de course : plots, échelle de rythme, cerceaux, gourde et sifflet", "gx-img")}
        <span class="gx-cap">
          <span class="gx-tag">Ma boîte à outils</span>
          <span class="gx-h">Calculer, chronométrer, comprendre.</span>
          <span class="gx-more">Calculateurs · chronos et minuteurs · échelle de ressenti · lexique</span>
        </span>
        <span class="gx-go" aria-hidden="true">›</span>
      </button>
    </div>
    <div class="gx-foot"><button class="btn small" data-action="about">ⓘ Aide · installer l'application</button></div>
  </div>`;
}""" + s[b:]

CSS = r"""
/* =====================================================================
   8.6 · Accueil élève « Sport gaming » (styles isolés sous .gx, aucune autre page touchée)
   Palette d'origine : marine #082657 / #07346D, citron #C8F000, bleu EPS #00A5ED, vert entraînement #1E5C12,
   orange #F59A1B. Polices système : Avenir Next Condensed (iPad) ou équivalent condensé ; texte : police système.
   ===================================================================== */
.gx{--gx-cond:"Barlow Condensed","Avenir Next Condensed","AvenirNextCondensed-Bold","Roboto Condensed","Arial Narrow",sans-serif-condensed,var(--display);
  --gx-navy:#082657;--gx-lime:#C8F000;--gx-r:16px;width:100%;max-width:1100px;margin:0 auto;padding:0 2px 44px;box-sizing:border-box}
.gx picture{display:block;overflow:hidden}.gx picture img{display:block;width:100%;height:100%;object-fit:cover}
/* Bandeau panoramique compact */
.gx-hero{position:relative;height:136px;height:clamp(108px,20vw,168px);border-radius:var(--gx-r);overflow:hidden;background:var(--gx-navy);
  box-shadow:0 6px 18px rgba(8,38,87,.28),inset 0 0 0 1px rgba(200,240,0,.35);margin-bottom:10px}
.gx-hero-img{position:absolute;top:0;right:0;bottom:0;left:30%}.gx-hero-img img{object-position:right top}
.gx-hero:before{content:"";position:absolute;z-index:1;top:0;bottom:0;left:0;width:78%;
  background:linear-gradient(90deg,#082657 0,#082657 36%,rgba(8,38,87,.82) 56%,rgba(8,38,87,0) 100%)}
.gx-hero:after{content:"";position:absolute;z-index:2;left:0;right:0;bottom:0;height:3px;background:linear-gradient(90deg,var(--gx-lime),rgba(200,240,0,.15) 60%,rgba(245,154,27,.7))}
.gx-hero-txt{position:absolute;z-index:3;left:20px;left:clamp(16px,3vw,32px);top:50%;-webkit-transform:translateY(-50%);transform:translateY(-50%)}
.gx-brand{display:inline-block;font-family:var(--gx-cond);font-size:13px;font-size:clamp(12px,1.6vw,15px);font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--gx-lime)}
.gx-name{margin:0;font-family:var(--gx-cond);font-size:56px;font-size:clamp(44px,8.4vw,84px);line-height:.88;font-weight:800;font-style:italic;text-transform:uppercase;letter-spacing:-.01em;color:#fff;
  text-shadow:0 2px 14px rgba(0,0,0,.35)}
/* Tuiles de sélection (bento) */
.gx-grid{display:grid;grid-template-columns:1fr;gap:10px}
.gx-tile{position:relative;display:block;width:100%;min-height:200px;padding:0;margin:0;border:0;border-radius:var(--gx-r);overflow:hidden;cursor:pointer;
  text-align:left;font:inherit;color:#fff;background:var(--gx-navy);
  box-shadow:0 6px 16px rgba(8,38,87,.25),inset 0 0 0 1px var(--gx-acc,rgba(255,255,255,.25));
  -webkit-transition:-webkit-transform .2s ease,box-shadow .2s ease;transition:transform .2s ease,box-shadow .2s ease;-webkit-tap-highlight-color:transparent}
.gx-eps{--gx-acc:rgba(0,165,237,.75);--gx-bg:7,52,109;min-height:236px}
.gx-perso{--gx-acc:rgba(245,154,27,.8);--gx-bg:30,92,18}
.gx-tools{--gx-acc:rgba(245,154,27,.8);--gx-bg:8,38,87;min-height:196px}
.gx-tile .gx-img{position:absolute;top:0;right:0;bottom:0;left:0}
.gx-tile .gx-img img{-webkit-transition:-webkit-filter .2s ease;transition:filter .2s ease}
.gx-tile:after{content:"";position:absolute;z-index:1;left:0;right:0;top:0;height:4px;background:var(--gx-acc)}
.gx-cap{position:absolute;z-index:2;left:0;right:0;bottom:0;display:block;padding:44px 16px 14px;
  background:linear-gradient(180deg,rgba(var(--gx-bg),0) 0,rgba(var(--gx-bg),.78) 38%,rgba(var(--gx-bg),.96) 100%)}
.gx-tag{display:inline-block;padding:3px 10px;border-radius:6px;font-family:var(--gx-cond);font-size:15px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#fff;background:#0062C4;
  box-shadow:inset 0 0 0 1px rgba(255,255,255,.35)}
.gx-perso .gx-tag,.gx-tools .gx-tag{background:#F59A1B;color:#082657;box-shadow:none}
.gx-h{display:block;margin-top:6px;font-family:var(--gx-cond);font-size:28px;line-height:1;font-weight:800;font-style:italic;text-transform:uppercase;letter-spacing:.005em;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.4)}
.gx-steps{display:-webkit-flex;display:flex;-webkit-flex-wrap:wrap;flex-wrap:wrap;-webkit-align-items:baseline;align-items:baseline;margin-top:5px;font-size:15px;font-weight:700;color:#fff}.gx-steps b{white-space:nowrap}.gx-steps i{font-style:normal;margin:0 6px;color:#00A5ED}
.gx-perso .gx-steps i{color:#F59A1B}
.gx-chip{display:inline-block;margin-top:8px;padding:5px 11px;border-radius:999px;font-size:13px;font-weight:800;line-height:1.25;color:#082657;background:#fff}
.gx-chip.on{background:var(--gx-lime);color:#082657}.gx-perso .gx-chip{color:#1E5C12}
.gx-more{display:block;margin-top:5px;font-size:14px;font-weight:700;color:#FFD9A0}
.gx-go{position:absolute;z-index:3;right:12px;top:12px;width:34px;height:34px;line-height:31px;text-align:center;border-radius:50%;font-size:26px;font-weight:900;color:#082657;background:rgba(255,255,255,.92);
  box-shadow:0 2px 6px rgba(0,0,0,.25)}
/* Boîte à outils : image en fond, texte en bas, comme les autres tuiles */
.gx-tools .gx-h{font-size:24px}
.gx-foot{display:-webkit-flex;display:flex;-webkit-justify-content:center;justify-content:center;margin-top:10px}
/* Micro-interactions (pointeur fin : survol ; tactile : appui) */
@media (hover:hover){.gx-tile:hover{-webkit-transform:translateY(-2px) scale(1.012);transform:translateY(-2px) scale(1.012);box-shadow:0 10px 24px rgba(8,38,87,.32),inset 0 0 0 2px var(--gx-acc)}
  .gx-tile:hover .gx-img img{-webkit-filter:brightness(1.07) saturate(1.05);filter:brightness(1.07) saturate(1.05)}}
.gx-tile:active{-webkit-transform:scale(.985);transform:scale(.985);box-shadow:0 3px 10px rgba(8,38,87,.3),inset 0 0 0 2px var(--gx-acc)}
.gx-tile:focus-visible{outline:3px solid var(--gx-lime);outline-offset:3px}
@media (prefers-reduced-motion:reduce){.gx-tile,.gx-tile .gx-img img{-webkit-transition:none;transition:none}.gx-tile:hover,.gx-tile:active{-webkit-transform:none;transform:none}}
/* Petits téléphones en paysage : deux colonnes dès 560 px */
@media (min-width:560px){.gx-grid{grid-template-columns:1fr 1fr}.gx-eps{grid-column:1/-1}.gx-tools{grid-column:1/-1}}
/* Tablette et ordinateur : En EPS en grand à gauche, les deux autres à droite */
@media (min-width:760px){.gx-grid{grid-template-columns:1.35fr 1fr;grid-template-rows:auto auto}
  .gx-eps{grid-column:1;grid-row:1/3;min-height:424px}.gx-perso{grid-column:2;grid-row:1}.gx-tools{grid-column:2;grid-row:2}
  .gx-h{font-size:30px}.gx-eps .gx-h{font-size:40px}.gx-tools .gx-h{font-size:24px}
  .gx-perso,.gx-tools{min-height:212px}}
@media (min-width:1200px){.gx-eps{min-height:430px}}
/* Contraste renforcé (réglage existant) */
body.hc .gx-hero,body.hc .gx-tile{box-shadow:inset 0 0 0 3px #FFC400}body.hc .gx-hero-img,body.hc .gx-img{display:none}
body.hc .gx-cap{position:relative;background:#000}body.hc .gx-tile{min-height:0;background:#000}
"""
sub("""/* 8.5.2 · illustrations des écrans enseignant */""", CSS + """/* 8.5.2 · illustrations des écrans enseignant */""")
# Grid fallback iOS 12 : Safari 12 gère grid ; repli flex pour très vieux moteurs non nécessaire.

# ---------- Auteurs ----------
sub("""<div id="signature" title="Emilie BIDAULT · Romain CHAUVIRE · Quentin DELISLE">E. <b>BIDAULT</b> · R. <b>CHAUVIRE</b> · Q. <b>DELISLE</b></div>""",
    """<div id="signature" title="Emilie BIDAULT et Quentin DELISLE">Emilie <b>BIDAULT</b> · Quentin <b>DELISLE</b></div>""")
sub("""<h3>Auteurs</h3><p>Emilie BIDAULT · Romain CHAUVIRE · Quentin DELISLE</p>""",
    """<h3>Auteurs</h3><p>Emilie BIDAULT et Quentin DELISLE</p><p class="hint">Version d'origine du module Demi-fond : Romain CHAUVIRE.</p>""")
sub("""doc.text("Emilie BIDAULT, Romain CHAUVIRE et Quentin DELISLE · N'EPS numérique",""", """doc.text("Emilie BIDAULT et Quentin DELISLE · N'EPS numérique",""")
sub("""/Author (Emilie BIDAULT, Romain CHAUVIRE et Quentin DELISLE)""", """/Author (Emilie BIDAULT et Quentin DELISLE)""")
sub("""Auteurs : Emilie BIDAULT et Quentin DELISLE · Demi-fond : Romain CHAUVIRE.""", """Auteurs : Emilie BIDAULT et Quentin DELISLE.""")
open(p, "w", encoding="utf-8").write(s); print("ok")
