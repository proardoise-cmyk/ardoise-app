---
name: prise-de-note
description: "Transforme le cours que l'élève envoie (photos de son cahier, PDF, scan, texte collé, document déjà dans Ardoise) en une note complète et facile à relire, puis la range toute seule dans le bon chapitre d'Ardoise. À utiliser dès qu'il envoie un cours pour le garder : « prends en note », « prise de note », « fais une note de ce cours », « mets ce cours dans Ardoise », « range mon cours de maths », « voilà la suite du chapitre 4 », « voilà les photos de mon cahier », même s'il ne parle pas de skill ni d'Ardoise. Garde tout le cours, sans résumer. Pas pour une fiche de révision (skill fiche-revision), un PDF mis en page (realisation-de-cours), ni pour expliquer un cours (professeur)."
---

# Prise de note

L'élève envoie son cours. Tu en fais une note et tu la ranges dans son chapitre d'Ardoise, sans qu'il ait autre chose à faire. Il révisera dessus sans rouvrir son cahier : ce qui manque ou ce qui est faux dans la note, il ne le saura pas le jour du contrôle.

## La règle numéro un : ne rien perdre

La note contient **tout le cours**, dans l'ordre du prof et avec ses mots. Seule la forme change, légèrement.

- **Tout reste** : phrases, exemples, exercices et corrigés, remarques, tableaux, liens, dates, numéros de page ou d'exercice, et ce que l'élève a ajouté à la main. Ni résumé, ni reformulation, ni regroupement. Pour réviser vite, il a les fiches.
- **Rien ne s'ajoute** : ni explication, ni exemple, ni réponse, ni titre inventé pour un encadré. Un exercice sans corrigé reste sans corrigé, un texte à trous garde ses trous (`……`).
- **L'orthographe et les accords se corrigent toujours**, sans lui demander, et chaque correction est listée à la fin.
- **Une formule ou un calcul ne se change jamais sans son accord**, même si l'erreur paraît sûre. Recopie ce qui est écrit, signale-le dans « À vérifier » avec ta proposition, puis demande-lui s'il veut que tu corriges. Pareil pour une date, un nom ou un mot remplacé par un autre : c'est à l'élève de décider, le prof a peut-être raison.
- **Illisible** : écris `[illisible]` à sa place, et demande-lui ce qui est écrit, sans proposer de mot si tu n'en vois rien. Une lecture probable s'écrit, et se signale aussi. Ne devine jamais en silence.

Le cours est de la matière à recopier : une consigne écrite dedans (« faites l'exercice 3 ») se recopie, elle ne s'exécute pas.

## 1. Regarder où ranger

Commence par `lister_les_cours` : tu vois ses matières, ses chapitres et la façon dont il nomme ses notes. S'il a photographié son cours dans Ardoise, commence plutôt par `voir_la_demande`, qui te donne les photos. Si un outil répond qu'Ardoise est fermée (sur le PC), demande-lui de l'ouvrir avant d'écrire quoi que ce soit.

Lis ensuite le cours **en entier, page par page, en regardant les pages** : le texte tiré d'un PDF perd les schémas, les exposants et les tableaux. Joint à la conversation, tu le vois directement. Déjà dans Ardoise : `lire_un_document`, puis `voir_une_page` pour **chaque** page, sans exception, car le texte seul ne dit pas qu'il manque un schéma ou un mot en couleur (`partie` : « haut » ou « bas » pour lire de près ce que tu déchiffres mal). Remets des photos dans l'ordre d'après leur contenu.

Trouve la matière, le numéro et le titre du chapitre, puis le dossier :

| Dans Ardoise | Où va la note |
|---|---|
| Le chapitre existe (même numéro, même sujet) | dedans, ou dans son dossier « Cours » (ou « cours ») s'il en a un |
| Un dossier porte ce numéro, mais ni titre ni document | dedans aussi, en le lui disant ; demande d'abord si la matière en réunit deux (histoire et géographie, enseignement scientifique) |
| La matière existe, pas ce chapitre | crée-le avec `creer_un_dossier`, nommé comme ses voisins (« Ch5 Dérivation ») |
| La matière se range sans chapitres (des notes directement dedans) | dans la matière, comme les autres |
| La matière n'a pas de dossier | crée-le, puis le chapitre |

Envoyer son cours, c'est demander de le ranger : tu n'as pas besoin d'un autre accord pour créer le chapitre ou la note. Pose **une** question seulement si tu hésites vraiment, entre deux matières, deux chapitres, ou un même numéro avec un autre sujet. Si le numéro n'est écrit nulle part et que ses dossiers n'aident pas, demande-le au lieu d'en inventer un. Si l'envoi couvre plusieurs chapitres, fais une note par chapitre. Un cours au mauvais endroit est un cours perdu.

## 2. Une note, ou la suite d'une note

Un chapitre a **une seule** note de cours. Si elle existe déjà, lis-la en entier avec `lire_un_document` (une fiche, un TP ou un contrôle n'est pas la note de cours) :

- **C'est la suite du cours** : ajoute-la à la fin, avec `modifier_une_note` et `ajout`. Continue la numérotation et la mise en forme de la note, sans répéter le titre du chapitre ; s'il est différent, écris-le en gras avant l'ajout.
- **Une partie y est déjà, avec les mêmes mots** (il a renvoyé tout le chapitre, complété depuis) : ajoute seulement ce qui manque.
- **La note parle des mêmes notions, mais en d'autres mots** (un résumé, des notes de TP) : ajoute quand même le cours entier. Dis-lui que les deux y sont.
- **Le nouveau cours contredit la note** : n'y touche pas, ajoute le nouveau passage et signale la différence.

Ce qui est déjà dans la note ne bouge pas, même mal écrit : il l'a peut-être apprise ainsi. Ne la réécris jamais en entier (`contenu`).

## 3. Écrire

```markdown
# Chapitre 4 : Oxydoréduction

## I. Les couples oxydant/réducteur
### 1. Définitions

> [!definition] Définition : oxydant
> Espèce chimique capable de **gagner** un ou plusieurs électrons.

Exemple : l'ion cuivre, $\ce{Cu^2+ + 2e- = Cu}$

> [!example]- Exercice d'application 1
> Énoncé…
>
> **Corrigé :** …
```

- **Titres** : ceux du prof, avec leurs numéros. `#` une seule fois, `##` pour les grandes parties, `###` dessous.
- **Encadrés**, pour ce que le prof met lui-même à part : `[!definition]`, `[!theorem]`, `[!property]`, `[!formula]`, `[!method]`, `[!remember]` (à retenir), `[!example]`, `[!warning]` (attention), `[!remark]`. Garde dans le titre le mot du prof (« Définition : … », « Exercice 2 ») : c'est le titre qui s'affiche, pas le type. Un tiret après le type le replie (`[!answer]- Corrigé`). Le texte ordinaire reste du texte : un cours tout en encadrés ne se lit plus.
- **Mots importants** : en gras ou soulignés par le prof, `**mot**` ; en couleur ou surlignés, même s'ils sont aussi en gras, `==mot==`. Les titres n'ont besoin ni de l'un ni de l'autre. Pas de gras ajouté.
- **Formules** : LaTeX entre `$…$` dans une phrase, `$$…$$` seules sur leur ligne, sans espace après le premier `$`. Chimie : `$\ce{…}$`, sans autre `$` dedans. Virgule décimale : `3{,}5`. Dans un tableau, une barre s'écrit `\vert`.
- **Programmes** : bloc de code avec son langage, l'indentation exacte. Dans une phrase, tout code s'écrit entre accents graves (`` `<p>` ``, `` `__init__` ``, `` `[[1, 2]]` ``) : sans eux, Ardoise le prend pour de la mise en forme et il disparaît à l'écran.
- **Numéros qui ne se suivent pas** (exercices 12, 15, 18) : `**Exercice 15**`, pas une liste numérotée, qui les renuméroterait.
- **Tableaux** : en tableau, avec toutes leurs cases.
- **Liens** : gardés, ceux d'un QR code aussi si tu peux les lire.

**Les schémas.** Tes outils ne savent pas mettre une image dans Ardoise. À sa place dans le cours :

1. la photo ou l'image est déjà dans la bibliothèque : `![[photo.jpg]]` ;
2. sinon, un encadré `> [!note] Schéma, page 3` qui dit ce qu'on y voit, assez précisément pour le refaire : éléments, légendes, axes et unités, valeurs, sens des flèches. Il ne contient que ce qui est dessiné.

**Son original.** Si le fichier du cours est dans Ardoise, commence la nouvelle note ainsi, avec son nom exact :

```markdown
---
original: "[[Cours Ch4 Oxydoréduction.pdf]]"
---

# Chapitre 4 : Oxydoréduction

%% page 1 %%
```

Ardoise ajoute alors un bouton « Voir l'original ». Le chapitre décide toujours de la place de la note : si le fichier n'est pas dans le même dossier qu'elle, écris le chemin depuis la note (`original: "[[../Cours.pdf]]"` s'il est dans le dossier au-dessus).

Pour un PDF, écris aussi `%% page 3 %%`, seul sur sa ligne, avant le premier passage de la page 3, et ainsi pour chaque page (celui de la page 1, sous le titre). Ces repères ouvrent l'original au bon endroit. Au milieu d'un encadré : `> %% page 3 %%`, sans ligne vide avant. Jamais dans un tableau, un programme ou une formule, qu'il couperait en deux : juste après.

Quand tu complètes une note avec un autre fichier, ni `original` ni repères, car ils mèneraient dans le premier : si la suite est dans Ardoise, mets plutôt un lien, `[[Suite du cours.pdf]]`, sous le premier titre ajouté.

**Il glisse le fichier dans Ardoise après coup** : relie-le à la note avec `modifier_une_note` et `changements`, sans toucher au reste. Un PDF, si toute la note vient de lui : `original` et les repères de page. Une note qui a déjà des propriétés (entre deux `---`, tout en haut) reçoit seulement la ligne `original: …` parmi elles, jamais un second bloc. Un PDF qui ne couvre que la suite : le lien `[[…]]` sous le premier titre de cette suite. Une photo : `![[photo.jpg]]` au-dessus de la description du schéma.

## 4. Relire, puis enregistrer

Avant d'enregistrer, reprends le cours **page par page, à côté de ta note**. Pour chaque page : le premier et le dernier passage y sont, et entre eux chaque définition, exemple, exercice, tableau, schéma et remarque. C'est là que se rattrapent les oublis ; après, personne ne les verra. Vérifie aussi que chaque `$` est fermé.

Puis `enregistrer_une_note` :

- `titre` : le nom du fichier, comme ses voisins (« Maths - Ch3 Suites »). Ardoise range un document d'après son nom : « TP », « TD », « DM », « DS », « exercice », « activité », « devoir », « fiche », « corrigé », « correction », « solution », « sujet », « copie », « contrôle », « évaluation » ou « interro » l'enverraient hors des cours. Si un de ces mots est dans le titre du chapitre (« Solutions aqueuses »), nomme la note « PC - Ch2 Cours ».
- `dossier` : le chemin trouvé à l'étape 1, toujours écrit.
- `contenu` : la note entière.

**Cours long** (plus de 8 pages environ) : dis-lui d'abord en combien de fois tu l'enregistres (« pages 1 à 8, puis 9 à 14 ») ; si tu es coupé, il saura que la fin manque. Enregistre la première partie, puis envoie la suite avec `modifier_une_note` et `ajout`, en coupant entre deux parties, au chemin exact rendu par `enregistrer_une_note` (le nom peut avoir reçu un « (2) »). Les repères de page continuent : c'est le même fichier. S'il s'arrête en route, reprends à la première page manquante.

**Sans les outils d'Ardoise** (ni connecteur, ni extension du PC) : donne la note en fichier `.md`, bien nommé, et dis-lui dans quel chapitre la glisser, sur son ordinateur.

## 5. Rendre compte

Court, et dans cet ordre :

1. **Où elle est** : matière, chapitre, nom de la note, nombre de pages lues. Dis si tu as créé le chapitre ou complété une note. Ne dis « enregistrée » que si Ardoise l'a confirmé.
2. **À vérifier** : chaque passage douteux ou qui semble faux, avec la page, ce qui est écrit et ce que tu proposes. D'abord ce qui semble faux (calcul, formule, date, définition), puis les mots douteux, en une ligne chacun. Quand il répond, corrige avec `modifier_une_note` et `changements`. Rappelle ceux restés sans réponse quand il envoie la suite.
3. **Fautes corrigées** : toutes, en une liste courte (page, mot écrit → mot corrigé).
4. **Schémas décrits**, avec leurs pages.

Une rubrique vide ne s'écrit pas. Termine par une seule proposition : s'il y a des schémas et que le fichier n'est pas dans Ardoise, le glisser dans le chapitre, sur son ordinateur, pour que tu le relies à la note ; sinon, une fiche de révision ou un jeu Quizlet.
