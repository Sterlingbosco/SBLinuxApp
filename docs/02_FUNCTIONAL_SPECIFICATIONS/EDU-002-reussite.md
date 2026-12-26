# EDU-002-F05 — Reconnaître une réussite, une seule fois

Phase documentaire 2 · **Proposition à relire** · Priorité Must · MVP.
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Décisions](../00_PROJECT_AUDIT.md) ·
[Cahier §6.1](../Cahier_de_charge.md) · [Règles du quiz](EDU-002-quiz.md) ·
[Règles de l'exercice](EDU-002-exercice.md).

**EDU-002-US05.** En tant que débutant qui vient de réussir, je veux le voir aussitôt
et savoir ce qu'il me reste à faire dans la leçon, sans jamais perdre ce que j'ai
acquis. Refaire un quiz pour réviser ne doit ni me pénaliser, ni compter deux fois.

**Périmètre.** Ce lot définit les trois réussites d'une leçon, le moment où chacune se
produit et ce que voit l'apprenant. L'enregistrement et l'import relèvent de
`USER-001` ; les points et les badges, de `GAME-001`.

## Consulter, essayer, réussir

| | Exemples | Ce qui en reste |
| --- | --- | --- |
| **Consulter** | Faire défiler la leçon, lire un corrigé, faire un exercice de lecture | Aucune réussite |
| **Essayer** | Envoyer un quiz sous le seuil, vérifier un exercice incomplet, ouvrir un indice | Aucune réussite, aucune pénalité |
| **Réussir** | Atteindre le seuil du quiz ou tous les critères de l'exercice | Une réussite, acquise dès la première fois |

**Résultat ou réussite ?** Un quiz transmet un **résultat** à chaque envoi, et un
exercice à chaque essai réussi. Seul le premier résultat réussi devient une
**réussite**. Les points et les badges dépendent des réussites enregistrées, jamais du
nombre de résultats.

## Les trois réussites d'une leçon

| Réussite | Quand se produit-elle ? | Ce qu'elle contient |
| --- | --- | --- |
| **Quiz réussi** | Au premier envoi qui atteint le seuil | Identifiant et version du quiz, date de l'appareil |
| **Exercice réussi** | À la première vérification où tous les critères sont atteints | Identifiant et version de l'exercice, date de l'appareil |
| **Leçon terminée** | Quand son quiz est réussi, ainsi que son exercice s'il est vérifié (DEC-009) | Identifiant de la leçon, date de l'appareil |

L'ordre et les jours n'ont pas d'importance. Une réussite ne contient ni les réponses,
ni les commandes, ni le nombre d'essais.

## Exemple : la leçon 8, sur deux jours

Cette leçon a un exercice dans le terminal et un quiz de trois questions.

| Ce que fait l'apprenant | Réussites produites | Ce qu'il lit |
| --- | --- | --- |
| Il ouvre la leçon et lit le corrigé de l'exercice | Aucune | Le corrigé |
| Il recommence l'exercice et atteint tous les critères | Exercice réussi | « Exercice réussi. Pour terminer la leçon, il reste le quiz. » |
| Il envoie le quiz, 2 sur 3 | Aucune | Le score et les explications |
| Le lendemain, il obtient 3 sur 3 | Quiz réussi, puis leçon terminée | « Quiz réussi. Leçon terminée. » |
| Il refait le quiz pour réviser, 3 sur 3 | Aucune : déjà acquis | « Quiz réussi. Vous l'aviez déjà réussi. » |
| Il le refait encore, 1 sur 3 | Aucune, et rien n'est retiré | « 1 sur 3. Votre réussite est conservée. » |

La leçon témoin a un exercice de lecture : réussir son quiz suffit à la terminer.

## Règles

### Ce qui est acquis

**Une seule fois.** Il n'existe qu'une réussite par nature et par identifiant.
Recommencer, recharger la page, réimporter une sauvegarde ou réussir une nouvelle
version n'en crée pas une autre : la première date et la première version sont
conservées.

**Jamais retirée.** Un échec, une nouvelle version ou un changement de seuil ne retire
rien.

**Enregistrée, puis acquise.** Une réussite qui n'a pas pu être enregistrée est affichée
avec la mention « Non enregistré sur cet appareil ». Elle est perdue au rechargement,
ne donne droit à aucune récompense et pourra se produire de nouveau. Une leçon n'est
enregistrée comme terminée que si les réussites nécessaires le sont aussi.

**Terminer la leçon dès que tout est acquis.** Après chaque réussite, après un import et
à l'ouverture de la leçon, le site relit les réussites enregistrées. Si la leçon n'est
pas terminée alors que tout ce qu'elle demande est acquis, elle se termine, une seule
fois. Ouvrir la leçon ne fait que le constater. Sans cette règle, un apprenant qui a
réussi le quiz sur un appareil et l'exercice sur un autre resterait bloqué.

**Sur l'appareil.** Une réussite sert à la progression locale. Elle n'est envoyée à
aucun serveur dans le MVP.

### Quand le contenu change

L'auteur garde le même identifiant quand il corrige un quiz ou un exercice.

| Changement | Leçon déjà terminée | Leçon pas encore terminée |
| --- | --- | --- |
| Nouvelle version du quiz ou de l'exercice | Reste terminée | Les réussites déjà acquises comptent toujours. |
| L'exercice de lecture devient un exercice vérifié | Reste terminée ; le nouvel exercice est proposé | Il faut aussi réussir cet exercice. |
| L'exercice vérifié devient un exercice de lecture | Reste terminée | Si le quiz est déjà réussi, la leçon se termine à la prochaine ouverture. |

### Ce que voit l'apprenant

| Situation | Message | Suite proposée |
| --- | --- | --- |
| Exercice réussi, quiz à faire | « Exercice réussi. Pour terminer la leçon, il reste le quiz. » | « Aller au quiz » |
| Quiz réussi, exercice à faire | « Quiz réussi. Pour terminer la leçon, il reste l'exercice. » | « Aller à l'exercice » |
| Étape déjà réussie, leçon inachevée | « Quiz réussi. Vous l'aviez déjà réussi. Pour terminer la leçon, il reste l'exercice. » | « Aller à l'exercice », ou « Aller au quiz » dans le cas inverse |
| Dernière étape réussie | « Quiz réussi. Leçon terminée. » ou « Exercice réussi. Leçon terminée. » | « Leçon suivante », ou « Retour au plan » si aucune leçon suivante n'est publiée |
| Leçon terminée à l'ouverture | « Leçon terminée. Tout ce qu'elle demande est acquis. » | La même |

**Annoncer sans interrompre.** Le message s'affiche dans la page, sans fenêtre à fermer
: après le score et les objectifs à revoir, ou après le bilan. Si une même action
produit deux réussites, un seul message les annonce. À l'ouverture d'une leçon, il se
place sous le titre. Une animation est facultative ; elle ne porte aucune information
et disparaît si l'appareil demande de réduire les animations.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Hors connexion | Les réussites se produisent et s'enregistrent de la même façon. |
| Même quiz réussi dans deux onglets | Une seule réussite est conservée, avec la date la plus ancienne et sa version. |
| Date de l'appareil fausse | La réussite reste valable : la date est une information, pas une condition. |
| Ancienne sauvegarde importée | Les réussites des deux côtés sont réunies. Pour un doublon, la date la plus ancienne est gardée avec sa version (`USER-001-F03`). |
| L'apprenant efface sa progression | Il repart de zéro, et une réussite peut de nouveau se produire. Un autre onglet resté ouvert ne rétablit pas les anciens acquis (`USER-001-F02`). |
| Leçon retirée du catalogue | La réussite est conservée, sans lien vers la leçon. |
| Clavier et lecteur d'écran | Le score, ou le bilan, et le message forment un seul bloc : il reçoit le focus et est lu une seule fois. À l'ouverture d'une leçon, le focus ne bouge pas et le message n'est pas annoncé automatiquement ; il est lu à sa place, sous le titre. |
| Écran de 360 px | Dans l'ordre : score et objectifs à revoir, message, suite proposée, explications, « Recommencer ». |

## Recette future

Aucun de ces cas n'est encore développé ni exécuté. Tous portent sur l'exigence
`EDU-002`, fonction `EDU-002-F05`, histoire `EDU-002-US05`. Critère de la WBS :
distinguer consultation, tentative et validation.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| EDU-002-T21 : reconnaître une première réussite | TEST-EDU-002-45 | Leçon témoin, aucun acquis → réussir le quiz → quiz réussi, puis leçon terminée, une fois chacun, avec un seul message. |
| EDU-002-T21 | TEST-EDU-002-46 | Leçon 8, aucun acquis → réussir l'exercice, fermer, réussir le quiz le lendemain → « il reste le quiz » avec son lien, puis leçon terminée. Même essai en commençant par le quiz → « il reste l'exercice » avec son lien, puis leçon terminée. |
| EDU-002-T21 | TEST-EDU-002-47 | Leçon 8, aucun acquis → faire défiler la leçon, lire les corrigés, ouvrir un indice, envoyer un quiz à 2 sur 3 → aucune réussite. |
| EDU-002-T21 | TEST-EDU-002-55 | Quiz et exercice enregistrés, mais enregistrement de la leçon refusé → ouvrir deux fois la leçon, enregistrement rétabli → terminée une seule fois, message sous le titre à la première ouverture. |
| EDU-002-T21 | TEST-EDU-002-58 | Leçon 8 ouverte dans deux onglets → réussir l'exercice dans l'un, puis le quiz dans l'autre → leçon terminée dès la seconde réussite, une seule fois. |
| EDU-002-T21 | TEST-EDU-002-59 | Quiz réussi sur un appareil, exercice sur un autre → importer la sauvegarde du second dans le premier → leçon terminée aussitôt et signalée après l'import, sans message à l'ouverture. |
| EDU-002-T22 : ne pas compter deux fois | TEST-EDU-002-48 | Leçon terminée → refaire le quiz à 3 sur 3, recharger, le refaire à 1 sur 3 → première date et première version conservées, leçon toujours terminée. |
| EDU-002-T22 | TEST-EDU-002-49 | Même quiz ouvert dans deux onglets → le réussir dans chacun → deux résultats transmis, une seule réussite, avec la date la plus ancienne. |
| EDU-002-T22 | TEST-EDU-002-50 | Leçon témoin, enregistrement refusé → réussir le quiz → mention « Non enregistré sur cet appareil ». Recharger → ni quiz ni leçon acquis. Enregistrement rétabli, réussir → chaque réussite enregistrée une fois. |
| EDU-002-T22 | TEST-EDU-002-56 | Exercice réussi → le recommencer, le réussir de nouveau, puis échouer → première date et première version conservées. |
| EDU-002-T23 : conserver les acquis quand le contenu change | TEST-EDU-002-51 | Quiz réussi en version 1 → publier la version 2 et la réussir → une seule réussite, avec la première date et la version 1. |
| EDU-002-T23 | TEST-EDU-002-52 | L'exercice de lecture devient vérifié → ouvrir la leçon déjà terminée → elle le reste. Avec un apprenant qui n'avait pas réussi le quiz → quiz et exercice sont demandés. |
| EDU-002-T23 | TEST-EDU-002-53 | Quiz réussi, exercice vérifié non réussi → l'exercice devient une lecture, ouvrir la leçon deux fois → leçon terminée une seule fois. |
| EDU-002-T23 | TEST-EDU-002-57 | Leçon terminée → la retirer du catalogue, puis ouvrir la progression → réussite conservée, sans lien. |
| EDU-002-T24 : annoncer une réussite | TEST-EDU-002-54 | Clavier, lecteur d'écran, 360 px, animations réduites → terminer une leçon par le quiz, puis une autre par l'exercice → score ou bilan et message lus une seule fois, aucune animation, « Leçon suivante » accessible ensuite. Ouvrir une leçon qui se termine à l'ouverture → focus inchangé, message lisible sous le titre. |

## Ce qui est décidé, ce qui peut changer

**Fixé auparavant :** ce qui termine une leçon, et une récompense unique par identifiant
stable (DEC-009) ; une réussite jamais retirée (DEC-008, DEC-011) ; la réussite d'un
exercice transmise à la progression (DEC-011).

**Hypothèses réversibles, à confirmer par le mainteneur :**

| Hypothèse | Pourquoi | Autre choix possible |
| --- | --- | --- |
| Une leçon terminée le reste si son exercice devient vérifié | On ne reprend pas un acquis ; même logique que pour le badge First Boot (DEC-009). | Rouvrir la leçon et demander le nouvel exercice. |
| Le site termine une leçon à l'ouverture ou après un import si tout est déjà acquis | L'apprenant n'est jamais bloqué. L'ouverture seule ne suffit toujours pas (DEC-009). | Attendre que l'apprenant réussisse de nouveau le quiz. |
| Seule une réussite enregistrée donne droit à une récompense | Évite de compter deux fois après un enregistrement refusé. | Afficher des points provisoires jusqu'à la fermeture. |
| La date de l'appareil est conservée | Elle servira à la reprise et à la régularité (`GAME-003`). | Ne garder aucune date. |
| Annonce dans la page, sans fenêtre ni animation obligatoire | Le score et les explications restent lisibles. | Une fenêtre de félicitations. |

## Passation

- **`USER-001` :** enregistrer chaque réussite et chaque résultat de quiz ; réunir deux
  sauvegardes, badges compris ; traiter les écritures venant de deux onglets ; dire
  après un import quelles leçons sont désormais terminées.
- **`GAME-001` :** attribuer les 20 XP du quiz et les 10 XP de la leçon (DEC-009) à
  partir des réussites enregistrées. Pour First Boot, comparer les leçons terminées au
  catalogue, puis enregistrer le badge pour qu'une leçon ajoutée ne le retire pas.
  Après un import, recalculer les points à partir des réussites, sans additionner les
  totaux. Effacer ensemble réussites, points et badges. Décider si « Exercice réussi »
  rapporte des points : le cahier prévoit 40 XP pour un TP, sans dire si un exercice de
  leçon en est un.

Les cinq fonctions `EDU-002` de la WBS sont rédigées. Le
[format de leçon](EDU-002-lecon.md) (`F01`) et ce document restent à accepter.

Prochain lot : `LAB-001-F01`, système de fichiers du terminal simulé.
