# Rapport de tests · 8.12.0-alpha (13 décembre 2026)

Données fictives uniquement. Chrome sans interface (Playwright). iPad mini 2 / iOS 12.5.7 non testé sur l'appareil : relecture du code seulement.

| Test | Résultat |
|---|---|
| t152 (tablette et téléphone) : leçon du jour avec deux lignes « Attentes de l'enseignant » (C1 85 % · C2 90 %) et « Projet de l'élève » ; page Attentes sans projet ; page Projet sans attendus ; un seul bouton de retour, nommé ; Attentes → retour → Leçon ; Projet → Élèves → retour → Projet → retour → Leçon ; Chrono « ← Leçon du jour » ; contrat imposé ; Accueil vide l'historique | conforme, 0 erreur |
| t113b, t121d : anciens tests adaptés (validation des projets sur la page Projet de l'élève) | conformes |
| Parcours 82 écrans × 4 formats | 0 problème, 0 erreur JS |
| Autres régressions | 0 erreur |
| Mise à jour du service worker (cache demi-fond-v8120a), hors connexion | conforme |
