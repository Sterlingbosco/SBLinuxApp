# EDU-002-F02 — Répondre à un quiz, comprendre, recommencer

Phase documentaire 2 · **Règles acceptées, non développées** · Priorité Must · MVP.
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Décisions DEC-008 à DEC-012, DEC-050,
DEC-051 et DEC-057](../00_PROJECT_AUDIT.md) ·
[Format d'une leçon](EDU-002-lecon.md) · [Quiz de la leçon témoin](exemples/lecture-temperature.md).

**EDU-002-US02.** En tant que débutant qui vient de lire une leçon, je veux
répondre à son quiz, comprendre mes erreurs et recommencer sans pénalité, pour
savoir si je peux poursuivre. Le formateur doit voir quel objectif chaque
question évalue.

**Périmètre.** Ce lot définit une tentative, sa notation et son résultat. Il ne
définit ni la [rédaction des corrections](EDU-002-correction.md) (`EDU-002-F04`), ni ce que déclenche une
[première réussite](EDU-002-reussite.md) (`EDU-002-F05`), ni sa sauvegarde (`USER-001`), ni les XP
(`GAME-001`).

## Qu'est-ce qu'une tentative ?

Ouvrir la leçon ou lire les questions est une **consultation** : rien n'est
compté. Une **tentative** commence à la première réponse donnée, ou dès que le
corrigé est demandé. Elle se termine d'une seule de ces façons :

| Fin de la tentative | Ce que voit l'apprenant | Résultat transmis à la progression |
| --- | --- | --- |
| Il envoie ses réponses et atteint le seuil | Score, explications, « Quiz réussi », « Recommencer » | Oui, avec réussite |
| Il envoie ses réponses sans atteindre le seuil | Score, explications, « Recommencer » | Oui, sans réussite |
| Il révèle le corrigé avant l'envoi, même sans avoir répondu | Explications sans score, réponses verrouillées, « Commencer une nouvelle tentative » | Aucun |
| Il recharge ou quitte la page avant l'envoi | Au retour, un quiz vide | Aucun |

Relire un passage de la même page pendant le quiz ne termine pas la tentative
et n'efface aucune réponse. Il n'y a pas de limite de temps.

**Affichage (DEC-057).** Toutes les questions sont sur la même page. En tête, le site écrit le nombre de
questions, le nombre de réponses justes nécessaires et : « Vous pouvez recommencer autant que voulu. »

## Exemple : le quiz de la leçon témoin

Ce quiz a trois questions. Il en faut donc trois justes pour atteindre 80 %.

| Tentative | Réponses | Résultat |
| --- | --- | --- |
| 1 | 85 °C, trois associations justes, « l'application » | 2 sur 3, non réussi. L'explication montre la division par 100 au lieu de 1 000. |
| 2, avec des réponses vides et le corrigé masqué | 8,5 °C, puis deux réponses justes | 3 sur 3, **quiz réussi**. |
| 3, le lendemain | Une erreur d'association | 2 sur 3. L'explication s'affiche ; la réussite de la veille est conservée. |

## Règles

**Contenu.** Un quiz a un identifiant stable et une version. Chaque question et chaque réponse proposée ont
aussi un
identifiant écrit par l'auteur, qui ne dépend ni de leur place, ni de leur texte, et ne resert jamais pour une
autre (DEC-048). Un quiz compte de trois à vingt questions (DEC-061). Une question peut montrer un tableau ou un extrait avant ses choix. Chaque question indique l'objectif qu'elle évalue, et chaque
objectif de la leçon est évalué au moins une fois. Au MVP, trois formes suffisent : choix unique, valeur numérique et
association. Une réponse libre n'est jamais notée ; elle peut seulement être
proposée comme réflexion personnelle.

**Envoi.** Toutes les réponses sont envoyées ensemble. S'il en manque une, ou si
une valeur n'est pas un nombre, l'envoi est refusé : le message nomme la question,
les autres réponses restent en place et rien n'est compté. Après l'envoi, les
réponses ne sont plus modifiables.

**Notation.** Une question est juste ou fausse, sans demi-point : une association
est juste si toutes ses paires le sont. Le quiz est réussi quand
`réponses justes × 100 ≥ seuil × nombre de questions`. Le seuil vaut 80 pour tous
les quiz du site.

| Questions | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Réponses justes nécessaires | 3 | 4 | 4 | 5 | 6 | 7 | 8 | 8 |

**Valeurs numériques.** L'unité est affichée à côté du champ et lue avec son
intitulé. `8,5`, `8.5` et `8,50` sont équivalents. Les espaces sont ignorés :
`8 500` vaut `8500` et reçoit donc une correction, pas un refus. Une valeur peut aussi
s'écrire en hexadécimal, avec le préfixe `0x` : `0x48` vaut `72`, alors que `48` reste
un nombre décimal. Majuscules et minuscules sont équivalentes : `0x1A` vaut `0x1a`.
Le corrigé fixe la valeur attendue et l'écart accepté, nul par défaut.

**Correction.** Après l'envoi, chaque question affiche la réponse donnée, la
bonne réponse, une explication et un lien vers le passage à relire. L'explication
aborde l'erreur commise, quand elle est prévue, et pas seulement la bonne réponse
([règles de correction](EDU-002-correction.md), DEC-012). Même en cas de réussite,
l'écran de score nomme l'objectif de chaque question fausse.

**Nouvelle tentative.** Elle est toujours possible, sans délai ni pénalité, avec
les mêmes questions dans le même ordre, des réponses vides et le corrigé masqué.
Une réussite acquise n'est jamais retirée, ni par un échec ultérieur, ni par une
modification du quiz ou du seuil.

**Résultat transmis.** Chaque envoi accepté produit un résultat : identifiant de
tentative, identifiant et version du quiz, nombre de réponses justes, nombre de
questions, seuil appliqué, réussite ou non, **date et jour local de l'envoi** (DEC-050), **identifiants des
questions fausses** (DEC-051). Ni la réponse donnée, ni le texte des questions ne sont transmis. Le résultat
n'est jamais recalculé, même si le quiz ou le seuil change.

L'identifiant de tentative est créé localement, utilisable hors ligne et unique
entre onglets et appareils (par exemple un UUID). Rejouer le même envoi ou
exporter puis importer son résultat conserve cet identifiant. « Recommencer »
puis envoyer crée un autre résultat, même à score identique. Une tentative
abandonnée, un envoi invalide ou un corrigé révélé avant l'envoi ne produit
aucun résultat à importer.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Le corrigé est demandé avant l'envoi | Le bouton annonce la conséquence : « Voir le corrigé et terminer cette tentative ». Aucune confirmation supplémentaire : recommencer est sans pénalité. |
| Hors connexion, leçon en cache | Le quiz, sa notation et ses explications fonctionnent sans réseau. |
| Sauvegarde locale indisponible ou écriture refusée | Le quiz reste utilisable. Le résultat s'affiche avec la mention « Non enregistré sur cet appareil » ; il sera perdu à la fermeture ou au rechargement de la page. |
| Quiz ouvert dans deux onglets | Chaque onglet a sa tentative et chaque envoi est transmis. Un échec dans l'un n'efface pas une réussite dans l'autre. |
| Le quiz est mis à jour pendant une tentative | La tentative se termine et se note avec la version affichée. La nouvelle version apparaît au prochain chargement. |
| Le quiz a déjà été réussi | Il l'indique et reste disponible pour réviser, avec le corrigé masqué. |
| Lecture à 360 px | Chaque liste de choix suit sa description, sans défilement horizontal. |
| Clavier et lecteur d'écran | Chaque question est un groupe avec un intitulé. Une association se fait avec des listes de choix, jamais uniquement par glisser-déposer. « Juste » et « Faux » sont écrits, pas seulement colorés. |
| Position du focus | Après l'envoi : le score, qui est annoncé. Après un refus : le premier champ vide ou invalide, lu avec son message. Après le corrigé : son titre. Après une nouvelle tentative : la première question. |

**Limite assumée.** Le site est statique : les réponses se trouvent dans les
fichiers reçus par le navigateur. Ce quiz aide à apprendre ; il ne certifie rien.

## Recette future

Aucun de ces cas n'est encore développé ni exécuté. Tous portent sur l'exigence
`EDU-002`, fonction `EDU-002-F02`, histoire `EDU-002-US02`. Critère de la WBS :
réponse fausse expliquée, nouvelle tentative possible.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| EDU-002-T05 : contrôler le contenu d'un quiz | TEST-EDU-002-06 | Quiz de deux questions, objectif sans question, identifiant du quiz, d'une question ou d'une réponse absent, version absente → demander la publication → refus nommant le quiz et ce qui manque. |
| EDU-002-T06 : noter un envoi | TEST-EDU-002-07 | Quiz de 5 questions → envoyer 4 réponses justes, puis 3 dans une autre tentative → réussi, avec l'objectif de la question fausse nommé, puis non réussi. Quiz de 3 questions, 2 justes → non réussi. |
| EDU-002-T06 | TEST-EDU-002-08 | Valeur attendue 8,5 → envoyer `8,5`, `8.5` ou `8,50` → juste. Envoyer `8 500` → faux, avec explication. Saisir `abc` → envoi refusé, question nommée, rien n'est compté. Valeur attendue 72 → envoyer `72` ou `0x48` → juste. Envoyer `48` → faux, avec explication. Valeur attendue 26 → envoyer `0x1A` ou `0x1a` → juste. |
| EDU-002-T07 : gérer les tentatives | TEST-EDU-002-09 | Aucune réponse donnée, puis même essai avec deux réponses → révéler le corrigé → réponses verrouillées, aucune réussite. Recommencer → quiz vide, corrigé masqué. |
| EDU-002-T07 | TEST-EDU-002-10 | Quiz déjà réussi → envoyer 2 réponses justes sur 3 → score affiché, réussite conservée. |
| EDU-002-T07 | TEST-EDU-002-11 | Deux réponses données, non envoyées → recharger la page → quiz vide, aucun échec enregistré. |
| EDU-002-T08 : rendre le quiz accessible | TEST-EDU-002-12 | Ouvrir un quiz de 5 questions → toutes sur la même page ; en tête, 5 questions, 4 réponses justes nécessaires et « Vous pouvez recommencer autant que voulu. » Clavier et lecteur d'écran à 360 px, une association incomplète → envoyer → focus sur la liste vide, lue avec son message ; compléter, envoyer → score annoncé ; recommencer → focus sur la première question ; révéler le corrigé → focus sur son titre. |
| EDU-002-T09 : préserver le quiz en mode dégradé | TEST-EDU-002-13 | Leçon en cache, réseau coupé, sauvegarde indisponible → envoyer → explications lisibles et mention « Non enregistré sur cet appareil ». |
| EDU-002-T06 | TEST-EDU-002-14 | Quiz de la leçon témoin → envoyer 85, une paire fausse, C → 1 sur 3 ; bonne réponse, explication de l'erreur et lien affichés ; réponses figées ; résultat transmis avec sa date, son jour local et les identifiants des deux questions fausses, sans les réponses. |
| EDU-002-T07 | TEST-EDU-002-15 | Quiz réussi en version 1, nouvelle tentative commencée → publier la version 2, puis envoyer → noté avec la version 1, réussite conservée, version 2 au prochain chargement. |
| EDU-002-T07 | TEST-EDU-002-16 | Quiz ouvert dans deux onglets → réussir dans l'un, puis échouer dans l'autre → deux résultats transmis, réussite conservée. |

## Ce qui est décidé, ce qui peut changer

**Décidé (DEC-008, DEC-009) :** corrigé masqué jusqu'à l'envoi, tentatives
illimitées et sans pénalité, réussite jamais retirée, trois questions minimum,
seuil de 80 % réglable.

**Décidé ensuite (DEC-010) :** sept choix simples, à revoir si l'essai avec des
débutants ou un lot suivant montre un besoin.

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Recharger la page efface les réponses non envoyées | Un quiz court se refait vite ; rien à conserver. | Garder un brouillon sur l'appareil. |
| Mêmes questions, même ordre à chaque tentative | Les explications restent simples à écrire et à relire. | Mélanger, ou prévoir une réserve de questions. |
| Envoi refusé s'il manque une réponse | Évite un échec dû à un oubli, surtout sur mobile. | Compter l'oubli comme une erreur. |
| Pas de demi-point | Le résultat se comprend d'un coup d'œil. | Compter chaque paire d'une association. |
| Un seul seuil pour tout le site | Une règle unique à expliquer et à ajuster après l'essai. | Un seuil par parcours ou par quiz. |
| Trois formes de question au MVP | Elles couvrent la leçon témoin et restent utilisables au clavier. | Ajouter le choix multiple ou la remise en ordre. |
| Réponses détaillées non transmises. **Modifié par DEC-051 :** les identifiants des questions fausses le sont, dès le lancement | Moins de données à conserver sur l'appareil, mais de quoi dire quel objectif revoir ([USER-002-F02](USER-002-historique-revisions.md)). | Garder les réponses données. |

**Précisé ensuite (DEC-061) :** vingt questions au plus, pour éviter une page trop longue (TEST-OPS-001-52).

**Ajouté avec l'exercice (DEC-011) :** une valeur peut s'écrire en hexadécimal, pour
qu'une même réponse soit traitée de la même façon dans le quiz et dans l'exercice.

**Passation.** `USER-001` réunit les résultats par identifiant de tentative, pas
par score ; la [recette d'import de F05](EDU-002-reussite.md) vérifie que cette
opération ne duplique pas l'historique et n'efface aucun acquis (DEC-008).

Lot suivant : [EDU-002-F03](EDU-002-exercice.md), exercice et indices, dont dépend
le terminal simulé (`LAB-001`).
