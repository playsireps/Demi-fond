import json, csv, re
rows=json.load(open('/home/claude/ux/rows.json'))
U1,U2,U3,U4,U5,U6="Mes élèves","Je prépare","Les contrats","J'anime","J'évalue","Je partage"
CK,RES,PAR,NAV,GEN="Cockpit · Ma leçon du jour","Ressources transversales","Paramètres","Navigation","Composant commun"
EL,PE="Espace élève (inchangé)","Espace élève · Mon entraînement (inchangé, privé)"
# règles : (motif sur nom de fonction, emplacement actuel, univers cible, sous-rubrique, raccourcis, risque)
R=[
 (r'^(renderEleves|classesPanel|classPicker|csvModal|stuSortBar)$',"Élèves et projets › Classes & élèves",U1,"Classes et élèves","Cockpit Avant (présences)","Faible : écran déplacé, logique inchangée"),
 (r'^(groupFormHtml|renderEquipe|teamChip|teamPickerHtml|renderPelotons|partPanel|partChip)$',"Élèves et projets / Leçon du jour",U1,"Organisation (équipes, groupes, binômes)","Cockpit Avant, J'anime","Moyen : équipes utilisées par le QR et les jeux"),
 (r'^(toggleForme|formePanel)$',"Leçon du jour / Contrats",U3,"Projets élèves (forme du jour)","Fiche élève","Faible"),
 (r'^(renderCarnetCfg)$',"Élèves et projets › Carnet de l'élève",U1,"Profil sportif › Carnet de l'élève","Je partage","Moyen : réglage transmis par QR de séance"),
 (r'^(renderVma|projPanel|contratsDistHtml|renderPjProf)$',"Élèves et projets › Contrats / Projet de l'élève",U3,"Attendus et projets","Cockpit Avant, Fiche élève","Élevé : cœur de PED-01, contrats lus par course, QR et points"),
 (r'^(renderProg|showCahier)$',"Contexte d'enseignement › Séquence",U2,"Séquences et cycles","Cockpit Après (préparer la suivante)","Moyen : séquence liée aux courses et aux piliers"),
 (r'^(renderCycle)$',"Piliers & maîtrise › Paramétrage du cycle",U5,"Compétences (paramétrage du cycle)","Je prépare › Séquences","Moyen"),
 (r'^(renderSeance|setPeriods|coursesDistHtml|courseModelsPanel|courseTypeSeg|courseOptsHtml|depPanelHtml|openStartOrder|arOptsHtml|arrQuickHtml|courseBar)$',"Contexte d'enseignement › Courses & séries",U2,"Paramétrage des courses","Cockpit Avant, J'anime","Élevé : paramètres lus par le chrono, l'archive et les QR (R01)"),
 (r'^(matosHtml|balBtns|soucBtn|trackSvg|dockTrackHtml|railSvg|renderRail)$',"Contexte d'enseignement › Piste & plots",U2,"Configuration matérielle","J'anime (piste)","Moyen : distance entre plots utilisée par tous les calculs"),
 (r'^(voicePickerHtml|legSndModal)$',"Contexte d'enseignement › Signaux sonores",U2,"Paramétrage des courses › Signaux","J'anime","Faible"),
 (r'^(rulesBar|bacSettingsHtml|bacPanel|bacAflEdit|flagBtns)$',"Contexte d'enseignement › Barème & pénalités",U5,"Barèmes et pénalités","Je prépare, J'anime (pénalités en course)","Moyen : barème utilisé par les bilans et les jeux"),
 (r'^(gameModelBar|gameModelsPanel|gameTplPanel|kBiblio|kLecons|kEditor|kEcEditor|lgLecons|lgEditor|lgCartes|lgParams|lgPlots)$',"Jeux / Courses & séries (modèles de jeux)",U2,"Bibliothèque pédagogique","J'anime","Moyen : modèles de jeux convertis en courses (syncGameCourses)"),
 (r'^(renderFrac|renderLoups|renderKart|kJouer|kBilan|kDrawModal|lgAnimer|lgVoteHtml|lgCardHtml|lgGGard|lgGInd|lgGLevels|lgGSynth|lgGrilles)$',"Jeux",U4,"Jeux sportifs","Je prépare › Bibliothèque","Faible : écrans de jeu inchangés"),
 (r'^(renderCourse|renderCourseDist|addPlot|plotBtn|lapBtn|tileHtml|tileDist|runPickerHtml|startBoardHtml|startCountdown|manualStartBar|animerCheck|animerSync|animerTools|cntModal|layModal|passCard|passStrip|teamBoardHtml|evalTrigger|evalPendBtn|pjAfter|renderDock_)$',"Leçon du jour",U4,"Leçon du jour (chrono, saisie)","Navigation permanente « Chrono », Cockpit Pendant","Très élevé : chrono, saisie et annulation ; aucune latence ajoutée tolérée"),
 (r'^(obsPlanHtml)$',"Piliers › Auto & co-évaluation (qui observe qui)",U4,"Observation et coaching","J'évalue","Moyen"),
 (r'^(renderTests|testGuide|testWhoHtml|legerConsignes)$',"Tests VMA",U4,"Tests VMA","Mes élèves › Profil (VMA)","Moyen : écrit la VMA des élèves"),
 (r'^(renderPosition|renderAutoEval|renderCompare|renderSuivi|renderEvalSaisie|renderEvalGrille|renderEvalFiches)$',"Piliers & maîtrise",U5,"Compétences et évaluation","Fiche élève › Compétences","Moyen : grilles transmises par QR"),
 (r'^(renderSynthese|renderSyntheseAll|renderSyntheseDist|renderHistorique)$',"Résultats et bilans",U5,"Résultats et historique","Navigation permanente « Bilans », Cockpit Après","Élevé : bilans multi-courses (R01)"),
 (r'^(renderExport)$',"Résultats et bilans › Fiches PDF, export & code",U6,"Fiches PDF et exports pédagogiques","J'évalue","Moyen : séparer les sauvegardes techniques (→ Paramètres)"),
 (r'^(renderEchange|qrPhotoBar)$',"Tablettes élèves",U6,"QR de séance et récupération","Cockpit Avant / Après","Élevé : format des paquets QR à préserver"),
 (r'^(renderCartesProf)$',"Outils pour les élèves › Cartes de compétences",U6,"Outils élèves › Cartes","J'évalue › Compétences","Faible"),
 (r'^(renderTCalc|renderTTime|renderTRpe|renderTCards|renderTQuiz|renderTQuizList|renderTBd|renderTBdList|renderTSw|tbTransfer)$',"Boîte à outils (commune élève / enseignant)",RES,"Calculateurs, temps, RPE, ressources","Contrats, Courses, Fiche élève","Faible : un seul calculateur à conserver"),
 (r'^(renderMenu|renderTop|backBtn|renderHome|renderRole|xtHTML|rowHtml)$',"Menu enseignant / barre du haut",NAV,"Navigation","—","Moyen : la navigation ne doit jamais interrompre un chrono"),
 (r'^(showAbout|showInstall|installUpdate|showUpdBar|showUpdate)$',"Aide et À propos / mise à jour",PAR,"Application, Aide, À propos (crédits)","—","Faible : crédits R. CHAUVIRE à préserver"),
 (r'^(confirmBox|promptBox|modal|showTextModal|\?)$',"Fenêtres génériques",GEN,"Composant commun","—","Faible"),
 (r'^(renderEps|renderPjEleve|pjAsk|pjBtn|renderEvalEleve|renderObserve|renderSend|renderHomeEleve|renderCarnet$|renderOutilsEl|epsWho|qChips|cn)',"Espace élève",EL,"—","—","Hors périmètre enseignant"),
 (r'^(renderP[A-Z]|pEndView|pTick|pc[A-Z]|renderPersoHub)',"Espace élève › Mon entraînement",PE,"—","—","Hors périmètre ; aucune donnée transmise"),
]
TECH=re.compile(r'sauvegard|restaur|backup|réinitialis|effacer tout|code enseignant|verrou|contraste|◐|installer',re.I)
out=[]; unk=[]
for r in rows:
    f=r['fonctions_affichage'].split(', ')[0]
    hit=None
    for pat,cur,u,sub,sc,risk in R:
        if re.search(pat,f): hit=(cur,u,sub,sc,risk); break
    if not hit: unk.append((r['action'],f)); hit=("à vérifier","à vérifier","","","à vérifier")
    cur,u,sub,sc,risk=hit
    if u not in (EL,PE) and not f.startswith(('lg','k')) and TECH.search(r['libelle']+' '+r['action']): u,sub,risk=PAR,"Sécurité / Données et sauvegardes / Affichage","Moyen : fonction technique, ne doit plus être au niveau pédagogique"
    OV={'setPin':(PAR,'Sécurité (code enseignant)','—'),'lockProf':(PAR,'Sécurité (verrouillage)','Barre du haut'),'hcToggle':(PAR,'Affichage et accessibilité (contraste)','Barre du haut, Mode Terrain'),
        'shareOut':(PAR,'Données et sauvegardes (partage avec un collègue)','Je partage'),'exportJson':(PAR,'Données et sauvegardes','Je partage')}
    if r['action'] in OV: u,sub,sc=OV[r['action']]; risk="Moyen : fonction technique déplacée hors du niveau pédagogique"
    out.append({'type':'action','nom':r['action'],'libelle_actuel':r['libelle'],'emplacement_actuel':cur,'ecrans_observes':r['ecrans_enseignant'],
      'fonction_affichage':r['fonctions_affichage'],'donnees_utilisees':r['donnees'],'nouvel_emplacement':u+(' › '+sub if sub and sub!='—' else ''),'raccourcis_contextuels':sc,'risques_deplacement':risk,'vu_en_exploration':r['vu_en_exploration']})
json.dump(out,open('/home/claude/ux/classified.json','w'),ensure_ascii=False)
import collections
print(collections.Counter(o['nouvel_emplacement'].split(' › ')[0] for o in out))
print('non classés:',unk)
