# Rapport de tests · 8.8.4-alpha (11 décembre 2026)

Chrome (Playwright), données fictives. Pas de test sur un appareil réel.

- `t130.py` :
  - Classes & élèves : la console est le premier bloc de la page ; cinq options avec leur rappel (ex. « 4 équipe(s) : Rouge, Bleu, Vert, Jaune », « Course 1 : 85 % (séries) »), l'attendu marqué « obligatoire ».
  - Désactiver Groupes, Projet et Informations : les colonnes F / G, Équipe, Projet, Naissance, Âge, FC disparaissent, ainsi que les groupes sous le tableau ; les réactiver les fait revenir.
  - Évaluation : activée → colonne 📝 Évaluation, grille « auto » ; un élève en observation ; désactivée → colonne masquée, réglage gardé ; réactivée → même réglage (auto pour la classe, observation pour l'élève).
  - Accueil › 👥 Élèves : cinq options avec leurs réglages détaillés ; Filles / garçons décoché → colonne absente du tableau ; attendu 88 % pour la classe saisi dans le cockpit → repris dans le tableau ; changement de course ; contrat imposé puis choisi.
  - Accueil › 📓 Carnet de l'élève : dix options, aperçu présent ; fréquence cardiaque désactivée → absente de l'aperçu ; ressentis désactivés puis réactivés → mêmes grilles ; changement d'élève dans l'aperçu ; carnet non proposé → options grisées, aperçu remplacé par un message.
  - 0 erreur JS.
- `t130m.py` : onglets de l'accueil et console sans débordement à 390 et 768 px de large.
- `t124c.py` (t124 avec l'évaluation activée depuis la console, puisqu'elle est masquée tant qu'aucune grille n'est demandée) : résultats identiques à la 8.8.3, 0 erreur JS.
- Non-régression : `smoke.py` 80 écrans × 4 formats, 0 problème, textes trop petits 322 ; `t84c`, `t90b` à `t96c`, `t104`, `t108`, `t110`, `t112`, `t113`, `t116`, `t120`, `t121c`, `t122c`, `t123` : 0 erreur JS ; `enover.py` : aucun débordement.
- `t884sw.py` : mise à jour 8.6.0 → 8.8.4, cache unique v884a, données conservées, hors connexion OK.
