# USER-002-F02 — Revoir ce qui en a besoin

**Règles acceptées (DEC-051), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§6.6 et 9.4](../Cahier_de_charge.md) · [Quiz](EDU-002-quiz.md) · [Correction](EDU-002-correction.md) ·
[Notes et favoris](USER-002-notes-favoris.md).

**USER-002-US02.** En tant qu'apprenant, je veux savoir quoi revoir et pourquoi, pour ne pas oublier ce que j'ai
appris.

**Prérequis.** Des quiz envoyés et enregistrés (`EDU-002-F02`, `USER-001-F02`).
**Déclencheur.** L'ouverture de « Réviser ». La liste est recalculée après chaque quiz envoyé, sans message de
plus.
**Données.** Résultats de quiz avec leur date et les questions fausses, réussites, marques « À revoir ».

**Périmètre.** Des propositions simples et expliquées, calculées sur l'appareil. Ni intelligence artificielle, ni
profil, ni envoi de données.

## Un exemple

Inès ouvre « Réviser » un samedi :

> **À revoir aujourd'hui**
> **Lire la syntaxe d'un DTS** — votre dernier quiz n'est pas réussi (2 sur 4).
> Objectif à reprendre : reconnaître une référence. [ Relire ce passage ] [ Refaire le quiz ]
> **Notion : Sysroot** — vous l'avez marquée « À revoir ». [ Lire la définition ] [ C'est revu ]
> **Processus et signaux** — réussi il y a cinq semaines. [ Refaire le quiz ]

Elle refait le premier quiz et le réussit. Il quitte la liste et reviendra dans une semaine.

## Quand proposer une révision ?

| Priorité | Raison | Quand ? |
| --- | --- | --- |
| 1 | Le dernier quiz envoyé d'une leçon n'est pas réussi | Dès maintenant |
| 2 | L'élève a marqué la notion ou la leçon « À revoir » | Dès maintenant, jusqu'à « C'est revu » |
| 3 | Quiz réussi, mais au moins une question fausse | Après 7 jours |
| 4 | Quiz réussi depuis un certain temps | Après 7, 30, puis 90 jours, si chaque reprise est réussie |

- **Trois propositions au plus par jour.** Une fois faites ou repoussées : « C'est tout pour aujourd'hui. » Un lien
  « Voir tout » montre les autres, sans nombre dans le menu. Une reprise ratée compte comme faite : elle est
  proposée de nouveau le lendemain. L'élève peut la refaire aussitôt s'il le veut.
- **Chaque proposition dit pourquoi.** À priorité égale, la plus ancienne d'abord, puis l'ordre du catalogue.
- **Une reprise** est un nouvel envoi du même quiz. Réussie **quand la révision est due**, elle passe au délai
  suivant. Refaite plus tôt, elle fait repartir le même délai. Réussie avec une question fausse, elle garde aussi
  le même délai. Ratée, elle revient en priorité 1 ; la première réussite ramène alors au délai de 7 jours. Après
  90 jours, la leçon revient tous les 90 jours.
- **« Plus tard »** repousse une proposition d'une semaine. **« Ne plus proposer »** est offert sur chaque
  proposition et s'annule dans « Voir tout » avec « Proposer de nouveau ». **« C'est revu »** retire la marque.
- **Refaire ne rapporte rien et n'enlève rien.** Une réussite reste acquise, même après une reprise ratée
  (DEC-008).
- **Seulement des leçons publiées et déjà travaillées,** sauf si l'élève les a marquées. Une leçon n'apparaît
  qu'une fois, avec sa raison la plus prioritaire.
- **Quiz sans date :** il est tenu pour plus ancien que tout quiz daté. S'il n'y en a pas d'autre, la date de la
  réussite sert au délai ; sans réussite, le quiz est proposé.
- **« Reprendre » ne change pas** quand une leçon est ouverte depuis « Réviser ».

## Ce qu'il faut enregistrer en plus

| Donnée | Pourquoi | Jamais enregistré |
| --- | --- | --- |
| Date et jour local de chaque quiz envoyé, comme demandé par la [régularité](GAME-003-regularite.md) | Calculer les délais | L'heure de lecture ou le temps passé |
| Identifiants des questions fausses | Nommer l'objectif à reprendre | La réponse donnée, le texte de la question |
| « Plus tard », « Ne plus proposer » et « C'est revu », avec leur date | Respecter le choix de l'élève | — |

« Plus tard » et « Ne plus proposer » suivent la progression : ils sont exportés et effacés avec elle. À l'import,
le choix le plus récent l'emporte, annulation comprise ; à date égale, « Ne plus proposer » l'emporte, puis « Plus
tard ». Après un effacement dans un autre onglet, un choix en attente n'est pas réécrit (`USER-001-F02`). « C'est
revu » est rangé avec les marques et suit la même règle : une marque plus ancienne ne revient pas. Écriture
refusée : « Choix non enregistré sur cet appareil ».

DEC-010 ne gardait que le nombre de bonnes réponses. DEC-051 la modifie : les questions fausses sont
enregistrées dès la première version du format.

**Ces champs sont obligatoires dès cette première version.** Les cas « sans date » et « sans détail » de cette
fiche ne servent que si un format futur les rend facultatifs ; la page propose alors toute la leçon. Sinon, un tel
fichier est incomplet et refusé (`USER-001-F03`).

## L'historique

« Historique » liste les quiz envoyés, les exercices, leçons, projets, défis et badges, du plus récent au plus
ancien, par jour local enregistré. Un essai sans date va à la fin, sous « Date inconnue ». Pour un quiz : le
score et « réussi » ou
« non réussi ». Une page ouverte n'y figure pas. Il n'y a ni moyenne, ni courbe, ni comparaison. L'élève efface
tout avec « Effacer ma progression » ; il n'efface pas une seule ligne, car ses réussites en dépendent.

| Situation | Comportement attendu |
| --- | --- |
| Rien à revoir | « Rien à revoir aujourd'hui. », avec « Reprendre ». |
| Question retirée ou quiz corrigé depuis | L'objectif est nommé s'il existe encore ; sinon, toute la leçon est proposée. |
| Leçon retirée | Plus proposée ; elle reste dans l'historique, sans lien. |
| Longue absence | Trois propositions au plus par jour. Jamais « 25 révisions en retard ». |
| Date future ou horloge fausse | Résultat ignoré dans le calcul jusqu'à cette date, comme pour la [régularité](GAME-003-regularite.md) ; il reste dans l'historique, inchangé. |
| Même essai importé avec un contenu différent | Score, version, date, jour local ou questions fausses différents : contradiction, import refusé en entier. Détail absent : fichier incomplet, refusé (`USER-001-F03`). |
| Import | Les résultats s'ajoutent, les propositions sont recalculées. |
| Réussite ou résultat non enregistré | N'entre ni dans l'historique, ni dans le calcul. |
| Hors connexion | Même calcul. « Connexion nécessaire » si la leçon n'est pas gardée. |

**Accueil :** une ligne « À revoir : Lire la syntaxe d'un DTS », après « Reprendre », seulement s'il y a une
proposition. **Clavier et lecteur d'écran :** chaque proposition est un élément de liste, avec un titre, sa raison
et des boutons qui nomment la leçon. Après « Plus tard », le focus va à la proposition suivante, ou au titre.

## Traçabilité et recette future

`USER-002` → `USER-002-F02` → `USER-002-US02` (T04 à T06). Cahier §§6.6 et 9.4. **Aucun de ces essais n'est encore
exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| USER-002-T04 : choisir les révisions | TEST-USER-002-08 | Les trois cas de l'exemple → ouvrir → même ordre, raisons justes. Réussir le premier quiz → il disparaît ; avancer d'une semaine → il revient. Leçon ratée et marquée → une seule ligne. « C'est revu » → marque retirée. Ouvrir par « Relire ce passage » → « Reprendre » inchangé. |
| USER-002-T04 | TEST-USER-002-09 | Quiz réussi → avancer de 6, puis 7 jours → rien, puis proposé. Reprises réussies à l'échéance → 30, puis 90 jours. Trois réussites le même jour → toujours 7 jours. Réussi avec une question fausse → raison 3 après 7 jours. Reprise ratée → priorité 1, réussite et points gardés. |
| USER-002-T04 | TEST-USER-002-10 | 40 leçons à revoir après six mois → trois propositions, puis « C'est tout pour aujourd'hui. » ; aucun nombre de retard. Trois reprises ratées le même jour → même message ; le lendemain, proposées de nouveau. « Plus tard » → une semaine. « Ne plus proposer » → absente, même après rechargement ; « Proposer de nouveau » → elle revient. Exporter, importer → mêmes choix ; marque revue, puis ancienne sauvegarde → elle ne revient pas. |
| USER-002-T05 : garder de quoi réviser | TEST-USER-002-11 | Deux questions fausses → envoyer → leurs identifiants enregistrés, ni réponse ni texte dans l'export. Seulement si un format futur rend ce détail facultatif : résultat sans détail → leçon entière proposée. Question retirée → pas d'erreur. |
| USER-002-T05 | TEST-USER-002-12 | Export puis import, deux appareils ayant refait le même quiz → un résultat par envoi, propositions recalculées. Échec daté de demain, puis réussite aujourd'hui → pas en priorité 1 aujourd'hui. Sauvegarde sans date ou sans détail, avec un format qui les exige → import refusé en entier. Même essai, scores différents → import refusé en entier. |
| USER-002-T06 : montrer l'historique | TEST-USER-002-13 | Quiz raté, puis réussi, leçon terminée, page seulement lue → trois lignes, du plus récent au plus ancien, aucune pour la lecture. Seulement si un format futur rend la date facultative : essai sans date → à la fin, sous « Date inconnue ». Leçon retirée → ligne sans lien. |
| USER-002-T06 | TEST-USER-002-14 | Clavier, lecteur d'écran, 360 px → réviser, repousser, lire l'historique → raisons lues, focus prévu, page non élargie. Rien à revoir → message simple, aucune ligne sur l'accueil. Réseau coupé → mêmes propositions. |

## Décisions et hypothèses

**Déjà fixé :** réussite jamais retirée (DEC-008) ; quiz et tentatives (DEC-010) ; aucun point pour une reprise
(DEC-022, DEC-023) ; format et import (DEC-018, DEC-019).

**Hypothèses :** les délais de 7, 30 et 90 jours sont un point de départ simple, pas une méthode prouvée ; ils se
règlent après usage.

**Accepté ensuite (DEC-051) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Enregistrer les questions fausses, sans les réponses, **ce qui modifie DEC-010, précise DEC-015 et complète DEC-018 et DEC-019** | Dire quel objectif reprendre. | Proposer toujours toute la leçon. |
| Règles simples et expliquées | L'élève comprend chaque proposition. | Un calcul automatique plus fin, mais opaque. |
| Délais : 7, 30, puis 90 jours | Peu de reprises, de plus en plus espacées. | Des délais choisis par l'élève. |
| Ni niveau de difficulté, ni exercices ratés, **écart au cahier §6.6** | Les essais ratés d'exercice ne sont pas enregistrés (DEC-011). | Les enregistrer. |
| « Plus tard » et « Ne plus proposer » enregistrés et exportés, **ce qui complète DEC-018 et DEC-019** | Même choix après un import. | Les oublier au rechargement. |
| Ligne « À revoir » sur l'accueil ; « Reprendre » inchangé par une révision, **ce qui complète DEC-017** | Réviser sans perdre le fil. | Règle normale. |
| Trois propositions au plus par jour, aucun retard affiché | Ne pas décourager après une absence. | La liste complète. |
| Aucun point pour réviser | Un point ne se gagne qu'une fois. | Quelques points par révision. |
| Historique non effaçable ligne par ligne | Les réussites et leurs dates en dépendent. | Masquer une ligne. |

## Passation

- **Phase documentaire 5 (données) :** la date des quiz et les questions fausses sont enregistrées dès le lancement
  (DEC-050, DEC-051) ; reports faits dans `EDU-002-F02` et `F05`, `USER-001-F02` et `F03`.
- **`CORE-001-F01` et `F03`, `UI-001-F01` :** adresses, cache et liens de « Réviser » et « Historique ».
- **`USER-001-F01` à `F03`, `EDU-002-F05` :** ligne d'accueil et choix de révision (enregistrement, réunion,
  export), au moment de développer ce lot.
- **Essai avec des débutants :** les raisons sont-elles comprises ?

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-defis-revision` | **Bloquant :** l'ordre de l'exemple contredisait les priorités. Refaire vite menait à trois mois. | Exemple, délais et limite par jour corrigés. |
| `ela-exigences` | **Bloquants :** une date future bloquait la révision ; reprises répétées. Doublons et quiz sans date oubliés. | Règles et tests ajoutés. |
| `ela-espace-personnel` | Choix de l'élève sans rangement ni retour. | Export, réunion et annulation décrits. |

Contre-relecture favorable des profils cités.

**Suite :** `USER-002-F03`, page détaillée de progression.

## Sources

Cahier §§6.6 et 9.4 et règles internes citées plus haut. Aucune source externe n'appuie les délais proposés.
