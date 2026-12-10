# Rapport de tests · 8.8.0-alpha (10 décembre 2026)

Chrome (Playwright), données fictives. Pas de test sur un appareil réel.

## Réglages par classe (`t120.py`)
- Classe A : plots tous les 50 m, piste 200 m, séance 1 « Séquence A ». Nouvelle classe B : reprend 50 m avec une séquence vierge (8 séances sans titre).
- B réglée à 40 m, piste 300 m, « Séquence B » → A inchangée (50 m, 200 m, « Séquence A ») ; après rechargement, chaque classe garde les siens ; la sauvegarde n'a plus de réglages communs.
- « Reprendre les réglages d'une autre classe » : A copiée dans B (objets séparés).
- Anciennes données (réglages communs, plots à 33 m) : les deux classes reçoivent 33 m.
- Tablette élève : la classe reçue prend les réglages du QR (45 m), l'ancienne classe garde les siens (50 m).

## Passage de balise
- Course 3 × 3 min → balise : 9 séries de 1 min, sans récupération ; signal 30 s → 18 séries de 30 s ; durée 10 min → 10 séries ; retour en durée fixe → 3 × 3 min, récupération 60 s.
- Tuiles : 20 tuiles de balise, aucun compteur de plots, aucun bouton tour / plot / soucoupe ; ⏩ et ⏪ et pénalités présents ; « ⏩ » → 1.
- Pénalités : 60 boutons (20 élèves × 3) aussi sur la course sur distance ; plus de case « Pénalités » dans la course.

## Non-régression
- `smoke.py` : 80 écrans × 4 formats, 0 problème, 0 erreur JS.
- `t84c.py` : identique (seule la date du fichier exporté change).
- `t90` à `t96`, `t104` (aucun doublon), `t108`, `t110`, `t112`, `t113`, `t116`, `t119` (photos de QR et CSV en simulation iOS 12) : 0 erreur JS ; `enover.py` : aucun débordement.
- `t880sw.py` : mise à jour 8.6.0 → 8.8.0, cache unique v880a, classe et carnet conservés, hors connexion OK.
