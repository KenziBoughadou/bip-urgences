# Bip'Urgences : démo interactive

Démonstration d'un projet étudiant d'innovation en santé : aux urgences, chaque patient reçoit un bipeur qui affiche son rang, l'étape en cours et une fourchette d'attente, calculée par une IA installée dans l'hôpital. La même IA prévoit l'afflux des 24 prochaines heures.

**Démo en ligne : https://kenziboughadou.github.io/bip-urgences/**

Tout est fictif et simulé dans le navigateur : il n'y a ni serveur, ni collecte de données, ni requête vers l'extérieur.

## Utiliser la démo

- En ligne : ouvrir le lien ci-dessus (ou scanner le QR code affiché en bas de la page).
- Hors ligne : télécharger `index.html` et l'ouvrir par double-clic. Le fichier est autonome, polices comprises.
- « Lancer la démo guidée » déroule le scénario complet en une minute environ (Échap pour arrêter).
- Le son du bipeur démarre après le premier clic sur la page (règle des navigateurs). La touche « Son » du bipeur le coupe.

## Modifier la démo

Le code lisible est dans `src/page.html` (HTML, CSS et JavaScript sans dépendance). `index.html` est généré :

```
python3 build.py
```

Le script intègre les polices de `src/fonts/` dans la page. Ne pas modifier `index.html` à la main.

Si la démo change d'adresse, mettre à jour `PUBLIC_URL` dans `src/page.html` : c'est l'adresse encodée dans le QR code quand la page est ouverte hors ligne.

## Polices

Inter, Inter Tight et Share Tech Mono, sous licence SIL Open Font License 1.1.
