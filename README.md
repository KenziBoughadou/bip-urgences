# Sérénia : démos interactives

Démonstration d'un projet étudiant d'innovation en santé : aux urgences, chaque patient reçoit un bipeur qui affiche son rang, l'étape en cours et une fourchette d'attente, calculée par une IA installée dans l'hôpital. La même IA prévoit l'afflux des 24 prochaines heures.

**Le bipeur, à l'hôpital : https://kenziboughadou.github.io/bip-urgences/**

**Sérénia, avant de partir aux urgences : https://kenziboughadou.github.io/bip-urgences/serenia/**

**Le site vitrine : https://serenia-sante.github.io/**

La seconde démo se passe avant l'hôpital : le patient choisit son motif, répond à trois questions, et voit quel hôpital proche peut le recevoir le plus tôt (ou « Appelez le 15 » au moindre signe grave). Elle se termine par un lien vers le simulateur du bipeur.

Les questions de Sérénia sont adaptées de la grille de tri FRENCH de la Société française de médecine d'urgence (version de juin 2018) : un critère de tri 1 ou 2 déclenche « Appelez le 15 », les autres réponses donnent un tri probable (3B, 4 ou 5). Cette adaptation n'a pas été validée par un soignant.

« Autre chose ? » permet de décrire son motif en une phrase. Sérénia y cherche des mots connus (liste `GRID` dans `src/serenia.html`, une soixantaine de motifs de la grille) : ce n'est pas une compréhension du langage, et le texte ne quitte pas le navigateur.

Le site vitrine présente l'entreprise, la solution, l'accompagnement proposé, l'histoire, l'équipe, ses valeurs et ses engagements RSE, renvoie vers les deux démos (bouton ou QR code) et contient un formulaire de contact et de rendez-vous. Le formulaire a trois modes, réglés par deux constantes en haut du script de `src/site.html` :

- `FORM_KEY` renseignée : la demande part par e-mail via le service [Web3Forms](https://web3forms.com) (la clé d'accès s'obtient sur leur site en donnant l'adresse qui recevra les demandes ; elle est publique, ce n'est pas un secret). C'est le seul cas où le site envoie quelque chose vers l'extérieur, et le visiteur en est informé sous le bouton.
- sinon `CONTACT_EMAIL` renseignée : le bouton ouvre un e-mail déjà rédigé dans la messagerie du visiteur.
- sinon : rien n'est envoyé nulle part, et le visiteur en est averti.

Dans les deux démos, tout est fictif et simulé dans le navigateur : il n'y a ni serveur, ni collecte de données, ni requête vers l'extérieur.

## Utiliser la démo

- En ligne : ouvrir le lien ci-dessus (ou scanner le QR code affiché en bas de la page).
- Hors ligne : télécharger `index.html` et l'ouvrir par double-clic. Le fichier est autonome, polices comprises.
- « Lancer la démo guidée » déroule le scénario complet en une minute environ (Échap pour arrêter).
- Le son du bipeur démarre après le premier clic sur la page (règle des navigateurs). La touche « Son » du bipeur le coupe.

## Modifier la démo

Le code lisible est dans `src/page.html` (le bipeur), `src/serenia.html` (Sérénia) et `src/site.html` (le site vitrine) : HTML, CSS et JavaScript sans dépendance. `index.html`, `serenia/index.html` et `_vitrine/index.html` sont générés :

```
python3 build.py
```

Le script intègre les polices de `src/fonts/` et les images de `src/img/` (logo, portraits de l'équipe) dans les pages. Ne pas modifier les fichiers générés à la main.

Le site vitrine est publié depuis un autre dépôt, [Serenia-sante/serenia-sante.github.io](https://github.com/Serenia-sante/serenia-sante.github.io), pour avoir une adresse au nom de l'entreprise. Après `python3 build.py`, copier `_vitrine/index.html` à la racine de ce dépôt (fichier `index.html`), puis valider et pousser là-bas. Le dossier `_vitrine/` n'est pas suivi par git. `site/index.html`, lui, n'est plus généré : c'est une petite page écrite à la main qui renvoie l'ancienne adresse vers la nouvelle.

Le site vitrine existe en français et en anglais (boutons FR / EN en haut de page, ou `?lang=en` à la fin de l'adresse). Le français est le texte de `src/site.html` ; les traductions sont dans `src/site.en.js`, rangées par texte français. Si un texte français change, sa ligne doit changer aussi dans `src/site.en.js`, sinon ce texte reste en français dans la version anglaise. Les deux démos, elles, n'existent qu'en français.

Si la démo change d'adresse, mettre à jour `PUBLIC_URL` dans `src/page.html` et dans `src/serenia.html` : c'est l'adresse encodée dans le QR code quand la page est ouverte hors ligne. Le générateur de QR code est dans `src/qr.js`.

## Polices

Geist, Share Tech Mono, Outfit (Sérénia, site vitrine) et Caveat (site vitrine), sous licence SIL Open Font License 1.1.
