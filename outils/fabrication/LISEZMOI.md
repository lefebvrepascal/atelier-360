# Fabrication d'un cours Atelier 360 à partir d'une demande d'enseignant

Ce dossier rassemble la chaîne qui transforme une demande, faite sur la page « Demander un cours 360° », en cours publié dans l'application, rangé avec sa matière et sa classe.
Les cours déjà publiés (Histoire, Éducation musicale, Physique-chimie, Anglais, SVT…) ont tous été faits ainsi ; `exemples/` contient leurs scripts.

## 1. Lire la demande

Les demandes sont dans la base de la page « Demander un cours 360° » (artefact claude.ai), collection `demandes`.
Chaque document contient : `matiere`, `niveau` (6e à 3e), `langue` (fr-FR, en-GB, es-ES, de-DE, it-IT), `duree` (courte ≈ 30 min et 4-5 scènes ; moyenne ≈ 1 h et 7-8 scènes ; longue ≈ 1 h 40 et 10-11 scènes), `prompt`, `objectifs`, `options`, `vigilance`, `echeance`, `statut`, `lien`, `note`.

- Traiter les demandes `statut = "attente"`, la plus ancienne d'abord.
- Passer la demande à `"fabrication"` au début, à `"publie"` avec `lien` à la fin.
- Si la demande est trop vague ou impossible (pas d'image libre, sujet inadapté à l'âge), mettre `"preciser"` et écrire dans `note` ce qu'il faut préciser, en une ou deux phrases.

## 2. Cahier des charges d'un cours

**Contenu**
- Programme officiel du niveau demandé ; faits vérifiés (dates, chiffres, noms) ; vocabulaire adapté à l'âge.
- Chaque scène : un texte d'accueil (≤ 400 caractères), 5 à 12 points d'intérêt.
- Points d'information (titre + texte ≤ 400 caractères + image si possible), lus par la voix.
- Activités dans presque chaque scène : QCM, vrai/faux, remettre dans l'ordre, associer par paires, défi « trouve-le » (cible précise dans la photo 360°). Question ≤ 240, réponse ≤ 90, explication ≤ 300 caractères.
- Dernière scène : bilan avec activités de synthèse et un point « Crédits » (sources et licences).
- Contenus sensibles : jamais d'images de cadavres ou de violence explicite ; préférer lieux de mémoire, schémas, témoignages. Respecter le champ `vigilance`.
- Option `simplifie` : remplir aussi `introS`, `textS`, `questionS`, `explanationS` (phrases courtes, mots simples).
- Activité « Répète » (point de type `say`, icône micro) : `question` = mot ou phrase à dire (lu par la voix), `accept` = variantes acceptées, `image` et `text` facultatifs, `explanation` lue après réussite. Dans le casque : Écouter → Parler → reconnaissance vocale hors ligne (Vosk, `https://atelier360-medias.netlify.app/asr/`), correction et réécoute de sa propre voix, 3 essais ; le résultat part avec les autres activités (Netlify › Forms › resultats). Langue : anglais pour l'instant (modèle `vosk-model-small-en-us-0.15`) ; autres langues : reconnaissance du navigateur si elle existe, sinon auto-évaluation. Vérifier que chaque mot est dans le vocabulaire du modèle (pip `vosk`, avertissement « missing in vocabulary »). Exemple : `exemples/build_eng6.py`.
- Élève non lecteur (`vigilance`) : privilégier `say`, `find` et les points lus à voix haute ; éviter QCM, ordre et associations qui demandent de lire.

**Images et médias (licences libres uniquement)**
- Photos 360° réelles : Wikimedia Commons (rechercher « equirectangular », « 360 panorama », « Kugelpanorama »), Poly Haven (CC0). Panoramas partiels : `pwall.py` (écran panoramique honnête) ou `panos_mz.fill` (complète sol et ciel).
- Œuvres, documents, photos d'archives : Commons (domaine public, CC0, CC BY, CC BY-SA), vérifier `LicenseShortName` et noter l'auteur dans `credits.json`.
- Salles de musée : `gallery2.py` (œuvres accrochées avec cartels, titre sur le mur du fond).
- Vidéos : Commons (archives), Pexels (licence Pexels). Projetées sur un écran dans un 360° avec `screen360.py` (en deux étapes pour éviter le manque de mémoire). Vidéo 360° commentée : `mkvideo.py` (voix Piper + musique originale de `music.py`).
- Sons : extraits du domaine public ou CC (discours, enregistrements anciens), mono, mp3.
- Molécules 3D (point de type `mol`) : `molgen.py` (RDKit) ; réactions avec conservation des atomes.
- Voyage dans les échelles (scène `zoom`, mode `quilt`) : `exemples/gen_quilt.py` (images carrées emboîtées, position de l'image suivante `cx`, `cy`).
- Le réseau de la machine de fabrication est souvent filtré : télécharger les médias avec le workflow GitHub `exemples/medias.yml` (branche `medias-revolution-360`, résultat sur une branche orpheline `…-outN`), avec des reprises en cas d'erreur.

**Mise en forme du fichier de cours** : voir `helpers.py` (`pano`, `info`, `quiz`, `vf`, `order`, `match`, `find`, `scene`) et les exemples. Angle `az` : 0 = centre de la photo, positif à droite ; `el` positif vers le haut. Vérifier les chevauchements avec `overlap.py cours.json 9`.

## 3. Exporter, publier, vérifier

1. `python3 export_cours.py cours.json export.zip 3:video.mp4` (l'éditeur du dépôt fait l'export ; les numéros sont les scènes vidéo).
2. `python3 publier.py <site> export.zip <médias> <url des médias>` : copie le cours, sort les vidéos, ajoute la carte et regroupe la page d'accueil par matière.
3. `python3 voix360_multi.py <site> <slug>` : voix Piper (fr : siwis, en : lessac), seules les phrases nouvelles sont synthétisées.
4. Mettre en ligne le site, et le dossier des médias s'il a changé (en-têtes CORS `Access-Control-Allow-Origin: *` sur les vidéos).
5. Vérifier en ligne : la carte apparaît dans la bonne matière, la page du cours se charge, les vidéos répondent.
6. Mettre la demande à `"publie"` avec le lien du cours.

## Hébergement

Le site entier fait près de 1 Go. Chaque mise en ligne par Netlify renvoie tout le site et consomme des crédits : en novembre 2026 le compte a atteint sa limite (« account credit usage exceeded »).
Avant de mettre la file d'attente en service, choisir : offre Netlify supérieure (vidéos sur le site séparé `atelier360-medias`), ou GitHub Pages (envois partiels gratuits, vidéos dans un second dépôt, 1 Go par site).

## 4. Traitement automatique (tâche planifiée)

Hébergement retenu : Netlify (offre supérieure depuis le 12 novembre 2026).
- Site des cours : `atelier360-sacre-coeur` (identifiant `cce920f1-206a-42f6-ba34-0b1a0eab0615`), https://atelier360-sacre-coeur.netlify.app
- Vidéos : `atelier360-medias` (identifiant `62399d63-cf9e-4c74-952e-27b93e77a11d`), https://atelier360-medias.netlify.app/<slug>/<fichier>.mp4
- Éditeur : `atelier360-editeur` (identifiant `439dfe1d-7a13-4c0c-8bae-037d9a73bddb`)
- Page des demandes : artefact claude.ai « Demander un cours 360° », slug `4412b35b-0190-45f0-ae6a-48f285b82bb9`, collection `demandes`.

Copies de référence dans ce dépôt (à cloner seules, `--depth 1 --single-branch`) :
- `site-publie` : le contenu exact du site des cours (index.html, lib/, cours/, netlify.toml) ;
- `site-medias` : le contenu exact du site des vidéos ;
- `voix-piper` : les modèles de voix (fr siwis, en lessac) ;
- `fabrication` : ce dossier ; `main` : l'éditeur (index.html, aframe.min.js), utilisé par `export_cours.py`.

Mise en place d'une session vierge :
```
R=https://github.com/lefebvrepascal/atelier-360
git clone -q --depth 1 -b main $R atelier-360
git -C atelier-360 fetch -q --depth 1 origin fabrication && git -C atelier-360 checkout origin/fabrication -- outils/fabrication
git clone -q --depth 1 --single-branch -b site-publie $R site
git clone -q --depth 1 --single-branch -b site-medias $R medias
git clone -q --depth 1 --single-branch -b voix-piper $R voix
pip install -q --break-system-packages piper-tts playwright rdkit pillow numpy scipy
npm pack -q jszip@3.10.1 && tar xzf jszip-3.10.1.tgz   # JSZIP=package/dist/jszip.min.js
```
Après publication d'un cours : `git -C site add -A && git -C site commit -m "…" && git -C site push origin HEAD:site-publie` (idem pour `medias` si des vidéos ont été ajoutées), puis mise en ligne des deux dossiers avec l'outil Netlify (déploiement par envoi du dossier), vérification, et mise à jour de la demande (`statut`, `lien`, `note`) avec l'outil de base de données de l'artefact.

**Mise en ligne quand les dossiers sont trop lourds.** Envoyer le dossier entier (690 Mo pour les vidéos, 920 Mo pour les cours) échoue avec l'outil Netlify (« 500 Internal Server Error », décembre 2026). On envoie à la place un dossier qui ne contient qu'un `netlify.toml` : Netlify copie lui-même la branche du dépôt public pendant la construction. Il faut donc pousser les branches `site-publie` et `site-medias` **avant** la mise en ligne.
- Vidéos (`atelier360-medias`) :
```
[build]
  publish = "out"
  command = "git clone -q --depth 1 --single-branch -b site-medias https://github.com/lefebvrepascal/atelier-360 out && rm -rf out/.git out/netlify.toml"
[[headers]]
  for = "/*"
  [headers.values]
    Access-Control-Allow-Origin = "*"
    Access-Control-Allow-Headers = "Range"
    Access-Control-Expose-Headers = "Content-Length, Content-Range, Accept-Ranges"
    Cache-Control = "public, max-age=604800"
```
- Cours (`atelier360-sacre-coeur`) :
```
[build]
  publish = "out"
  command = "git clone -q --depth 1 --single-branch -b site-publie https://github.com/lefebvrepascal/atelier-360 out && rm -rf out/.git out/.netlify out/netlify.toml"
```
Les en-têtes CORS doivent figurer dans ce `netlify.toml` : celui de la branche n'est pas lu. Lancer l'outil Netlify (`deploy-site`) depuis le dossier qui contient ce seul fichier.

**Vérification en ligne.** La machine de fabrication ne peut pas joindre les sites Netlify. Faire la vérification avec le workflow GitHub (`curl` des pages et des vidéos, résultat sur une branche `…-outN`).
Un cours par exécution au maximum, pour rester dans la durée d'une session ; laisser les autres demandes « en attente ».

## Règle à respecter si le lecteur est modifié

Aucune demande d'autorisation (micro, caméra, notifications…) ne doit être faite dans le même geste que « Entrer en réalité virtuelle » : le casque refuse alors de passer en VR (incident du 13 novembre 2026). Demander ces autorisations une fois en VR, ou depuis un bouton séparé. Après toute modification du lecteur, vérifier qu'un cours existant entre toujours en VR.
