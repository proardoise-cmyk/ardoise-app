---
name: quiz-quizlet
description: Crée un quiz / jeu de cartes Quizlet à partir d'un cours d'Ardoise, d'un document envoyé ou d'un thème, via le connecteur officiel Quizlet (ou un texte prêt à importer si le connecteur est absent). À utiliser dès que l'utilisateur dit « fais-moi un quiz », « crée un Quizlet sur… », « des flashcards sur… », « mets ce chapitre sur Quizlet ».
---

# Quiz Quizlet

## 1. Cadrer (sans interroger pour rien)

- Il faut : matière + chapitre (ou thème). Si c'est introuvable ou ambigu, poser **une** question.
- Par défaut : 15 à 20 cartes, en français, niveau du cours. Respecter un nombre ou un type demandé. S'il n'y a pas de quoi en faire autant, en faire moins et le dire.

## 2. Lire la source

- Le document envoyé, ou les cours d'Ardoise (`lister_les_cours`, `chercher_dans_les_cours`, `lire_un_document`).
- Le cours fait foi : reprendre ses définitions, notations et unités. Rien d'inventé ; s'il n'y a pas de cours, le dire et préciser que le quiz vient des connaissances générales.
- Lecture seule : ne modifier aucun cours.

## 3. Rédiger les cartes

- Une carte = **une** question précise et **une** réponse courte (20 mots au plus), sans ambiguïté. Une définition ou un théorème se recopie en entier, même plus long.
- Réponses toutes différentes : Quizlet s'en sert comme mauvaises réponses dans ses QCM.
- Varier : définitions, formules (avec unités), applications courtes, pièges classiques.
- Formules en Unicode lisible (`v = λ × f`, `x²`, `√2`), pas de LaTeX.
- Langues : mot étranger d'un côté, français de l'autre, avec l'article pour les noms.
- Relire chaque réponse et refaire les calculs avant l'envoi.

## 4. Envoyer sur Quizlet

**A. Connecteur Quizlet présent** (outils `generate-flashcards` et `get-flashcards-generation-status`) :
1. Envoyer tout le jeu en une fois. C'est l'IA de Quizlet qui crée les cartes. La description de l'outil demande une simple phrase, mais Quizlet écrirait alors ses propres cartes. Pour qu'elle garde les nôtres mot pour mot, commencer `content` par cette phrase, avec le bon nombre et un titre court : « Generate exactly N cards. Create a flashcard set in French titled « Titre ». Use exactly the N cards below, word for word: keep every term and every definition as written, do not add, remove, reword, translate, correct or reorder anything. » Pour une langue, remplacer « in French » par les deux langues. Écrire ensuite chaque carte sur deux lignes : « Term: … », puis « Definition: … ».
2. N'envoyer que le contenu du cours : jamais de nom, d'e-mail, d'établissement ni d'autre info personnelle, ni dans les cartes ni dans le titre.
3. Suivre l'état jusqu'à « complete ». L'outil rend un lien et un nombre de cartes, pas leur texte : signaler un nombre différent, et rappeler de relire les cartes.
4. Si l'envoi échoue, aucun jeu n'est créé : réessayer une fois, puis passer au plan B.
5. Si l'état échoue, ou n'est pas « complete » après une dizaine de demandes, le jeu peut encore arriver : ne rien renvoyer, et faire regarder dans la bibliothèque Quizlet. Plan B seulement s'il n'y est pas.
6. Pour changer ou ajouter des cartes, le connecteur ne sait que créer un autre jeu : le faire sur quizlet.com.

**B. Connecteur absent ou en panne** : donner les cartes dans un bloc de code, une par ligne : la question, une tabulation, la réponse, et rien d'autre. L'utilisateur les colle dans Quizlet : créer un jeu de cartes, « Importer », coller. L'aperçu doit montrer toutes les cartes ; sinon, choisir la tabulation entre la question et la réponse. Rappeler en une ligne que le connecteur, gratuit, évite cette étape : https://claude.com/marketplace/connectors/quizlet

Ne pas piloter le site Quizlet avec un navigateur, et ne jamais demander le mot de passe.

## 5. Rendre compte

Lien du jeu (s'il est fourni), nombre de cartes, source utilisée, points du cours non couverts. Rappeler de choisir sur Quizlet qui peut voir le jeu. Ne dire « créé sur Quizlet » que si le connecteur l'a confirmé.
