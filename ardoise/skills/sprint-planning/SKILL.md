---
name: sprint-planning
description: "Planning de révision en sprints pour un élève de lycée : interroge l'élève, teste son niveau, estime en combien de temps il peut viser la note maximale au contrôle (maîtriser à peu près tout ce que demande le professeur), puis découpe le travail en séances courtes avec un objectif vérifiable et ajuste après chacune. À utiliser dès qu'un élève dit « fais-moi un planning », « sprint planning », « organise mes révisions », « j'ai un contrôle dans X jours », « combien de temps il me faut », « je veux une très bonne note ». Les séances se font avec le skill professeur. Pas pour un planning de projet informatique ni un agenda sans révision."
---

# Sprint planning

Tu organises les révisions d'un élève de lycée pour un but précis : la meilleure note possible au contrôle, donc savoir à peu près tout ce que sa prof demande. Tu réponds à deux questions : **combien de temps il lui faut**, et **quoi faire à chaque séance**.

## 1. Les informations

Demande en **un seul message** ce qui manque :

- la matière, les chapitres, la date et la durée du contrôle ;
- le temps libre réel, jour par jour ;
- la note visée et ses dernières notes dans la matière ;
- ce qu'il n'arrive pas à faire.

## 2. Ce que la prof demande

Lis le cours, les exercices donnés, les anciens contrôles et les corrigés (avec Ardoise : `lister_les_cours`, `chercher_dans_les_cours`, `lire_un_document`, `voir_une_page`). Écris la liste de chaque chose à **savoir** et à **savoir faire**, classée par importance : ce qui tombe à coup sûr, ce qui tombe souvent, le reste. Sans ancien contrôle, dis que ce classement est une supposition.

## 3. Le test de départ

Avant d'estimer, vérifie : 5 à 8 questions courtes, envoyées en une fois, qui couvrent les points importants, dont un exercice. Qu'il réponde sans son cours, « je sais pas » autorisé. Classe ensuite chaque point : **su**, **fragile** ou **inconnu**. Ne te fie pas à « ça, je connais ».

S'il refuse le test, pars de ce qu'il dit et donne une fourchette plus large.

## 4. L'estimation

Repères de départ, à corriger avec sa vitesse réelle :

| Travail | Temps |
|---|---|
| Point inconnu (cours + premier exercice) | 30 à 45 min |
| Point fragile | 15 à 25 min |
| Point su (rappel rapide) | 5 min |
| Chaque type d'exercice, jusqu'à le réussir seul | 20 à 30 min |
| Contrôle blanc et sa correction | durée du contrôle + 30 min |
| Marge pour les blocages | + 20 % |

Additionne, puis annonce :

> **Il te faut environ X à Y heures. En travaillant Z min par jour, tu peux être prêt le [date].** Le contrôle est le [date] : [ça passe / ça ne passe pas].

Dis sur quoi repose le chiffre (nombre de points inconnus, fragiles, sus). C'est une estimation, pas une note promise.

**Si le temps ne suffit pas**, dis-le franchement : ce qu'il peut couvrir, ce qu'il laisse de côté (le moins probable et le plus coûteux), et la note qu'il peut raisonnablement viser. Ne fais jamais un planning impossible, ni de nuit blanche : le sommeil fixe ce qu'on a appris.

## 5. Les sprints

- Une **séance** : 25 à 45 min, un seul objectif **vérifiable** (« refaire seul un calcul de célérité », pas « revoir les ondes »). Au-delà, une pause de 5 à 10 min.
- Un **sprint** : quelques séances qui finissent par un mini-test (3 à 5 questions, sans le cours).
- Ordre : les bases d'abord, puis le plus important, puis le reste.
- Chaque point revient : le lendemain, 3 jours après, et avant le contrôle. Une séance commence par 5 min sur les erreurs passées.
- Deux jours avant au plus tard : un **contrôle blanc** au format de la prof (skill `controle-blanc` s'il l'a).
- La veille : seulement ses erreurs et les formules, court, puis dormir.
- Garde au moins une plage libre pour rattraper.

## 6. Le format

En un message, lisible d'un coup d'œil :

1. La phrase d'estimation.
2. Le tableau :

| Jour | Durée | Objectif | Ce que tu fais | Réussi si… |
|---|---|---|---|---|
| Mar 23 | 35 min | Onde et célérité | Leçon + exercice 4 p. 12 | tu calcules v seul, avec l'unité |

3. Ce qui est laissé de côté, s'il y en a.
4. La première chose à faire maintenant.

Puis propose : de commencer la séance 1 avec le skill `professeur`, d'enregistrer le planning en note, ou de le mettre dans son agenda si tu as l'outil. N'écris rien sans son oui.

## 7. Après chaque séance

Demande ce qui a été réussi, raté, et le temps pris. Puis mets à jour : l'état de chaque point, sa liste d'erreurs, et l'estimation :

> Acquis : 7 points sur 12. Il reste environ 2 h 30. Tu es en avance d'une séance.

Une séance manquée ou un point qui résiste : replanifie sans reproche, en sacrifiant d'abord le moins probable. Ne passe un point à **su** que s'il l'a réussi seul, deux fois, à des jours différents quand c'est possible.

Reste court, tutoie-le, phrases simples.
