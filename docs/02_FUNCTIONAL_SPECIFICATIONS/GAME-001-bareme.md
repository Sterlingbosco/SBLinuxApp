# GAME-001-F01 — Savoir ce qui rapporte des points

**Règles acceptées, non développées · MVP · Must.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §6.1](../Cahier_de_charge.md) ·
[Réussites](EDU-002-reussite.md) · [Leçons du lancement](EDU-001-couverture-mvp.md).

**GAME-001-US01.** En tant qu'apprenant, je veux savoir ce qui rapporte des points, pour
comprendre mon total et voir qu'il récompense ce que j'ai réussi, pas le temps passé.

**Périmètre.** Ce lot fixe les valeurs, leur réglage et leur explication à l'élève.
L'attribution sans doublon relève de `GAME-001-F02`, les badges de `F03`, les niveaux de
`GAME-002-F01`.

## Exemple : d'où viennent 310 points ?

L'élève de [USER-001-F01](USER-001-tableau-de-bord.md) a terminé les leçons 1 à 7 et réussi
l'exercice de la leçon 8, sans son quiz.

| Réussite | Nombre | Points |
| --- | ---: | ---: |
| Quiz réussi | 7 | 7 × 20 = 140 |
| Exercice vérifié réussi (leçons 1, 3, 6, 7 et 8) | 5 | 5 × 20 = 100 |
| Leçon terminée | 7 | 7 × 10 = 70 |
| **Total** | | **310** |

Les leçons 2, 4 et 5 ont un exercice de lecture, que le site ne vérifie pas : il ne rapporte
rien.

## Le barème

| Réussite | Points (XP) | Au lancement |
| --- | ---: | --- |
| Quiz réussi | 20 | Oui |
| Exercice vérifié réussi | 20 | Oui. Ajout au cahier, qui ne cite que le TP |
| Leçon terminée | 10 | Oui |
| Projet terminé | 150 | Oui, à la fin du projet, sans points par étape ([PROJ-001-F03](PROJ-001-regles-communes.md)) |
| TP réussi | 40 | Plus tard : travail pratique sur une machine virtuelle ou une carte (`LAB-003`) |
| Challenge difficile réussi | 100 | Plus tard (`GAME-002-F02`) |
| Chapitre ou parcours terminé | Aucun | Écart au cahier, qui prévoit 50 et 300 : une leçon ajoutée rendrait ce bonus contestable |

Une leçon rapporte donc 30 points avec un exercice de lecture, 50 avec un exercice vérifié.
Les 32 leçons prévues, dont 25 avec un exercice vérifié, en rapportent 1 460.
Les deux projets en ajoutent 300.

**Ne rapportent rien :** ouvrir ou lire une leçon, échouer, recommencer un contenu déjà
réussi, passer du temps, revenir chaque jour. Une réussite marquée « Non enregistré sur cet
appareil » ne compte pas tant que son enregistrement n'a pas réussi (DEC-015).

**N'enlèvent rien :** les erreurs, les essais, les indices et le corrigé consulté avant de
recommencer. Le total ne baisse jamais à cause d'une action d'apprentissage.

## Régler les valeurs

- **Un seul endroit.** Les valeurs sont réunies dans une donnée du catalogue, pas répétées
  dans les leçons ni dans le code. Une leçon qui déclare ses propres points bloque la
  publication.
- **Lignes présentes.** Seulement les réussites déjà définies : quiz, exercice vérifié, leçon
  et projet. TP et challenge viendront plus tard.
- **Valeurs acceptées.** Un nombre entier, positif ou nul. Une valeur absente, négative ou
  décimale, ou une réussite inconnue, bloque la publication, avec un message qui nomme la
  ligne.
- **Effet d'un changement.** Le total est toujours recalculé (DEC-018) : un nouveau barème
  s'applique aussi aux réussites passées, dès que le catalogue qui le contient est actif. Le
  total peut donc monter ou baisser. Les réussites et les badges ne changent pas. Deux
  appareils peuvent afficher deux totaux tant que l'un garde l'ancien barème en cache.
- **Le dire.** La page du barème indique la date et la raison du dernier changement ;
  sans elles, un barème modifié ne peut pas être publié. Le premier barème n'annonce aucun
  changement. Baisser une valeur demande l'accord du mainteneur.

| Le contenu change | Points |
| --- | --- |
| Nouvelle version d'un quiz ou d'un exercice déjà réussi | Inchangés. |
| Un exercice de lecture devient vérifié | 20 points de plus quand l'élève le réussit, même si la leçon était déjà terminée. |
| Un exercice vérifié devient une lecture | Les 20 points déjà acquis restent. |
| Leçon ou projet (proposé, `PROJ-001-F03`) retiré du catalogue, ou absent d'un catalogue en retard | Ses points restent comptés. |

## Ce que voit l'élève

- À côté du total, un lien « Comment gagner des points ? » ouvre une page courte : les réussites
  qui comptent au lancement, leur valeur et ce qui n'enlève rien. Les lignes « plus tard » n'y
  figurent pas. La page dit aussi : « Un exercice rapporte des points quand le site peut
  vérifier votre réponse. Les exercices à lire n'en rapportent pas. Relire une leçon ou refaire
  un contenu déjà réussi non plus. Un projet rapporte ses points quand toutes ses étapes sont
  réussies. »
- Quand le total n'est pas affiché, à la première visite ou tant qu'aucune réussite ne
  rapporte de points, le même lien est placé après la liste des parcours et avant « Sauvegarde ». Si la
  progression ne peut pas être lue (illisible, inaccessible ou d'une version plus récente), il
  suit le message et ses actions. Il n'apparaît ni pendant la lecture de la progression, ni
  sans catalogue ou sans parcours publié.
- Cette page montre aussi le détail de son propre total, sous « Vos points », comme dans
  l'exemple. Sans réussite qui rapporte des points, elle n'a pas de partie « Vos points ». S'il y
  a lieu : « Comprend des contenus retirés du catalogue. »
- Ensuite, une partie « Badges » montre les badges possibles et leur condition
  ([GAME-001-F03](GAME-001-badges.md)).
- On écrit « points (XP) » la première fois, puis « points ».
- Aucun classement, aucune comparaison avec d'autres, aucune somme « encore à gagner ».

| Situation | Comportement attendu |
| --- | --- |
| Hors connexion | Barème du catalogue en cache. |
| Progression illisible ou inaccessible | Barème affiché ; à la place du détail, le message de `USER-001-F01`. Jamais « 0 point ». |
| Progression enregistrée par une version plus récente | Barème affiché ; à la place du détail, le message de `USER-001-F02`. |
| Lecture en cours | Barème affiché et « Chargement de votre progression… ». Jamais « 0 point ». |
| Catalogue absent | Ni barème ni total : « Une connexion est nécessaire pour afficher les parcours. » |

### Clavier, lecteur d'écran et petit écran

- **Arrivée et retour.** Le focus va au titre de la page, « Comment gagner des points ? »,
  repris dans l'onglet du navigateur. Le barème, « Vos points » et « Badges » ont chacun un titre
  de niveau 2. Un lien « Retour à votre apprentissage » est en haut de la page. Revenir en
  arrière ramène au lien ; s'il a disparu, le focus suit la règle de retour de `USER-001-F01`.
- **Tableaux.** De vrais tableaux, avec en-têtes de colonne et de ligne, ligne « Total »
  comprise. À 360 px, ils tiennent en taille « Normale ». En « Très grande », un tableau trop
  large défile dans son cadre, au doigt comme au clavier, sans élargir la page.
- **« Réessayer ».** Lecture réussie : focus sur « Vos points », ou sur le titre de la page si
  cette partie est absente. Nouvel échec : focus sur le bouton, erreur annoncée une fois.

## Recette future

`GAME-001` → `GAME-001-F01` → `GAME-001-US01`. Aucun de ces cas n'est encore développé ni
exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| GAME-001-T01 : calculer le total | TEST-GAME-001-01 | État de l'exemple → ouvrir le tableau de bord → 310 points ; détail 140, 100 et 70. |
| GAME-001-T01 | TEST-GAME-001-02 | Aucune réussite → ouvrir et parcourir une leçon, échouer au quiz → ni total ni point affiché. Leçon à exercice de lecture : réussir le quiz après deux échecs et le corrigé → 30 points ; le réussir de nouveau → 30. Exercice vérifié réussi avec un indice → 20 points de plus. Écriture refusée → total inchangé. |
| GAME-001-T01 | TEST-GAME-001-03 | Leçon terminée, 30 points → l'exercice devient vérifié → 30 ; le réussir → 50 ; il redevient une lecture, puis la leçon est retirée → 50. |
| GAME-001-T02 : régler le barème | TEST-GAME-001-04 | Valeur absente, négative, égale à 12,5, réussite inconnue, leçon qui déclare ses propres points, barème modifié sans date ni raison → demander la publication → refus nommant à chaque fois la ligne, la leçon ou l'information manquante. Valeur 0 → acceptée. |
| GAME-001-T02 | TEST-GAME-001-05 | 310 points → publier un barème où l'exercice vaut 30, puis 10 → 360, puis 260 ; réussites et badges identiques, date et raison du changement affichées. |
| GAME-001-T03 : expliquer le barème | TEST-GAME-001-06 | État de l'exemple, clavier et lecteur d'écran à 360 px → suivre « Comment gagner des points ? » → focus sur le titre de la page ; barème et détail lus comme des tableaux, chaque valeur avec ses en-têtes ; total de 310 lu ; page non élargie, y compris en « Très grande » ; ni TP, ni défi, ni classement. Revenir → focus sur le lien. |
| GAME-001-T03 | TEST-GAME-001-07 | Première visite, puis leçon ouverte sans réussite → suivre le lien placé après les parcours → barème seul, ni total ni « 0 point ». Réseau coupé, catalogue en cache → barème affiché ; sans catalogue → pas de lien sur l'accueil ; page ouverte directement → message de connexion, ni barème ni total. Progression d'un format plus récent → barème et message de `USER-001-F02`, sans « Réessayer ». Progression illisible → lien après le message et ses actions ; barème et message de `USER-001-F01` ; « Réessayer », nouvel échec → focus sur le bouton, erreur annoncée une fois ; lecture rétablie, avec des réussites → focus sur « Vos points ». Jamais « 0 point », même pendant la lecture. |

## Décisions et hypothèses

**Déjà fixé :** 20 points par quiz et 10 par leçon (DEC-009) ; aucune réussite retirée
(DEC-011, DEC-015) ; indices sans effet sur les points (DEC-011) ; total recalculé (DEC-018) ; exercice vérifié à 20 points et aucun bonus de
chapitre ou de parcours (DEC-021).

**Décidé ensuite (DEC-022) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Un barème unique, sans exception par leçon | Simple à expliquer et à vérifier. | Des leçons qui rapportent plus. |
| Lien vers le barème même sans total affiché, **ajout à la page d'accueil acceptée** | L'élève peut connaître la règle avant de commencer. | Montrer le lien seulement après une réussite. |
| Baisser une valeur demande l'accord du mainteneur | Le total d'élèves existants diminuerait. | Une revue ordinaire. |
| Une valeur de 0 est acceptée | Permet de suspendre une récompense sans changer le site. | Exiger au moins 1 point. |
| Page « Comment gagner des points ? » avec le détail du total | L'élève peut refaire le calcul. | Afficher seulement le total. |
| Pas de total « encore à gagner » | Le total sert à encourager, pas à mettre la pression. | Afficher « 310 sur 1 460 ». |
| Dire quand et pourquoi le barème change, sans calculer l'écart de chaque élève | L'ancien total n'est pas enregistré. | L'enregistrer pour afficher la différence. |

**Revue spécialisée.** Aucun point bloquant. `ela-recompenses` a vérifié les calculs et fait
préciser les réussites non enregistrées, les projets et le contrôle du barème ;
`ela-accessibilite`, l'accès à la page, le focus et les tableaux ; `ela-ux-navigation`, la
place du lien et les explications pour un débutant ; `ela-exigences`, un choix
déjà décidé présenté comme ouvert et les choix non signalés. Ces avis ne valent pas validation
humaine.

**Passation.**

- **`GAME-001-F02` :** ce lot fixe le calcul du total ; `F02` garantit qu'une réussite n'est
  comptée qu'une fois, même si un exercice devient une lecture, puis redevient vérifié. Annoncer
  les points gagnés avec la réussite, sans fenêtre.
- **`USER-001-F01` :** lien « Comment gagner des points ? » ajouté à la page d'accueil.
- **`GAME-001-F03` :** un badge dépend des réussites, pas du total ; un nouveau barème ne donne
  ni ne retire de badge.
- **`PROJ-001` :** la réussite d'un projet est définie dans `PROJ-001-F03`.
- **`EDU-001` :** ajouter le barème aux contrôles de publication du catalogue.

**Suite :** [GAME-001-F02](GAME-001-attribution.md), attribution unique.
