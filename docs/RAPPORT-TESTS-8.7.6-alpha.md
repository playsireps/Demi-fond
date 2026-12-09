# Rapport de tests · 8.7.6-alpha (9 décembre 2026)

Chrome (Playwright) avec une **simulation iOS 12** : sans createImageBitmap, sans BarcodeDetector, sans DecompressionStream, sans File.text(), sans la bibliothèque ZXing (seul le lecteur JavaScript de secours reste). Pas de test sur un vrai iPad.

- `t119.py` : QR de séance compressé en 7 parties, photographié dans des images 3264 × 2448 floues → les 7 photos sont lues, la séance est reçue (avant la correction : 0 photo lue, même sans simulation).
- CSV Windows-1252 (« Zoé Dupré », séparateur « ; », VMA « 12,5 ») : classe créée, accents justes.
- `t119d.py` : fichier de séance .json importé sans File.text().
- Non-régression : `smoke.py` 80 écrans × 4 formats, 0 problème ; `t84c.py` identique (dont l'aller-retour des QR en mode photo et la restauration d'une sauvegarde) ; `t90` à `t96`, `t104`, `t108`, `t110`, `t112`, `t113`, `t116` : 0 erreur JS ; `enover.py` : aucun débordement.
- `t876sw.py` : mise à jour 8.6.0 → 8.7.6, cache unique v876a, données conservées, hors connexion OK.
