# Rapport de tests · 8.8.3-alpha (11 décembre 2026)

Chrome (Playwright), données fictives. Pas de test sur un appareil réel.

- `t124.py` :
  - Tableau des élèves : colonnes « Présence » puis « Court » ; « ✓ Tous présents » remet présents un élève absent et un élève inapte (0 restant).
  - Attendu : tête de colonne pré-renseignée « 85 » (séries à 85 %), cases « 85 % » ; « 85 » saisi en tête → attendu de la classe {85, 85} ; « 🔍 Détailler » → 20 saisies pour 20 élèves ; 90 pour un élève → « 90 % (élève) » en vue simple ; tête vidée → retour aux % des séries.
  - Évaluation : classe en auto-évaluation, un élève en observation (« propre à l'élève ») ; remis sur le réglage de la classe → plus aucune exception.
  - Carnet de l'élève (enseignant) : l'aperçu est le dernier bloc de la page ; leçon « Échauffement · Test VMA demi-Cooper · Course 1 · Gare aux loups » ; série 1 « 3 min · à 85 % de VMA 🎯 attendu 11-12 » pour un attendu de 80-90 % ; « Comment se déroule le test ? » ; échauffement détaillé ; aucune saisie active dans l'aperçu ; changement d'élève ; aucune donnée de carnet écrite par l'aperçu.
  - Réglages depuis le carnet : tests VMA masqués, échauffement masqué puis rétabli, échauffement « au choix » puis « imposé ».
  - Tablette élève après QR de séance : même leçon, mêmes séries et attendus, test et échauffement ; grille d'évaluation selon l'élève (auto pour l'un, les deux pour l'autre : « Je m'évalue » et « J'évalue un camarade »).
  - 0 erreur JS.
- Anglais (`fr124.py`) : carnet élève en anglais, plus aucun texte français à part les prénoms (leçon, séries, tests VMA, jeux, « target »).
- `t121c.py` et `t122c.py` : `t121` et `t122` avec le détail par élève ouvert (les saisies d'attendu sont maintenant dans « 🔍 Détailler ») : résultats identiques à la 8.8.2, 0 erreur JS.
- Non-régression : `smoke.py` 80 écrans × 4 formats, 0 problème, textes trop petits 322 (323 en 8.8.2) ; `t84c.py`, `t90b` à `t96c`, `t104`, `t108`, `t110`, `t112`, `t113`, `t116`, `t120`, `t123` : 0 erreur JS ; `enover.py` : aucun débordement.
- Écarts déjà présents en 8.8.2, sans lien avec cette version : `t96c` signale la fiche du cycle en PDF (« seule la page 1 visible », limite du navigateur sans écran) ; `t118` attend l'ancienne disposition de l'écran Contrats (avant 8.8.1).
- `t883sw.py` : mise à jour 8.6.0 → 8.8.3, cache unique v883a, données conservées, hors connexion OK.
