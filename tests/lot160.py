# 8.13.0 · mise en page générale : onglets espacés (marges, sans « gap » flex inconnu d'iOS 12),
# version et auteurs seulement sur l'accueil, pas de zoom, fond de fenêtre plein écran
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">','<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">')
sub('''const VP_FREE = "width=device-width, initial-scale=1, viewport-fit=cover";
function zoomLock(on) {
    const m = document.querySelector('meta[name="viewport"]');
    if (!m)
        return;
    const want = on ? VP_FREE + ", maximum-scale=1, user-scalable=no" : VP_FREE;''','''const VP_FREE = "width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover";
function zoomLock(on) {
    const m = document.querySelector('meta[name="viewport"]');
    if (!m)
        return;
    const want = VP_FREE;''')
sub('''document.addEventListener("gesturestart", e => { if (ui.animer)
    e.preventDefault(); });
document.addEventListener("touchmove", e => { if (ui.animer && e.touches && e.touches.length > 1)
    e.preventDefault(); }, { passive: false });
(function () { let last = 0; document.addEventListener("touchend", e => { if (!ui.animer)
    return; const n = Date.now();''','''/* Pas de zoom ni de dézoom, quel que soit l'écran */
document.addEventListener("gesturestart", e => { e.preventDefault(); });
document.addEventListener("gesturechange", e => { e.preventDefault(); });
document.addEventListener("touchmove", e => { if (e.touches && e.touches.length > 1)
    e.preventDefault(); }, { passive: false });
(function () { let last = 0; document.addEventListener("touchend", e => { const n = Date.now();''')
sub('''    document.body.classList.toggle("v-course", ui.view === "course");''','''    document.body.classList.toggle("v-course", ui.view === "course");
    document.body.classList.toggle("v-home", ui.view === "home");''')
sub('''#profNav{flex-basis:100%;display:flex;gap:6px;margin-top:2px}''','''#profNav{flex-basis:100%;display:flex;gap:0;margin-top:2px}#profNav .pn{margin:0 4px}#profNav .pn:first-child{margin-left:0}#profNav .pn:last-child{margin-right:0}''')
sub('''button{cursor:pointer;touch-action:manipulation}''','''html,body{touch-action:manipulation;-ms-touch-action:manipulation}button{cursor:pointer;touch-action:manipulation}''')
sub('''html,body{touch-action''','''body:not(.v-home) #signature,body:not(.v-home) #app-version{display:none!important}
html,body{touch-action''')
open(p,'w',encoding='utf-8').write(s); print('ok')
