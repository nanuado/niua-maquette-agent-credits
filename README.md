# Niua Maquette Agent — glossy, images centrées, crédits protégés

Repo original du 15 décembre 2026 (Pacific/Tahiti), créé pour Niua Web Agency.
Plus performant par la méthode, pas par les promesses : vraies images d'abord,
image travaillée avant le site, contrôle automatique avant publication, et
délégation aux workflows/autres IA pour protéger les crédits du coordinateur.

## Méthode Fare Manino glossy (structure originale, aucun contenu copié)
1. Scraper d'abord vraies images + vrai logo de l'entreprise exacte
   (Facebook, Instagram, TikTok, Google Maps, Airbnb, Booking, site officiel).
2. Travailler l'image d'abord (Gemini 4K adapté si accessible sans dépassement,
   retouche signalée ; sinon amélioration locale honnête), recadrage centré sujet.
3. Site : en-tête compact nav complète, héros plein écran net centré, titre entier,
   boutons normaux, galerie centrée/alignée grille régulière sans vide,
   logo entier `object-fit:contain`, pied de page avec boutons, sticky sans chevauchement.
4. Images uniques sans doublon/recadrage gonflé, héros non répété en galerie.
5. Capture mobile 360-390 px + scanner + vote 10 agents >= 6/10 avant envoi/publication.
6. Agent quotidien sites économe : échantillon tournant, rapport fait/bloqué/tendance,
   recherches déléguées aux autres IA en rotation, arrêt avant quota.

## Contrôle automatique
```bash
python3 scripts/check_maquette.py chemin/maquette.html
python3 -m unittest discover -s tests
```
Vérifie : aucun `backdrop-filter: blur`, alt sur les images, sources d'images
uniques, viewport mobile, titre présent. Code Python bibliothèque standard.

## Garde-fous
Aucun secret, aucun paiement sans montant exact approuvé, aucun faux avis/prix,
affiliation déclarée, anti-bannissement (espacé, sans doublon, arrêt dès limite).
Sites clients : modification seulement sur demande e-mail exacte du propriétaire.

Licence : MIT (voir LICENSE). Contenu original, aucun code tiers copié.

## Consignes et compétences
Voir `INVENTAIRE-SKILLS.md` : toutes les compétences, ce qu'il y a dans chaque skill, règle 1 skill/jour + 1 plugin/jour + 1 repo/jour originaux testés. Plugin du jour : `plugins/check-maquette-niua/`.
