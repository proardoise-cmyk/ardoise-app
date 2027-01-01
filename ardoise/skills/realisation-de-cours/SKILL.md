---
name: realisation-de-cours
description: Recrée un cours (chapitre) à partir du cours que l'élève envoie (PDF, photos, texte), en PDF au style des cours de lycée (titres rouges et verts, mots clés en rouge), ou en note Markdown pour Obsidian. À utiliser dès que l'élève dit « fais le PDF du cours X », « crée / refais / mets en forme / réalise le cours de… », « recrée mon cours », « mets ce cours dans Obsidian ». Pour prendre un cours en note et le ranger dans Ardoise, c'est le skill prise-de-note.
---

# Réalisation de cours

Deux sorties possibles pour un même cours :

| Sortie | Quand | Où |
|---|---|---|
| **Note** (`.md`) | par défaut, ou « mets-le dans Obsidian ». Pour Ardoise, suivre le skill `prise-de-note` s'il est là | Ardoise (`enregistrer_une_note`) si tes outils d'Ardoise sont là, sinon un fichier `.md` à ranger |
| **PDF** | seulement s'il le demande (« fais le PDF de… ») | un fichier à télécharger |

Si la demande est ambiguë (« recrée mon cours »), faire la note et proposer le PDF en une ligne. Ne jamais remplacer ni supprimer un cours existant.

## Étape 1 : Récupérer le cours source

- PDF, photos, captures ou texte joints à la conversation, ou cours d'Ardoise (`lister_les_cours`, `lire_un_document`, et `voir_une_page` pour **voir les schémas, tableaux et formules**).
- Identifier : matière, n° et titre du chapitre, plan (I., II., A), B)…), exercices et leurs corrigés, schémas.
- Si quelque chose est illisible ou manquant (schéma, valeur, formule) : **le dire**, ne pas inventer.

## Étape 2 : Analyser et annoncer le plan

Écrire en 3 à 5 lignes : matière, chapitre, plan retenu, format de sortie, ce qui sera gardé tel quel. Poser une question **seulement** si le choix change le résultat.

**Contenu = celui du prof.** Garder les définitions **mot pour mot**, les formules avec **symbole + unité**, les valeurs et constantes, les méthodes, les exercices d'application **avec corrigé**. Corriger les fautes d'orthographe et de frappe évidentes. Aucun contenu inventé : une explication ajoutée est marquée « Remarque » (`> [!tip]` dans une note) et reste compatible avec le cours.

## Squelette d'un cours (commun aux 2 sorties)

1. **Titre** : `CHAPITRE N : Titre`
2. **RAPPEL** : ce qui est déjà connu (puces courtes)
3. **Définitions** : liste des termes du chapitre
4. **I. Partie** → **A) Sous-partie** → 1- point (texte court + schéma + formule)
5. **Exercice d'application** (énoncé, puis corrigé)
6. **Bilan** / « À retenir » en fin de chapitre ou de grande partie
7. Les « À savoir / À noter / Remarque » gardés à leur place

## Étape 3a : Note (par défaut)

Titre : `Chapitre <N> - <Titre court>`. S'il existe déjà une note de la même matière, la lire pour copier le ton et la mise en forme.

```markdown
# Chapitre N : Titre

## Rappels
- puces courtes

## Définitions
| Terme | Définition |
|---|---|

## I. Titre de partie
### A. Sous-partie
Texte court, **mots clés en gras**, formules LaTeX `$f'=\overline{OF'}$` / `$$…$$`.

> [!tip] À savoir / À noter
> …

## Exercices
**Énoncé** puis **Corrigé** (dans un `> [!success]- Corrigé` repliable).
```

Règles : tableaux pour comparer ou définir ; `> [!warning]` pour les pièges ; un schéma est décrit en une phrase, avec la page du cours d'origine ; pas de paragraphe long ; une idée par ligne. Vérifier les titres et que chaque `$…$` est fermé.

Enregistrer dans Ardoise seulement si l'élève l'a demandé ou dit oui.

## Étape 3b : PDF (seulement sur demande)

Style des PDF du prof, à reproduire (`assets/cours.css`) :

- **Titre de partie** (`I.`) : **rouge `#ff0000`**, gras, **souligné**, centré.
- **Sous-titre** (`A)`, `B.`) : **vert `#00b050`**, gras, souligné, centré.
- **Mots clés, valeurs, unités, formules importantes** : **rouge gras** (`.r`). Termes importants non numériques : noir gras (`.b`).
- **« À savoir », « À noter », « Remarque »** : gras souligné (`.savoir`).
- **Exercice d'application** : titre **noir souligné** ; **corrigé en vert** (`.v`).
- Police Arial, texte justifié, formules via KaTeX ; schémas du cours **recréés en SVG** (ou image si l'utilisateur la fournit), à droite du texte (`.deux`).
- **Format** : suivre la source. Source en diapositives → **diapo 16:9** (`assets/modele-diapo.html`, une idée par diapo, titre + texte + schéma, texte jamais plus petit que ~16 pt, ≤ 8 lignes). Source en document → **A4 portrait** (`assets/modele-a4.html`). Sans indication : diapo pour les chapitres de sciences en présentation, A4 sinon ; le dire.

Fabrication :

1. Copier le modèle dans le dossier de travail et le remplir (une `<section class="diapo">` ou `<section class="a4">` par page ; rien ne doit déborder). Garder les lignes `<link>` et `<script>` telles quelles.
2. Construire : `python scripts/assembler.py "<cours>.html" "<Matière> - Ch<N> <Titre>.pdf"`. Le script fabrique un HTML autonome, puis le PDF s'il trouve un navigateur.
3. **Contrôler chaque page en image** : nombre de pages prévu, **aucun débordement** (sinon couper la page en deux), formules rendues, couleurs conformes, schémas lisibles, **zéro faute**. Corriger, reconstruire.
4. Donner le PDF, avec le nombre de pages. Si le script n'a pas pu le faire, donner le HTML et expliquer : l'ouvrir sur un ordinateur, Ctrl+P (Cmd+P sur Mac), « Enregistrer au format PDF », marges « Aucune », graphiques d'arrière-plan cochés. Dire alors que la mise en page n'a pas été contrôlée.

## À ne pas faire

- Pas de contenu inventé, pas de résumé quand on demande de « recréer » : le cours doit rester **complet**, seulement mieux présenté. (Pour une version condensée : skill `fiche-revision`.)
- Pas de PDF si l'élève ne l'a pas demandé.
