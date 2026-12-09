# Rapport de tests · 8.7.1-alpha (9 décembre 2026)

Chrome (Playwright), données fictives, vrais clics. Pas de test sur un iPad réel (voir VAL-01).

## Nouveautés (`t112.py`)
- À propos : plus de mention de l'ancien crédit.
- Retour : « ← ⌂ Accueil » sur Courses & séries, Jeux, Observation, Paramètres › Données, VAL-01 et calculateurs ; il mène à l'accueil.
- Réussite d'une série : courses au temps seules → réglage plots / % ; avec une course sur distance → deux onglets ; onglet distance → seuils en % du temps (un seul champ « tolOk » dans la page), valeur enregistrée ; bloc visible sans points de contrat.
- Séquence : « ⚙ Créer ou régler » (échauffement) ouvre l'écran avec le bandeau ; un nouvel échauffement créé est ajouté à la séance 1 au retour. Validation impossible sans pilier ; séance validée ; « Ouvrir dans la Leçon du jour » (avec confirmation) → Leçon du jour, séance datée d'aujourd'hui, bouton « 📲 Partager la séance ✓ ». Modifier un pilier annule la validation. L'échauffement imposé rejoint les contenus de la séance partagée.
- QR de séance : soucoupes désactivées → reçues désactivées (défaut de la 8.7.0 corrigé), réussite en % reçue, grille « auto + co » reçue ; la grille élève n'affiche que le pilier de la séance (1 sur 5).

## Non-régression
- `smoke.py` : 80 écrans × 4 formats, 0 problème, 0 erreur JS, mêmes compteurs d'accessibilité qu'en 8.7.0.
- `t84c.py` : identique, sauf deux différences attendues : le QR de séance passe de 9 à 10 parties en mode texte (réglage des soucoupes de nouveau transmis à part ; mode photo inchangé : 6) et le retour des jeux est « ← ⌂ Accueil ».
- `t90`, `t91`, `t92c`, `t94`, `t96c` : 0 erreur JS ; `t93c` adapté au bouton « ⚙ Créer ou régler ».
- `t104`, `t108`, `t110`, `crawlEn.py`, `enover.py` : 0 erreur JS ; aucune action perdue (`acts87.py` : 154 actions atteintes).
- `t871sw.py` : mise à jour 8.6.0 → 8.7.1, cache unique v871a, données conservées, hors connexion OK.
- Syntaxe : scripts compilés, aucun `?.`, `??` ni spread d'objet ajouté.
