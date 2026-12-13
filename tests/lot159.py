# 8.12.1 · l'ancien lien « pilotage » (suivi individualisé) mène aux attentes de l'enseignant
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''    if (ui.sub === "pilotage") {
        ui.ctPilOn = true;
        ui.sub = "projEl";
    }''','''    if (ui.sub === "pilotage") {
        ui.ctPilOn = true;
        ui.sub = "contrats";
    }''')
open(p,'w',encoding='utf-8').write(s); print('ok')
