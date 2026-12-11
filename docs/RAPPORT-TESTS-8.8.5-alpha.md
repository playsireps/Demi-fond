# Rapport de tests · 8.8.5-alpha (11 décembre 2026)

Chrome (Playwright), données fictives. Pas de test sur un appareil réel.

- `t132.py` (leçon du jour : Course 1 et Course 3) :
  - Classes & élèves : la console vient après le bloc des classes ; quatre options (Informations, Groupes & équipes, Auto-évaluation et observation, Projet), sans les attendus.
  - En-tête Attendu : « C1 = 85 », « C3 = 98 » ; 90 saisi pour C3 → attendu de la classe enregistré sur la Course 3, Course 1 inchangée et toujours active ; cases « C1 85 % / C3 90 % ».
  - Détailler : 40 saisies pour 20 élèves × 2 courses ; 95 pour un élève en C3 → enregistré sur la Course 3 seulement, case « C3 95 % ».
  - Projet : 88 saisi dans le tableau → 88 dans la Leçon du jour (attendu 85 % à côté) ; 92 saisi dans la Leçon du jour → 92 dans le tableau (92 pour les 3 séries).
  - Je prépare : Séquence, Courses & séries, Contrats. Séquence : Piste & plots replié en tête avec le rappel « piste de 200 m · plots tous les 50 m… » ; ouvert, espacement passé à 25 m → l'écran reste sur la Séquence et le rappel suit ; « 🏟 Régler » de l'accueil ouvre la Séquence avec la piste dépliée.
  - Bilans › Toutes les courses : colonnes Élève, VMA, Course 1 à 3, Estimation, Carnet, Grilles ; ligne de l'élève « attendu 85 % · projet 92 % · réalisé 83 % », carnet « balise 0/1 · effort 4-5 · Moyen · bilan ✓ », auto-évaluation 2 · 3 · 4.
  - 0 erreur JS.
- `t122d.py` (t122 avec les attendus par course) : « C1 85 (série) · C3 98 (série) », conversions du projet inchangées, 0 erreur JS. `t130c.py` (t130 sans la tuile Attendus) : 0 erreur JS.
- Non-régression : `smoke.py` 80 écrans × 4 formats, 0 problème ; `t84c`, `t90b` à `t96c`, `t104`, `t108`, `t110`, `t112`, `t113`, `t116`, `t120`, `t121c`, `t123`, `t124c` : 0 erreur JS ; `enover.py` : aucun débordement. Le smoke compte deux fois le schéma de la piste (l'ancien écran Piste mène maintenant à la Séquence) : identifiant `trkAr` en double et 6 petites étiquettes de plus, sans changement réel.
- `t885sw.py` : mise à jour 8.6.0 → 8.8.5, cache unique v885a, données conservées, hors connexion OK.
