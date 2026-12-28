# GAME-001-F02 — Gagner ses points une seule fois

**Règles acceptées, non développées · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§6.1 et 15](../Cahier_de_charge.md) · [Barème](GAME-001-bareme.md) ·
[Réussites](EDU-002-reussite.md) · [Sauvegarde](USER-001-sauvegarde-locale.md).

**GAME-001-US02.** En tant qu'apprenant, je veux voir les points que je viens de gagner et
retrouver le même total après un rechargement ou un import, pour lui faire confiance.

**Périmètre.** Ce lot dit quand une réussite rapporte des points et comment l'annoncer. Les
valeurs viennent de `GAME-001-F01`, l'enregistrement de `USER-001-F02`, les badges de `F03`.

## Exemple : une leçon, plusieurs passages

L'élève a 310 points. Il a déjà réussi l'exercice de « Créer une arborescence ».

| Ce qu'il fait | Ce qu'il voit | Total |
| --- | --- | ---: |
| Il réussit le quiz | « Quiz réussi. Leçon terminée. 30 points gagnés. » | 340 |
| Il recharge la page | Rien de nouveau | 340 |
| Il réussit le quiz une seconde fois | « Quiz réussi. Vous l'aviez déjà réussi. » | 340 |
| Il importe une sauvegarde faite la veille sur le même appareil | « Cette sauvegarde n'ajoute rien : tout est déjà sur cet appareil. » | 340 |

Les 30 points sont les 20 du quiz et les 10 de la leçon.

## La règle

**Une réussite enregistrée compte une fois.** Le site ne garde ni total ni liste de
« points donnés ». Il compte les réussites enregistrées, une par nature (quiz, exercice, leçon,
projet) et par identifiant, puis applique le barème. Rejouer le même événement n'ajoute donc
rien : la réussite est déjà là. Une étape de projet n'est pas un exercice vérifié du barème :
elle ne rapporte rien (DEC-025).

| Événement | Points gagnés |
| --- | --- |
| Première réussite enregistrée d'un quiz ou d'un exercice vérifié | Oui |
| Leçon qui devient terminée, y compris grâce à un import ou à un nouveau catalogue | Oui, ceux de la leçon |
| Projet qui devient terminé, y compris grâce à un import ou à un nouveau catalogue | Oui, ceux du projet |
| Étape de projet réussie, projet non terminé | Non |
| Réussite du barème apportée par un import et absente de l'appareil | Oui |
| Rechargement, réimport, nouvelle réussite du même contenu, nouvelle version du contenu | Non |
| Exercice vérifié, devenu lecture, puis de nouveau vérifié, déjà réussi | Non |
| Même réussite dans deux onglets | Une seule fois |
| Réussite non enregistrée | Non, tant que l'enregistrement n'a pas réussi |
| Réussite non enregistrée, obtenue avant un effacement dans un autre onglet | Non : elle ne peut plus être enregistrée (`USER-001-F02`). Exception : stockage inaccessible depuis l'ouverture de la page (DEC-060) ; elle est alors enregistrée et compte une fois |
| Réussite obtenue après « Effacer ma progression » | Oui : tout est reparti de zéro |

**Identifiants.** Corriger un quiz ou un exercice garde son identifiant (EDU-002-F05). Un
nouvel identifiant désigne un nouveau contenu, qui rapporte de nouveau. Deux contrôles avant
publication évitent les erreurs :

- si l'identifiant d'une leçon publiée, de son quiz, de son exercice, d'un projet ou d'une de ses
  étapes change, la publication demande de confirmer que le contenu est vraiment nouveau ;
- un identifiant déjà publié n'est jamais réutilisé pour un autre contenu, même après un
  retrait : l'élève verrait « déjà réussi » et ne gagnerait rien.

## Annoncer les points

- **Avec la réussite.** Les points gagnés suivent la réussite dans le même bloc, sans fenêtre,
  en une seule somme par action. La suite à faire vient en dernier : « Quiz réussi. 20 points
  gagnés. Pour terminer la leçon, il reste l'exercice. »
- **Seulement s'ils sont gagnés.** Le site décide du gain pendant l'enregistrement, qui ne peut
  pas être interrompu par un autre onglet. Le second onglet affiche donc « Quiz réussi. Vous
  l'aviez déjà réussi. », sans points.
- **Enregistrement refusé.** « Non enregistré sur cet appareil. », sans parler de points : ils
  ne sont pas certains. « Réessayer » refait la décision à partir de ce qui est enregistré à
  cet instant :
  - avec un gain : « Enregistré sur cet appareil. 20 points gagnés. » ou, si la leçon devient
    terminée, « Enregistré sur cet appareil. Leçon terminée. 30 points gagnés. » ;
  - si la réussite était déjà acquise : « Enregistré sur cet appareil. Vous l'aviez déjà
    réussi. » ;
  - si elle est nouvelle mais vaut 0 au barème : « Enregistré sur cet appareil. »
- **Après un import.** « Sauvegarde ajoutée. 9 leçons terminées, dont 6 nouvelles. 240 points
  gagnés. » Le gain est la différence entre les totaux juste avant et juste après l'ajout,
  calculés dans la même opération avec le même barème. Les leçons absentes du catalogue sont
  comprises. Sans gain, le message ne parle pas de points.
- **Sans action de l'élève.** Si un nouveau catalogue termine une leçon, le total est juste dès
  l'ouverture. Si cette écriture est refusée, les points ne sont pas comptés et le site
  réessaie à la prochaine ouverture. Le message placé sous le titre de la leçon ne parle pas
  de points.
- **Barème à 0.** Aucune mention de points pour cette réussite. On écrit « 1 point gagné » au
  singulier.

### Clavier, lecteur d'écran et petit écran

- Le bloc reçoit le focus une fois le résultat de l'enregistrement connu, avec son contenu
  complet : score ou bilan, réussite, points ou refus, puis suite proposée. Il est lu une fois
  et n'est pas modifié ensuite sans action de l'élève, sauf dans les cas de `USER-001-F02`.
- Si l'attente se prolonge, « Enregistrement… » est affiché et annoncé une fois, sans déplacer
  le focus.
- Après « Réessayer », le message complet remplace celui du refus, reçoit le focus et est lu une
  fois. Un nouvel échec suit la règle de `USER-001-F02`.
- La seule animation est la coche de
  [EDU-002-F05](EDU-002-reussite.md) (DEC-058) ; elle suit le réglage « Animations ». À 360 px, le message passe à
  la ligne.

## Recette future

`GAME-001` → `GAME-001-F02` → `GAME-001-US02`. Critère de la WBS : le même événement rejoué ne
rapporte pas deux fois les points. Aucun de ces cas n'est encore développé ni exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| GAME-001-T04 : compter une réussite une fois | TEST-GAME-001-08 | État de l'exemple → suivre ses quatre étapes → messages et totaux de l'exemple. |
| GAME-001-T04 | TEST-GAME-001-09 | Quiz jamais réussi, ouvert dans deux onglets → le réussir dans les deux au même moment → un seul onglet annonce des points, l'autre « Vous l'aviez déjà réussi. » ; total augmenté une fois. Exercice dans l'un et quiz dans l'autre, au même moment → les 10 points de la leçon sont annoncés une seule fois. |
| GAME-001-T04 | TEST-GAME-001-10 | Exercice vérifié réussi → il devient lecture, puis de nouveau vérifié → le réussir → aucun point de plus. Quiz réussi en version 1 → réussir la version 2 → aucun point de plus. |
| GAME-001-T04 | TEST-GAME-001-11 | Quiz réussi, exercice vérifié non réussi → un catalogue en fait une lecture → ouvrir l'accueil → 10 points de plus ; recharger → même total. Écriture refusée → total inchangé ; rétablie, rouvrir → 10 points de plus, une fois. |
| GAME-001-T04 | TEST-GAME-001-12 | 340 points → exporter, effacer → aucun total. Réussir le quiz de la leçon 2, à exercice de lecture → 30 points. Importer → « 310 points gagnés », total 340. |
| GAME-001-T04 | TEST-GAME-001-17 | 340 points, deux onglets → effacer dans l'un, refaire dans l'autre, sans recharger, le quiz d'une leçon à exercice de lecture → « 30 points gagnés », total 30. Autre essai : réussite non enregistrée dans un onglet, effacer dans l'autre → « Réessayer » disparaît, aucun point annoncé ni compté. |
| GAME-001-T05 : annoncer le gain | TEST-GAME-001-13 | Leçon à exercice de lecture, écriture refusée → réussir le quiz → focus sur le bloc ; score et « Non enregistré » lus ensemble une fois, aucun point annoncé, total inchangé. « Réessayer », toujours refusé → focus sur le bouton, « Toujours non enregistré » annoncé une fois. Écriture rétablie, « Réessayer » → focus sur « Enregistré sur cet appareil. Leçon terminée. 30 points gagnés. », lu une fois. Autre essai : réussir le même quiz dans un autre onglet avant « Réessayer » → essai enregistré, « Vous l'aviez déjà réussi. », aucun point. |
| GAME-001-T05 | TEST-GAME-001-14 | Appareil : leçons 1 et 2 entièrement réussies, quiz de la leçon 8 réussi, 100 points. Fichier : état de l'exemple à 310 points → importer → « 240 points gagnés », total 340. Refaire en réussissant dans un autre onglet, avant de confirmer, le quiz d'une leçon à exercice de lecture absente du fichier → toujours 240 annoncés, total 370. Fichier qui n'apporte que des essais → aucun point mentionné. |
| GAME-001-T05 | TEST-GAME-001-15 | Clavier, lecteur d'écran, 360 px, « Très grande », « Toujours réduites », enregistrement ralenti → terminer une leçon par le quiz, puis une autre par l'exercice → « Enregistrement… » annoncé une fois, puis focus sur le bloc ; score ou bilan, réussite et points lus une fois, sans animation ; page non élargie ; Tab → « Leçon suivante ». |
| GAME-001-T06 : contrôler les identifiants | TEST-GAME-001-16 | Leçon publiée → remplacer l'identifiant de son quiz → publication suspendue jusqu'à confirmation. Changer l'identifiant de la leçon en gardant son quiz → même demande. Donner à un nouveau quiz l'identifiant d'un quiz retiré → publication refusée. Garder l'identifiant et augmenter la version → aucune question. |

## Décisions et hypothèses

**Déjà fixé :** réussite acquise une seule fois et seulement si elle est enregistrée (DEC-015) ;
total recalculé, enregistrement indivisible (DEC-018) ; import qui ajoute sans remplacer
(DEC-019) ; barème (DEC-021).

**Décidé ensuite (DEC-023) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Annoncer les points à la suite des messages de réussite et d'import, **ce qui complète DEC-015 et DEC-019** | L'élève voit aussitôt l'effet de sa réussite. | Montrer seulement le total sur l'accueil. |
| Une seule somme par action | Court et facile à lire. | Détailler quiz et leçon. |
| Ne pas annoncer les points d'une leçon terminée par un nouveau catalogue | L'élève n'a rien fait à cet instant ; le total est juste. | L'annoncer à l'ouverture. |
| Confirmer tout changement d'identifiant avant publication | Évite de donner deux fois des points pour une simple correction. | Se fier à la relecture. |
| Ne jamais réutiliser un identifiant publié | Un nouveau contenu paraîtrait déjà réussi. | Ne comparer qu'avec la dernière version publiée. |

**Revue spécialisée.** Aucun point bloquant. `ela-recompenses`, `ela-progression-locale` et
`ela-accessibilite` ont tous trois relevé une promesse de points parfois fausse en cas de refus :
elle a été retirée. Ils ont aussi fait préciser le calcul du gain à l'import, l'effacement dans
un autre onglet, les identifiants et le moment où le message est lu. Ces avis ne valent pas
validation humaine.

**Passation.**

- **`GAME-001-F03` :** annoncer un badge dans le même bloc, après les points.
- **`EDU-001` :** garder la liste de tous les identifiants déjà publiés et y comparer les nouveaux
  avant toute publication.

**Suite :** [GAME-001-F03](GAME-001-badges.md), badges.
