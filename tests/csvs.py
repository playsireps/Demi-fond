import json, csv, re, html, bisect
s=open('/home/claude/src/work83/index.html',encoding='utf-8').read()
d=json.load(open('/home/claude/ux/crawl.json')); acts=json.load(open('/home/claude/ux/classified.json'))
U1,U2,U3,U4,U5,U6="Mes élèves","Je prépare","Les contrats","J'anime","J'évalue","Je partage"
# --- écrans : matrice de reclassement
SCR={
 "menu":("Menu enseignant (cartes)","Accueil enseignant","Navigation","Remplacé par le cockpit « Ma leçon du jour » + 6 univers","Moyen"),
 "prep/eleves":("Élèves et projets › Classes & élèves","prep / eleves",U1,"Classes et élèves","Faible"),
 "prep/piste":("Contexte d'enseignement › Piste & plots","prep / piste",U2,"Configuration matérielle","Moyen"),
 "prep/courses":("Contexte d'enseignement › Courses & séries","prep / courses",U2,"Paramétrage des courses (+ modèles de jeux → Bibliothèque)","Élevé"),
 "prep/points":("Contexte d'enseignement › Barème & pénalités","prep / points",U5,"Barèmes et pénalités (raccourci depuis Je prépare)","Moyen"),
 "prep/sons":("Contexte d'enseignement › Signaux sonores","prep / sons",U2,"Paramétrage des courses › Signaux sonores","Faible"),
 "prep/cycle":("Piliers & maîtrise › Paramétrage du cycle","prep / cycle",U5,"Compétences › Paramétrage du cycle (raccourci Je prépare › Séquences)","Moyen"),
 "prep/prog":("Contexte d'enseignement › Séquence","prep / prog",U2,"Séquences et cycles","Moyen"),
 "piliers/position":("Piliers & maîtrise › Positionner","piliers / position",U5,"Compétences › Positionnement","Moyen"),
 "piliers/auto":("Piliers & maîtrise › Auto & co-évaluation","piliers / auto",U5,"Compétences › Auto et co-évaluation (plan d'observation → J'anime)","Moyen"),
 "piliers/compare":("Piliers & maîtrise › Élèves / enseignant","piliers / compare",U5,"Compétences › Comparaison élève-enseignant","Faible"),
 "piliers/suivi":("Piliers & maîtrise › Suivi du cycle","piliers / suivi",U5,"Compétences › Suivi du cycle","Faible"),
 "piliers/saisie":("Piliers & maîtrise › Évaluation de fin de cycle","piliers / saisie",U5,"Évaluation finale","Moyen"),
 "evaluation/grille":("(vue « evaluation » redirigée) Grille d'évaluation","piliers / grille",U5,"Évaluation finale › Grille","Faible : doublon d'accès à supprimer, écran conservé"),
 "evaluation/fiches":("(vue « evaluation » redirigée) Fiches de fin de cycle","piliers / fiches",U6,"Fiches PDF (raccourci J'évalue)","Faible : doublon d'accès"),
 "vma/cooper":("Tests VMA › Demi-Cooper","vma / cooper",U4,"Tests VMA (résultats → Mes élèves › Profil)","Moyen"),
 "vma/vameval":("Tests VMA › VAMEVAL","vma / vameval",U4,"Tests VMA","Moyen"),
 "vma/leger":("Tests VMA › Luc Léger","vma / leger",U4,"Tests VMA","Moyen"),
 "vma/gacon":("Tests VMA › Gacon 45/15","vma / gacon",U4,"Tests VMA","Moyen"),
 "projet/contrats":("Élèves et projets › Contrats des élèves","projet / contrats",U3,"Attendus et projets (tableau de pilotage, PED-01)","Élevé"),
 "projet/eleve":("Élèves et projets › Projet de l'élève","projet / eleve",U3,"Projets élèves","Élevé"),
 "projet/calcul":("Outils pour les élèves › Calculateur d'allure","projet / calcul","Ressources transversales","Calculateur d'allure (un seul écran, raccourcis Contrats, Courses, Fiche)","Faible"),
 "projet/table":("Outils pour les élèves › Table % VMA","projet / table","Ressources transversales","Table % VMA","Faible"),
 "exos/frac":("Jeux › Zombie Frac'","exos / frac",U4,"Jeux sportifs (modèles → Je prépare › Bibliothèque)","Faible"),
 "exos/loups":("Jeux › Gare aux loups","exos / loups",U4,"Jeux sportifs","Faible"),
 "exos/aventuriers":("Jeux › Run Express","exos / aventuriers",U4,"Jeux sportifs","Faible"),
 "exos/kart":("Jeux › Kart'Endurance","exos / kart",U4,"Jeux sportifs","Faible"),
 "course":("Leçon du jour (chrono, plots, tours)","course",U4,"Leçon du jour = cible du bouton permanent « Chrono » et de l'onglet Pendant","Très élevé"),
 "echange/qr":("Tablettes élèves › QR de la séance","echange / qr",U6,"QR de séance","Élevé"),
 "echange/recup":("Tablettes élèves › Récupérer les saisies","echange / recup",U6,"Récupération des saisies (raccourci Cockpit Après)","Élevé"),
 "bilans/synthese":("Résultats et bilans › Synthèse de la course","bilans / synthese",U5,"Résultats › Dernière course","Élevé"),
 "bilans/seance":("Résultats et bilans › Toutes les courses","bilans / seance",U5,"Résultats › Bilans multi-courses","Élevé"),
 "bilans/historique":("Résultats et bilans › Historique","bilans / historique",U5,"Résultats › Historique","Moyen"),
 "bilans/export":("Résultats et bilans › Fiches PDF, export & code","bilans / export",U6,"Fiches PDF et exports (sauvegarde, code, partage collègue → Paramètres)","Moyen : écran à scinder"),
 "carnetcfg":("Élèves et projets › Carnet de l'élève","carnetcfg",U1,"Profil sportif › Carnet de l'élève (réglages)","Moyen"),
 "cartesProf":("Outils pour les élèves › Cartes de compétences","cartesProf",U6,"Outils élèves › Cartes (raccourci J'évalue)","Faible"),
}
mrows=[]
for k,(nom,code,u,dest,risk) in SCR.items():
    r=d[k]; a=sorted({b['a'] for b in r['btns'] if b['a']})
    mrows.append({'type':'écran','nom_actuel':nom,'code_vue':code,'actions_visibles':len(a),'boutons_visibles':len(r['btns']),'champs':len(r['inputs']),'listes':len(r['selects']),
      'nouvel_univers':u,'ecran_de_reference':dest,'risque':risk,'statut':'conservé (déplacé)' if u!='Navigation' else 'remplacé (navigation)'})
# modales
funcs=[(m.start(),m.group(1)) for m in re.finditer(r'\bfunction ([A-Za-z0-9_$]+)\s*\(',s)]; st=[f[0] for f in funcs]
def encl(p): i=bisect.bisect_right(st,p)-1; return funcs[i][1]
MODU={'cntModal':U4,'layModal':'Paramètres','animerCheck':U4,'legSndModal':U2,'testGuide':U4,'renderTests':U4,'showCahier':U2,'pjAsk':'Espace élève','evalTrigger':'Espace élève','kDrawModal':U4,'csvModal':U1,'askPin':'Paramètres','pinSetup':'Paramètres','showInstall':'Paramètres','showAbout':'Paramètres','confirmBox':'Commun','promptBox':'Commun','showTextModal':'Commun','showUpdate':'Paramètres'}
modals=[]
for m in re.finditer(r'\bmodal\(',s):
    if s[m.start()-9:m.start()]=='function ': continue
    seg=s[m.end():m.end()+400]; t=re.search(r'<h2[^>]*>(.*?)</h2>',seg)
    title=html.unescape(re.sub(r'\$\{[^}]*\}','…',re.sub(r'<[^>]+>','',t.group(1)))) if t else '(contenu généré : '+re.match(r'\s*([A-Za-z]+)',seg).group(1)+')'
    f=encl(m.start()); u=MODU.get(f) or (U4 if f.startswith(('lg','k','render')) else '?')
    if f in ('pinModal','pinPrompt') or 'code' in title.lower(): u='Paramètres'
    TT=[('Légende',U4),('Luc Léger',U4),('Ajuste ta',"Espace élève"),('🔑','Paramètres'),('Passe la tablette',U4),('Mission',U4),('vote',U4),('révèle',U4),('Égalité',U4),('cible ?',U4),('formePanel',U3),('legerEqHtml',U4),("Plot d'arrêt",U4),('Joker',U4),('Icône',U5),('bacGridHtml',U5),('cnViewHtml',U1)]
    if u=='?':
        for k,v in TT:
            if k in title: u=v; break
    if u=='?' and title=='…': u='Commun'
    modals.append({'type':'modale','nom_actuel':title[:70],'code_vue':f,'actions_visibles':'','boutons_visibles':'','champs':'','listes':'','nouvel_univers':u,'ecran_de_reference':'inchangée (suit son écran parent)','risque':'Faible','statut':'conservée'})
with open('/home/claude/ux/livr/MATRICE-RECLASSEMENT.csv','w',newline='',encoding='utf-8-sig') as fh:
    w=csv.DictWriter(fh,fieldnames=list(mrows[0]),delimiter=';'); w.writeheader(); w.writerows(mrows+modals)
# inventaire
inv=[]
for k,(nom,code,u,dest,risk) in SCR.items():
    r=d[k]; inv.append({'type':'écran','nom':code,'libelle_actuel':nom,'emplacement_actuel':nom.split(' › ')[0],'ecrans_observes':k,'fonction_affichage':'','donnees_utilisees':'','nouvel_emplacement':u+' › '+dest,'raccourcis_contextuels':'','risques_deplacement':risk,'vu_en_exploration':'oui'})
inv+=acts
inv.append({'type':'action (champ fichier)','nom':'restore (input fichier)','libelle_actuel':'📂 Restaurer','emplacement_actuel':"Résultats et bilans › Fiches PDF, export & code",'ecrans_observes':'bilans/export','fonction_affichage':'renderExport','donnees_utilisees':'toutes les données','nouvel_emplacement':'Paramètres › Données et sauvegardes','raccourcis_contextuels':'—','risques_deplacement':'Moyen : fonction technique','vu_en_exploration':'oui'})
for m in modals: inv.append({'type':'modale','nom':m['code_vue'],'libelle_actuel':m['nom_actuel'],'emplacement_actuel':'fenêtre ouverte depuis '+m['code_vue'],'ecrans_observes':'','fonction_affichage':m['code_vue'],'donnees_utilisees':'','nouvel_emplacement':m['nouvel_univers'],'raccourcis_contextuels':'','risques_deplacement':'Faible','vu_en_exploration':'non (statique)'})
with open('/home/claude/ux/livr/INVENTAIRE-EXHAUSTIF-ITEMS.csv','w',newline='',encoding='utf-8-sig') as fh:
    w=csv.DictWriter(fh,fieldnames=list(inv[0]),delimiter=';'); w.writeheader(); w.writerows(inv)
import collections
print(len(mrows),len(modals),len(inv)); print(collections.Counter(m['nouvel_univers'] for m in modals))
print([m['nom_actuel'][:30] for m in modals if m['nouvel_univers']=='?'])
