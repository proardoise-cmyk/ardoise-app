---
name: fiche-revision
description: Crée une fiche de révision PDF (A4, 2 pages, style « affiche » Canva) pour un chapitre de cours — Physique-Chimie, Maths, NSI ou toute autre matière scientifique. À utiliser dès que l'utilisateur demande une « fiche de révision », une « fiche de chapitre » ou « une fiche comme celle du chapitre 3 d'ondes mécaniques ». Définit la typographie, la mise en page, le tri du contenu du cours et la chaîne de fabrication HTML → PDF.
---

# Fiche de révision « à la sauce » chapitre 3 (ondes mécaniques)

Modèle de référence : `references/exemple-ch3-ondes.html` (2 pages A4 portrait), à ouvrir en premier : c'est la meilleure documentation du style.

## 1. Principe

Une fiche = **2 pages A4**, très dense, **zéro blabla**, lisible en 3 minutes. Tout tient sur des cadres noirs, avec des titres de couleur et des schémas. Elle doit permettre de **refaire les exercices types** : définitions exactes, formules, méthode, valeurs à connaître.

- Page 1 : **Définitions** (grand cadre à gauche) | **Formules**, **Méthode**, **Valeurs à connaître** (3 cadres empilés à droite).
- Page 2 : le **second grand thème** du chapitre en deux colonnes de puces (ex. modèle ondulatoire | modèle particulaire), puis un ou deux cadres pleine largeur avec **schémas** (spectre, diagramme d'énergie, spectres de raies) et la dernière formule utile.
- Titre de page 1 : `FICHE DE REVISION CHAPITRE N :` + sous-titre du chapitre. Titre de page 2 : titre court du second thème (en plus petit).

Adapter l'ossature à la matière (voir §6) mais garder : cadres noirs, titres de couleur, formules encadrées, schémas, pas de texte long.

## 2. Contenu : ce qu'on prend, ce qu'on laisse

Analyse du chapitre 3 d'origine (cours de ~3 pages → fiche de 2 pages) :

**Pris (toujours)**
- Les **définitions mot pour mot** du cours (onde mécanique progressive, longitudinale, transversale, sinusoïdale périodique, période, longueur d'onde…), **avec leur symbole et leur unité** (« Elle se note T et s'exprime en seconde »).
- Les **formules** du cours avec le nom des grandeurs et leurs unités (formules encadrées, triangle f/T, relations équivalentes λ = v×T et λ = v/f), et les **conditions** (ex. τ = t₂ – t₁ avec t₂ > t₁).
- La **méthode** que le prof insiste à retenir (ex. mesurer au moins 3 périodes) + son schéma.
- Les **valeurs/constantes à connaître** (c, domaine du visible, h, eV→J), en rouge, avec le signe ⇨.
- Les **grands modèles/idées du chapitre** (ondulatoire vs particulaire) : ce que chacun explique.
- Les **schémas du cours** qui portent le sens (spectre EM, diagramme de niveaux d'énergie, spectres d'émission/absorption).

**Laissé de côté**
- Les rappels de collège/seconde (son audible, infrasons/ultrasons) tant qu'ils ne servent pas aux formules.
- L'histoire des sciences (Huygens/Newton, Young/Fresnel, dates), les anecdotes, les métaphores.
- L'**exercice corrigé** détaillé (corde AB…) : il reste dans le cours, pas sur la fiche.
- Les démonstrations, sauf si c'est une méthode à reproduire en contrôle.
- Les exemples numériques longs ; on ne garde qu'un mini-exemple si la méthode n'est pas évidente.

**Règle de tri** : si un point est tombé / tombe en contrôle (voir les examens blancs, DS et corrigés de l'élève), il entre ; sinon il sort. Les exercices et sujets d'examen blanc servent à repérer l'importance des notions.

## 3. Typographie et couleurs

| Élément | Police d'origine | Police embarquée (`assets/fonts`) | Détail |
|---|---|---|---|
| Titre de fiche | Gagalin | **Lilita One** | MAJUSCULES, 22 pt, souligné, sous-titre 15 pt |
| Titres de section | Lazydog | **Patrick Hand SC** | MAJUSCULES, 18 pt, couleur, ombre portée noire |
| Termes définis | Gagalin | **Lilita One** | MAJUSCULES 11,5 pt, souligné, ombre brune `#3f1f12` |
| Texte | Open Sans Bold | **Open Sans** (poids 700) | 10 pt, centré dans les définitions, justifié dans les puces |
| Formules | — | **KaTeX** | LaTeX `$...$` (en ligne) et `$$...$$` ; 14–19 pt |

Couleurs (variables CSS) : **vert `#32620e`** = Définitions · **rose `#d52591`** = Formules · **bleu `#1c14cd`** = Méthode · **orange `#ff914d`** = Valeurs à connaître / second modèle · **rouge `#ff3131`** = constantes et valeurs numériques · noir pour tout le reste. Chaque cadre garde le même code couleur d'une fiche à l'autre.

## 4. Composants (classes de `assets/fiche.css`)

| Classe | Usage |
|---|---|
| `.page` | une page A4 (2 par fiche) ; `.rangee` = ligne flex, `.col` = colonne flex |
| `.entete` (+ `.mini` en page 2) | bloc titre avec angles décoratifs ; `<h1>` et `<h2>` |
| `.cadre` | boîte à bordure noire 0,9 mm ; avec `.repartis` ou `.etire` le contenu remplit la hauteur |
| `.titre.vert/.rose/.bleu/.orange` | titre de cadre coloré |
| `.terme` + `.def` | terme défini (souligné) + définition centrée |
| `ul.puces` | puces justifiées (page 2) |
| `.encadre.rouge/.rose/.orange/.bleu/.vert/.gris` | formule dans un cadre arrondi coloré, avec `.formule`, `.formule.grande`, `.annotation` (unités en petit), `.nom` |
| `.ligne-formule` | formule + légende côte à côte |
| `.valeur` > `svg.pointe` + `.txt` | ligne « ⇨ valeur à connaître » en rouge |
| `table.t` | tableau (bordures noires) |
| `.piege`, `.astuce` | pastilles rouge « ⚠ Piège » / verte « ★ Astuce » (ajout par rapport au modèle, à utiliser avec parcimonie) |
| `pre.code`, `code.c` | code Python (NSI) |
| `svg` inline | tous les schémas : dessinés à la main en SVG (voir l'exemple pour ressort, corde, sinusoïde, spectre, niveaux d'énergie, raies) |

Squelette : `assets/modele-vierge.html`.

## 5. Fabrication

1. Choisir le chapitre. **Lire toutes les sources** : le cours joint, ou ceux d'Ardoise (`lister_les_cours`, `chercher_dans_les_cours`, `lire_un_document`, `voir_une_page` pour les figures). Repérer ce qui est tombé en contrôle. Sans cours, en demander un.
2. Copier `assets/modele-vierge.html` dans le dossier de travail et le remplir (LaTeX entre `$…$`, schémas en SVG). Garder les lignes `<link>` et `<script>` telles quelles.
3. Construire : `python scripts/assembler.py "<fiche>.html" "Fiche - <Matière> Ch<N> <Titre>.pdf"`
   Le script fabrique un HTML autonome, puis le PDF s'il trouve un navigateur.
4. **Contrôler visuellement** chaque page en image : exactement **2 pages**, rien qui déborde ni qui chevauche, cadres bien remplis (utiliser `.repartis` / `.etire` plutôt que du vide), formules rendues, aucune faute. Corriger et reconstruire jusqu'à propre.
5. Donner le PDF. Si le script n'a pas pu le faire, donner le HTML et expliquer : l'ouvrir sur un ordinateur, Ctrl+P (Cmd+P sur Mac), « Enregistrer au format PDF », marges « Aucune », graphiques d'arrière-plan cochés. Dire alors que la mise en page n'a pas été contrôlée.
6. Dire ce qui a été pris ou laissé de côté si un doute existe.

## 6. Adapter à la matière

- **Physique-Chimie** : exactement l'ossature du modèle. Définitions / Formules (avec unités) / Méthode / Valeurs & constantes ; page 2 pour le second thème (modèles, schémas, mécanismes). En chimie : tableau des couples, demi-équations, protocole.
- **Maths** : *Définitions & propriétés* (vert) / *Formules & théorèmes* (rose) / *Méthode* en étapes numérotées avec un exemple type (bleu) / *Pièges* et *À connaître* (orange) ; schémas = courbes, tangente, tableaux de variation. Toujours la phrase de conclusion type.
- **NSI** : *Définitions* / *Syntaxe Python* (blocs `pre.code`) / *Méthode* (quelle boucle choisir, trace d'exécution) / *Pièges* (indentation, index hors limites, références partagées).
- **Langues / Français** : ce modèle convient mal ; le dire et proposer un jeu de cartes (skill `quiz-quizlet`) ou une note.

## 7. Ce qu'il ne faut pas faire

- Pas de paragraphes : phrases courtes, définitions exactes du cours.
- Pas de contenu inventé : ne mettre que ce qui est dans le cours / les corrigés (ou connaissance standard du programme, jamais en contradiction avec le cours).
- Pas de 3ᵉ page, pas de page à moitié vide.
- Ne pas changer le code couleur des cadres d'une fiche à l'autre.
