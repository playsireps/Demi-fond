# 8.14.2 · Accueil enseignant : univers pédagogiques retirés (réglages par « ⚙ Réglages » de la barre du haut)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''    <h3>Univers pédagogiques</h3>
    <div class="uni-grid">${uniCards()}</div>
    ${appQRCard()}
    <div class="btn-row" style="justify-content:center"><button class="btn small" data-action="go" data-view="params">⚙ Réglages</button></div>
  </div>`;''','''    ${appQRCard()}
    <p class="hint" style="text-align:center">Tous les réglages : « ⚙ Réglages » en haut de l'écran.</p>
  </div>`;''')
open(p,'w',encoding='utf-8').write(s); print('ok')
