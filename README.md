# Politiques en revue

Site public des rapports *Politiques en revue* : quatorze rapports et une synthèse sur les enjeux qui appellent l'action de l'État en vue des élections de 2027.

Le site est entièrement statique (HTML, CSS et JavaScript, sans serveur ni base de données). Il peut donc être hébergé gratuitement sur GitHub Pages.

## Contenu du dépôt

| Dossier ou fichier | Rôle |
| --- | --- |
| `index.html` | Le site entier : accueil, fiches des rapports, lecture en ligne, recherche, questions, archives, à propos |
| `rapports/`, `img/`, `pdf/` | À créer à la parution du premier rapport : texte HTML, graphiques et PDF, une version par fichier |
| `tools/build.py` | Convertit le texte d'un rapport en HTML pour le site |
| `.nojekyll` | Indique à GitHub Pages de publier les fichiers tels quels |

## État actuel

Le site est publié sans rapport : l'accueil, les quinze fiches « en préparation », la recherche, les archives et la page « À propos ». La recherche, les questions aux rapports et l'abonnement s'activent d'eux-mêmes quand un rapport est marqué comme paru.

## Publier un rapport ou une nouvelle version

1. Convertir le texte du rapport : `python3 tools/build.py rapport.txt rapports/dette-v1.html`.
2. Ajouter le PDF dans `pdf/` (`politiques-en-revue_dette-publique_v1.pdf`) et les graphiques dans `img/`.
3. Dans `index.html`, marquer le rapport comme paru dans la liste `R`, et remplir `DOC_META` (chiffres clés, chapô, plan), `ESS` (l'essentiel) et `LK` (liens vers les autres rapports).
4. Envoyer les fichiers dans le dépôt : GitHub Pages met le site à jour en une à deux minutes.

Claude prépare les étapes 1 à 3 et les publie sur demande.
