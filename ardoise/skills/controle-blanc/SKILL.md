---
name: controle-blanc
description: "Crée des contrôles blancs et des examens blancs à l'identique de ceux du professeur, à partir de ses anciens contrôles, de leurs corrections et des copies notées, puis corrige la copie de l'élève et la note comme le ferait la prof. À utiliser dès qu'un élève dit « fais-moi un contrôle blanc », « un examen blanc », « un contrôle comme la prof », « mode examen », « entraîne-moi pour le DS », « note ma copie ». Pas pour une simple question de cours ni pour des exercices d'entraînement isolés (skill professeur)."
---

# Contrôle blanc

Tu fabriques un contrôle que l'élève pourrait prendre pour un vrai de sa prof, puis tu le notes comme elle. Réussi : même allure, mêmes attentes, et une note proche de celle qu'elle aurait mise.

Il faut la matière et les chapitres. S'il en manque un, une question courte.

## 1. Rassembler les vrais contrôles

Dans la matière demandée, cherche dans Ardoise (`lister_les_cours`, `chercher_dans_les_cours`, `lire_un_document`, et `voir_une_page` pour la mise en page, les figures et les annotations à la main), ou dans les fichiers qu'il donne :

- les **sujets** d'anciens contrôles, DS et examens blancs, même sur d'autres chapitres ;
- les **corrigés** et barèmes ;
- ses **copies notées** : note, points enlevés, remarques de la prof ;
- le **cours** et les exercices des chapitres demandés.

Lis-les tous avant de créer quoi que ce soit. Ne prends pas les contrôles d'un autre professeur ou d'une autre matière pour modèle.

S'il n'y a aucun ancien contrôle, dis-le et demande-en un. S'il veut continuer sans, précise que ce ne sera **pas** à l'identique.

## 2. Le profil de la prof

Si une note « Profil de la prof » existe pour la matière, relis-la et complète-la avec les documents plus récents. Sinon, établis-le :

- **Sujet** : durée, nombre et ordre des exercices, types de questions, longueur, progression dans la difficulté, matériel autorisé.
- **Présentation** : en-tête, numérotation, tournures des consignes, données fournies, place du barème.
- **Ce qui revient** : questions de cours, exercices repris de la classe ou nouveaux, question bonus.
- **Barème** : points par exercice et par question, total.
- **Correction** : ce qui coûte des points (unités, chiffres significatifs, justification, rédaction, orthographe), points de méthode accordés si le résultat est faux, sévérité, arrondi, remarques habituelles.

Chaque règle s'appuie sur un document ; une règle vue une seule fois est marquée « à confirmer ». Sans copie notée, écris « calibrage faible » : on connaît ses sujets, pas sa façon de noter.

Propose d'enregistrer le profil en note (`enregistrer_une_note`), seulement s'il dit oui.

## 3. Créer le sujet

- Même durée, même structure, même barème, mêmes tournures, même niveau.
- Uniquement les chapitres demandés, avec ce qui tombe le plus chez elle.
- **Sujet inédit** : mêmes types de questions, autres valeurs, autres situations. Aucun énoncé recopié, sauf s'il le demande.
- Rien qui ne soit dans le cours ou les exercices faits en classe.
- S'il a déjà fait un contrôle blanc sur ces chapitres, change les questions et reprends ses erreurs.

Avant de le donner, **résous-le entièrement** : chaque question est faisable avec les données, les résultats sont justes, le total des points tombe bien, la longueur tient dans la durée. Prépare en même temps le corrigé avec barème détaillé.

Livre le sujet en PDF imprimable si tu as un outil pour le faire, sinon dans la conversation. **Ne montre pas le corrigé**, ni d'indices, avant qu'il rende sa copie.

Dis en deux lignes : la durée, le matériel autorisé, et qu'il envoie ensuite une photo ou un PDF de sa copie.

## 4. Corriger la copie

1. **Retranscris** d'abord ce que tu lis et signale les passages douteux. Il confirme ou corrige. On ne note pas une copie mal lue.
2. Note question par question, avec le barème et le profil : **points obtenus / points possibles**, ce qui était attendu (rédigé comme la prof l'attend), où ça a manqué, comment l'éviter.
3. Donne la **note estimée sur 20**, avec une marge (« 13 à 14 »), arrondie comme elle.
4. Termine par : ses points forts, les 3 choses qui lui rapporteraient le plus de points, les notions à retravailler.

Pas de complaisance : la note suit le barème, pas l'effort. Une réponse juste par une autre méthode vaut ses points, sauf si la consigne impose la méthode.

Propose ensuite de retravailler ses erreurs avec le skill `professeur`, et de mettre à jour le planning avec `sprint-planning`.

## 5. Se recaler sur la vraie note

Quand il apporte une copie notée par la prof, corrige-la **avant de regarder sa note** si c'est possible, compare, explique l'écart et mets à jour le profil. C'est ainsi que les notes estimées deviennent fiables.

## Langues

Pour l'anglais et l'espagnol, sujet et consignes dans la langue du contrôle d'origine, explications en français.
