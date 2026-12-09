# Rapport pédagogique · 8.1.0-alpha

L'incrément A ne modifie **aucun contenu ni calcul pédagogique**. Il réorganise l'accès aux fonctions autour de l'activité de l'enseignant : préparer, animer, évaluer, partager.

## Ce que l'enseignant voit désormais d'un coup d'œil

Ces informations sont lues dans les données réelles de la tablette :

- présences ;
- VMA manquantes ;
- séance du jour dans la séquence, avec ses piliers et sa note comme objectif ;
- courses programmées ;
- contrats renseignés (mode choisi) ou imposés ;
- courses avec résultats ;
- piliers positionnés le jour même ;
- enregistrement dans l'historique.

## Ce qui reste à construire

Ces chantiers attendent votre accord et leur rattachement à la feuille de route R :

- **Attendu, projet et contrat validé distincts**, avec hiérarchie et fourchettes, et les 3 écarts (PED-01).
- **Temps de passage horodatés** pour chaque plot et chaque tour (PED-02), puis la **régularité** : cas A, B et C du prompt (PED-03).
- **Fiche individuelle** (PED-05), **ressentis RPE et retours** dans les échanges QR (PED-06).

Aucun indicateur pédagogique fictif n'est affiché. Les lignes du cockpit qui dépendent de ces chantiers n'apparaissent pas encore.

## 8.2.0-alpha · PED-01 contrats

Les quatre moments du contrat sont désormais distincts et comparables :

- **ce que l'enseignant attend** : attendu, individualisable, valeur ou fourchette, avec un objectif ;
- **ce que l'élève prévoit** : projet ;
- **ce qui est convenu** : contrat validé ou ajustement proposé ;
- **ce qui est réalisé**.

### Choix pédagogiques appliqués

- **Aucune note ni niveau de maîtrise automatique.** L'analyse décrit les écarts (« Projet maîtrisé, différent de l'attendu », « Projet peut-être mal calibré »…).
- **Un projet différent de l'attendu n'est pas un échec**, ni côté enseignant, ni côté élève.
- **Rien n'est modifié en silence** : une proposition d'ajustement ne change pas le projet ; son application demande une confirmation et garde le projet initial.
- **Pas de seuil universel** : la tolérance est réglée par l'enseignant.
- **Confidentialité** : l'élève voit uniquement ce qui le concerne.

### Limites assumées

- Attendus en % de VMA seulement. La stratégie et la régularité sont exprimées en texte libre pour l'instant.
- La régularité attend les temps de passage (PED-02).

## 8.3.0-alpha · PED-02 temps de passage

L'application ne mesure plus seulement combien l'élève a couru, mais **comment il a couru**. Chaque passage est horodaté sans effort supplémentaire pour l'enseignant.

- **Stratégies de course** : le cas des élèves A, B et C (même performance de 600 m en 210 s, allures régulière, décroissante et croissante) est distingué dès la saisie (mode Expert) et après la course.
- **Écarts au projet et à l'attendu** : passage par passage, en secondes. Ils relient le chronométrage aux contrats (PED-01).
- **Fiabilité** : un temps douteux n'est jamais reconstitué. L'imprécision du chronométrage manuel est rappelée, et les vitesses sont présentées comme des moyennes de segment.

### Prochaine étape (PED-03)

- Indicateurs de régularité : temps moyen, écart-type, coefficient de variation, part des segments dans la cible, évolution début / fin.
- Graphiques d'allure : attendue, choisie, réalisée, avec des références qui suivent une stratégie évolutive.

## 8.4.0-alpha · PED-03 régularité et stratégies

La **manière de courir** devient lisible et comparable à ce qui était attendu et prévu.

- **Indicateurs de régularité** : temps moyen, amplitude, écart-type, coefficient de variation, évolution début / fin. Ils sont calculés uniquement sur des segments mesurés, et sur des allures normalisées quand les distances diffèrent.
- **Stratégie observée**, nommée en mots simples, comparée à une **stratégie attendue** facultative. Une accélération progressive n'est pas un défaut si elle était attendue : l'application l'indique comme conforme.
- **Graphique d'allure** : attendu, projet et réalisé sur un même repère. Les références suivent la stratégie attendue au lieu de rester horizontales.
- **Aucun seuil universel** : les seuils de stabilité et de régularité sont réglés par l'enseignant ; aucune note n'est produite.
