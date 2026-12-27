# EDU-002-F05 — Reconnaître une réussite, une seule fois

Phase documentaire 2 · **Règles acceptées, non développées** · Priorité Must · MVP.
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

**Chaque date garde aussi son jour local** (DEC-050) : le jour affiché par l'appareil à cet instant. Un voyage
ne change donc pas les jours passés.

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

**Une seule fois.** La clé d'une réussite est sa nature et l'identifiant stable
du contenu. Refaire un quiz déjà réussi crée un résultat de tentative, mais ne
change pas l'acquis enregistré sur cet appareil et ne donne pas de nouveaux XP.

**Réunir deux sauvegardes.** L'historique et les acquis ont deux règles distinctes :

- Historique du quiz : garder une entrée par identifiant de **tentative**. Deux
  entrées identiques avec le même identifiant n'en font qu'une ; deux identifiants
  différents restent deux essais. Si le même identifiant porte deux résultats différents, date, jour local et
  questions fausses compris, refuser l'import entier, expliquer le conflit et garder les données
  locales intactes.
- Acquis enregistrés indépendamment pour la même clé : garder l'enregistrement
  de la **plus petite version de contenu réussie** (versions entières croissantes).
  À version égale, ou pour une leçon qui n'a pas de version dans l'acquis, garder
  la plus ancienne date déclarée (instant enregistré en UTC ; le jour affiché est le jour local enregistré). À
  date égale, garder le jour local le plus ancien. Date et jour local
  accompagnent l'enregistrement retenu ; on
  ne prend pas la date d'une version et le numéro d'une autre.

Le même départage s'applique à deux écritures concurrentes. Il donne le même
acquis quel que soit le sens de fusion, sans prétendre retrouver l'ordre réel
des actions sur des appareils aux horloges différentes. Aucune date ne peut
annuler une réussite.

**Jamais retirée.** Un échec, une nouvelle version ou un changement de seuil ne retire
rien.

**Enregistrée, puis acquise.** Une réussite qui n'a pas pu être enregistrée est affichée
avec la mention « Non enregistré sur cet appareil ». Elle est perdue au rechargement,
ne donne droit à aucune récompense et pourra se produire de nouveau. Une leçon n'est
enregistrée comme terminée que si les réussites nécessaires le sont aussi.

**Terminer la leçon dès que tout est acquis.** Après une réussite, un import
ou l'activation d'un nouveau catalogue (même en cache), appliquer les conditions
du catalogue actif aux acquis enregistrés. Enregistrer une seule fois les leçons
nouvellement terminées, puis en déduire progression, XP et badges **avant** de
présenter le tableau de bord. Il n'est pas nécessaire de rouvrir chaque leçon.
À l'ouverture d'une leçon ou du tableau de bord, rattraper aussi une écriture
précédemment refusée. Si le stockage refuse toujours l'écriture, afficher
« Non enregistré sur cet appareil » et ne pas annoncer de récompense acquise.

**Sur l'appareil.** Une réussite sert à la progression locale. Elle n'est envoyée à
aucun serveur dans le MVP.

### Quand le contenu change

L'auteur garde le même identifiant quand il corrige un quiz ou un exercice.

| Changement | Leçon déjà terminée | Leçon pas encore terminée |
| --- | --- | --- |
| Nouvelle version du quiz ou de l'exercice | Reste terminée | Les réussites déjà acquises comptent toujours. |
| L'exercice de lecture devient un exercice vérifié | Reste terminée ; le nouvel exercice est proposé | Il faut aussi réussir cet exercice. |
| L'exercice vérifié devient un exercice de lecture | Reste terminée | Si le quiz est déjà réussi, la leçon se termine dès la prise en compte du nouveau catalogue, même depuis le tableau de bord. |

### Ce que voit l'apprenant

| Situation | Message | Suite proposée |
| --- | --- | --- |
| Exercice réussi, quiz à faire | « Exercice réussi. Pour terminer la leçon, il reste le quiz. » | « Aller au quiz » |
| Quiz réussi, exercice à faire | « Quiz réussi. Pour terminer la leçon, il reste l'exercice. » | « Aller à l'exercice » |
| Étape déjà réussie, leçon inachevée | « Quiz réussi. Vous l'aviez déjà réussi. Pour terminer la leçon, il reste l'exercice. » | « Aller à l'exercice », ou « Aller au quiz » dans le cas inverse |
| Dernière étape réussie | « Quiz réussi. Leçon terminée. » ou « Exercice réussi. Leçon terminée. » | « Leçon suivante », ou « Retour au plan » si aucune leçon suivante n'est publiée |
| Leçon terminée à l'ouverture | « Leçon terminée. Tout ce qu'elle demande est acquis. » | La même |

**Projet à la suite.** Quand la leçon terminée est celle que suit un projet publié, un second lien
vient après la suite proposée : « Projet : Découvrir un système » (DEC-026,
[PROJ-001-F03](PROJ-001-regles-communes.md)).

**Annoncer sans interrompre.** Le message s'affiche dans la page, sans fenêtre à fermer.
Il suit le score et les objectifs à revoir, ou le bilan. Si une même action
produit deux réussites, un seul message les annonce. À l'ouverture d'une leçon, il se
place sous le titre. Une seule animation : une coche qui se dessine quand l'élève vient de réussir
un quiz ou un exercice pour la première fois et que la réussite est enregistrée
([identité visuelle](../03_UX_UI/identite-visuelle.md), DEC-058). Une seule coche par message.
Rien ne s'anime à l'ouverture d'une page, après un import ou après un refus
d'enregistrement, même si « Réessayer » aboutit ensuite. La coche ne porte aucune
information ; elle reste fixe si l'appareil, ou le réglage « Animations » du site
(DEC-020), demande de réduire les animations.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Hors connexion | Les réussites se produisent et s'enregistrent de la même façon. |
| Même quiz réussi dans deux onglets | Deux résultats de tentative, un seul acquis. Si deux acquis ont été enregistrés indépendamment, appliquer le départage version, puis date, puis jour local. |
| Date de l'appareil fausse | La réussite reste valable : l'horloge ne fixe ni la version retenue ni le droit à la récompense. |
| Ancienne sauvegarde importée | Réunir les historiques et les acquis selon leurs clés respectives (`USER-001-F03`). Réimporter la même sauvegarde ne crée ni tentative, ni réussite, ni récompense supplémentaire. |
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
| EDU-002-T21 | TEST-EDU-002-55 | Quiz enregistré, exercice vérifié non réussi ; un nouveau catalogue en fait une lecture, mais l'enregistrement de la leçon est refusé → ouvrir deux fois la leçon, enregistrement rétabli → terminée une seule fois, message sous le titre à la première ouverture. |
| EDU-002-T21 | TEST-EDU-002-58 | Leçon 8 ouverte dans deux onglets → réussir l'exercice dans l'un, puis le quiz dans l'autre → leçon terminée dès la seconde réussite, une seule fois. |
| EDU-002-T21 | TEST-EDU-002-59 | Quiz réussi sur un appareil, exercice sur un autre → importer la sauvegarde du second dans le premier → leçon terminée aussitôt et signalée après l'import, sans message à l'ouverture. |
| EDU-002-T22 : ne pas compter deux fois | TEST-EDU-002-48 | Leçon terminée → refaire le quiz à 3 sur 3, recharger, le refaire à 1 sur 3 → première date et première version conservées, leçon toujours terminée. |
| EDU-002-T22 | TEST-EDU-002-49 | Même version du quiz ouverte dans deux onglets → la réussir dans chacun → deux résultats distincts ; si deux acquis concurrents sont écrits, un seul est conservé, avec la plus ancienne date déclarée. |
| EDU-002-T22 | TEST-EDU-002-50 | Leçon témoin, enregistrement refusé → réussir le quiz → mention « Non enregistré sur cet appareil ». Recharger → ni quiz ni leçon acquis. Enregistrement rétabli, réussir → chaque réussite enregistrée une fois. |
| EDU-002-T22 | TEST-EDU-002-56 | Exercice réussi → le recommencer, le réussir de nouveau, puis échouer → première date et première version conservées. |
| EDU-002-T23 : conserver les acquis quand le contenu change | TEST-EDU-002-51 | Quiz réussi en version 1 → publier la version 2 et la réussir → une seule réussite, avec la première date et la version 1. |
| EDU-002-T23 | TEST-EDU-002-52 | L'exercice de lecture devient vérifié → ouvrir la leçon déjà terminée → elle le reste. Avec un apprenant qui n'avait pas réussi le quiz → quiz et exercice sont demandés. |
| EDU-002-T23 | TEST-EDU-002-53 | Quiz réussi, exercice vérifié non réussi → l'exercice devient une lecture, ouvrir la leçon deux fois → leçon terminée une seule fois. |
| EDU-002-T23 | TEST-EDU-002-57 | Leçon terminée → la retirer du catalogue, puis ouvrir la progression → réussite conservée, sans lien. |
| EDU-002-T22 | TEST-EDU-002-60 | Deux essais distincts à 2/3, dont un déjà présent localement → importer deux fois la même sauvegarde contenant les deux → exactement deux essais, aucun nouvel acquis ni XP. |
| EDU-002-T22 | TEST-EDU-002-63 | Une sauvegarde contient d'abord un nouvel essai valide, puis un essai dont l'ID existe localement avec un autre score, puis, dans un second essai, avec le même score mais une autre question fausse → importer → message de conflit et import refusé en entier : le nouvel essai est absent ; historique, acquis, leçons terminées, XP et badges restent inchangés. |
| EDU-002-T23 | TEST-EDU-002-61 | Dernière leçon manquante du premier module : quiz acquis, exercice vérifié non réussi → hors connexion, activer le catalogue déjà en cache qui transforme cet exercice en lecture ; consulter uniquement le tableau de bord → leçon terminée, 10 XP de leçon et First Boot, pas de nouveaux XP de quiz. Recharger → aucun gain supplémentaire. |
| EDU-002-T22 | TEST-EDU-002-62 | Même quiz acquis sur A en v1 le 10 juin et sur B en v2 datée du 1er juin → fusionner A avec B et B avec A, depuis les mêmes états initiaux → dans les deux sens, un acquis v1 daté du 10, sans cumul de récompenses. Refaire avec des dates identiques → toujours v1 ; même version et même date, jours locaux différents → le jour le plus ancien, dans les deux sens ; à version identique et dates différentes → date la plus ancienne. |
| EDU-002-T24 : annoncer une réussite | TEST-EDU-002-54 | Clavier, lecteur d'écran, 360 px, animations réduites → terminer une leçon par le quiz, puis une autre par l'exercice → score ou bilan et message lus une seule fois, aucune animation, « Leçon suivante » accessible ensuite. Ouvrir une leçon qui se termine à l'ouverture → focus inchangé, message lisible sous le titre. |

## Ce qui est décidé, ce qui peut changer

**Fixé auparavant :** ce qui termine une leçon, et une récompense unique par identifiant
stable (DEC-009) ; une réussite jamais retirée (DEC-008, DEC-011) ; la réussite d'un
exercice transmise à la progression (DEC-011).

**Décidé ensuite (DEC-015) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Une leçon terminée le reste si son exercice devient vérifié | On ne reprend pas un acquis ; même logique que pour le badge First Boot (DEC-009). | Rouvrir la leçon et demander le nouvel exercice. |
| Le site réévalue les acquis après un import ou une mise à jour du catalogue, avant d'afficher la progression | Le tableau de bord est juste sans rouvrir la leçon. La consultation seule ne remplit aucun critère (DEC-009). | Attendre la réouverture de chaque leçon. |
| Seule une réussite enregistrée donne droit à une récompense | Évite de compter deux fois après un enregistrement refusé. | Afficher des points provisoires jusqu'à la fermeture. |
| En cas de doublon indépendant, version la plus petite puis date déclarée la plus ancienne | Le résultat de la fusion ne dépend pas du sens de l'import ; la date reste indicative pour `GAME-003`. | Essayer de reconstituer une chronologie réelle sans horloge commune. |
| Annonce dans la page, sans fenêtre ni animation obligatoire | Le score et les explications restent lisibles. | Une fenêtre de félicitations. |

## Passation

- **Revue spécialisée :** `ela-progression-locale` a relu les règles de fusion et de mise à jour du catalogue.
  Les cas 60 à 63 distinguent réimport, conflit, changement hors ligne et horloges divergentes. Ce sont des
  critères pour `USER-001` et `GAME-001`, pas des tests de l'application déjà exécutés.
- **`USER-001` :** enregistrer chaque réussite et chaque résultat de quiz ; réunir deux
  sauvegardes, badges compris ; traiter les écritures venant de deux onglets ; dire
  après un import quelles leçons sont désormais terminées.
- **`GAME-001` :** attribuer les 20 XP du quiz et les 10 XP de la leçon (DEC-009) à
  partir des réussites enregistrées. Pour First Boot, comparer les leçons terminées au
  catalogue, puis enregistrer le badge pour qu'une leçon ajoutée ne le retire pas.
  Après un import, recalculer les points à partir des réussites, sans additionner les
  totaux. Effacer ensemble réussites, points et badges. « Exercice réussi » rapporte
  20 points ([barème](GAME-001-bareme.md), DEC-021).

Les cinq fonctions `EDU-002` de la WBS sont rédigées. Le
[format de leçon](EDU-002-lecon.md) (`F01`) reste à accepter.

Prochain lot : `LAB-001-F01`, système de fichiers du terminal simulé.
