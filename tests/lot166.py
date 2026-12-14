# 8.13.0 · liens vers les anciens onglets du cockpit : réglages des élèves (Élèves) ; libellés
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''        case "stoCk":
            ui.ckTab = "eleves";
            go("home");
            break;''','''        case "stoCk":
            go("prep", "eleves");
            break;''')
sub('''["prep", "eleves", "👥 Tableau des élèves", "Présences, attendus, projet, évaluation, groupes : console des options"], ["home", "eleves", "🎛 Options du tableau des élèves", "Cockpit : activer les colonnes, réglages détaillés"],''','''["prep", "eleves", "👥 Élèves", "Réglages des élèves en lignes (présences, attendus, options, relecture) et tableau"],''')
sub('''["projet", "contrats", "🎯 Contrats", "Attendus, projets, validation, suivi"]''','''["projet", "contrats", "🎯 Attentes de l'enseignant", "Attendus, forme du jour, suivi individualisé"], ["projet", "projEl", "🗒 Projet de l'élève", "À activer : projet choisi par l'élève, validation"]''')
open(p,'w',encoding='utf-8').write(s); print('ok')
