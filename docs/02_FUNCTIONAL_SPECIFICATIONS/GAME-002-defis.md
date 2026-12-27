# GAME-002-F02 — Résoudre un défi avec de l'aide

**Règles acceptées (DEC-049), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §6.4](../Cahier_de_charge.md) · [Exercices](EDU-002-exercice.md) · [Correction](EDU-002-correction.md) ·
[Barème](GAME-001-bareme.md) · [Niveaux](GAME-002-niveaux.md).

**GAME-002-US02.** En tant qu'apprenant, je veux chercher moi-même la cause d'une panne, avec de l'aide si je
bloque, pour vérifier que je sais relier plusieurs leçons.

**Prérequis.** Les exercices vérifiés et le terminal simulé fonctionnent. Le défi conseille des leçons, sans
bloquer (DEC-007).
**Déclencheur.** L'élève ouvre un défi depuis un parcours ou la fin d'une leçon.
**Données.** Énoncé, documents fournis, questions vérifiées, indices, corrigé et leçons utiles. Seule la réussite
est enregistrée : identifiant, version, date et jour local.

**Périmètre.** Des défis courts, sans date limite, à faire seul. Il n'y a ni défi du jour, ni défi de la
semaine (DEC-049). Les classements et les défis entre élèves restent hors du lot. Tout se
passe dans la page : **aucun système réel ne démarre**.

## Un défi, un exercice ou un projet ?

| | Exercice | Défi | Projet |
| --- | --- | --- | --- |
| But | Appliquer une leçon | Relier seul plusieurs leçons pour trouver une cause | Construire un résultat complet |
| Consigne | Dit quoi faire | Décrit un problème | Donne des étapes |
| Taille | Une notion | Au moins trois leçons, une page | Plusieurs étapes, plusieurs jours |
| Points | 20 | 100 | 150 |

## Exemple : « Un boîtier bloqué au démarrage »

**Situation.** Un boîtier fictif s'arrête au démarrage depuis qu'un technicien a modifié sa configuration. Ce
boîtier démarre sans initramfs. Trois documents sont fournis. Extraits **écrits pour ce défi** à partir des
messages de Linux 6.12 :

```text
Ligne de commande : console=ttyS0,115200 root=/dev/mmcblk0p3 ro

mmcblk0: p1 p2
VFS: Cannot open root device "/dev/mmcblk0p3" or unknown-block(179,3): error -6
[lignes omises]
Kernel panic - not syncing: VFS: Unable to mount root fs on unknown-block(179,3)

Plan du stockage : p1 = noyau et Device Tree ; p2 = système racine
```

| Question vérifiée | Forme | Réponse attendue | Leçon utile |
| --- | --- | --- | --- |
| 1. Quelle est la dernière étape atteinte ? | Choix | Le noyau fonctionne ; il n'a pas pu ouvrir le système racine. | « Le système ne démarre plus » |
| 2. Quelle ligne nomme le périphérique que le noyau n'a pas pu ouvrir ? | Ligne à repérer | La ligne « Cannot open root device ». | « Le système ne démarre plus » |
| 3. Écrivez le réglage corrigé. | Valeur à saisir | `root=/dev/mmcblk0p2`, avec ou sans `root=`. Le noyau ne voit que `p1` et `p2` ; le plan place le système racine sur `p2`. | « Lire la ligne de commande du noyau » et « Du noyau à la première application » |

**Erreur probable :** accuser le bootloader. Correction : « Le noyau écrit déjà des messages : le bootloader l'a
donc chargé et lancé. Le réglage `root=` peut toutefois être enregistré dans la configuration du bootloader. »

**Indice 1, où regarder :** « Comparez la ligne de commande avec la ligne qui commence par `mmcblk0:`. »

**Indice 2, comment faire :** « Le numéro après `p` désigne une partition. Cherchez celle que le noyau demande,
celles qu'il a trouvées, puis le rôle de chacune dans le plan. »

**Ce que le corrigé précise :** la réponse vaut pour ces documents. Sur une vraie carte, vérifier aussi que la
partition contient bien le système racine, et garder une copie de la configuration avant de la modifier. Il
explique aussi que `(179,3)` désigne la partition demandée, même si elle n'existe pas. Ajouter `rootwait` ne
réglerait rien ici : le disque est déjà détecté, c'est la partition demandée qui n'existe pas.

## Règles

- **Mêmes règles qu'un exercice vérifié** ([EDU-002-F03](EDU-002-exercice.md)) : vérifications illimitées, indices
  un par un dès le début, tous les critères à atteindre, corrigé qui termine l'essai, confirmation avant de
  recommencer (DEC-041), retour au départ après un rechargement. La page le dit avant les questions : « Si vous
  quittez ou rechargez cette page, vos réponses seront effacées. Vous pourrez recommencer sans rien perdre
  d'autre. »
- **Chercher, pas deviner.** La cause et la correction se saisissent, ou se repèrent parmi toutes les lignes du
  document. Une question peut offrir peu de choix si une autre demande de saisir la réponse : cliquer au hasard ne
  suffit jamais à réussir.
- **Aider sans donner la réponse.** Le premier indice dit **où** regarder ; le dernier explique **comment** faire,
  sans donner la réponse. Après une vérification ratée, la correction nomme la question à revoir et la leçon utile.
- **Réponses fermées.** Choisir, associer, repérer une ligne, saisir une valeur ou un mot, ou modifier un fichier
  du terminal simulé. Pas de code libre à corriger : le défi « de programmation » du cahier attend `LAB-003-F05`.
- **Une seule cause juste,** ou toutes les causes justes acceptées. Un fait dont dépend la réponse figure dans les
  documents.
- **Aucune pression :** ni chronomètre, ni date limite, ni nombre d'essais, ni classement.
- **Points.** 100 points à la première réussite enregistrée, une seule fois, même avec tous les indices (DEC-011,
  DEC-021, DEC-023). Rien pour un essai raté.
- **Un défi ne compte pas** dans une leçon, un parcours ou un badge, comme un projet (DEC-026).

## Les premiers défis proposés

| Sujet | Situation | Leçons reliées |
| --- | --- | --- |
| Diagnostic | Un boîtier bloqué au démarrage (exemple ci-dessus) | 25, 26 et 27 |
| Kernel | Un matériel présent et bien décrit n'apparaît pas : trouver ce qui manque à son pilote. Extrait de `.config`, modules disponibles et modules chargés sont fournis. | 13, 20 et 21 |
| Device Tree | Un composant I²C n'est pas reconnu : une seule erreur dans son nœud, à trouver avec le schéma de câblage et l'extrait de binding | 30, 31 et 32 |

Les défis réseau et programmation attendent leurs cours ; le « défi projet » du cahier est couvert par les projets.
Le composant I²C et ses valeurs diffèrent de ceux de la leçon 32 et du projet 2. Trois défis suffisent pour
commencer.

## Ce que voit l'élève

- **Accès.** À la fin de la dernière leçon utile, un second lien : « Défi : Un boîtier bloqué au démarrage ».
  Chaque défi appartient à un seul parcours, où il suit cette leçon, avec « À essayer » ou « Réussi ». Il est
  trouvé par la recherche.
- **Sur l'accueil.** Un seul défi par parcours : le premier non réussi dont les leçons utiles sont terminées.
  Réussi, il n'y est plus proposé. Toutes les leçons terminées, les défis restants sont cités après les projets.
  « Reprendre » reste réservé aux leçons. Une réussite suffit pour quitter la première visite ; les points
  s'affichent, sans « 0 leçon terminée ».
- **La page.** Titre, « Simulation : aucun système réel », leçons conseillées, situation, documents, questions,
  vérification, indices, corrigé.
- **Relire une leçon** ouvre un nouvel onglet et ne change ni l'essai ni « Reprendre », comme dans un projet
  (DEC-026).
- **À la réussite :** « Défi réussi. 100 points gagnés. », puis le nouveau niveau s'il y a lieu, l'explication de
  la cause et « Retour au parcours ».

| Situation | Comportement attendu |
| --- | --- |
| Leçons conseillées non terminées | Le défi reste ouvert, avec leurs liens. |
| Réussite non enregistrée | « Non enregistré sur cet appareil. », aucun point ; « Réessayer ». |
| Défi déjà réussi | « Vous l'aviez déjà réussi. » Aucun point de plus. |
| Import | Les défis réussis s'ajoutent, comptés à part des leçons. |
| Progression illisible ou en cours de lecture | Le défi reste utilisable ; son état n'est pas affiché. |
| Nouvelle version du défi | La réussite est gardée. |
| Leçon utile retirée | Le défi repasse en brouillon, ou change de leçon, dans la même PR. Les réussites restent. |
| Défi retiré | Son titre reste sous « Autres réussites », ses points restent. |
| Hors connexion | Gardé en entier après une ouverture en ligne, documents, indices et corrigé compris. Sinon, « Connexion nécessaire ». |
| Document plus large que l'écran | À 360 px, il défile dans son cadre, au doigt et au clavier. |

**Clavier et lecteur d'écran.** Chaque document a un titre et ses lignes sont numérotées en texte. Repérer une
ligne se fait par une liste de choix, sans viser à la souris. Le résultat est annoncé une fois et prend le focus.

## Écrire et contrôler un défi

Un défi a un identifiant stable, une version, un titre, son parcours, au moins trois leçons utiles publiées, une
situation, des documents avec leur nature et leur version, des questions, deux indices au moins, un corrigé et une
erreur probable expliquée.

La publication est refusée si un de ces éléments manque, si le corrigé ne réussit pas, si l'état de départ réussit
déjà, si une leçon utile n'est pas publiée, si un identifiant est en double, ou si le défi n'a pas été relu par une
personne qui connaît le sujet ([OPS-001-F03](OPS-001-contenu-dependances.md)).

Restent au relecteur : un indice qui donne la réponse, une seconde cause possible, une cause trouvée en essayant
toutes les réponses, un nom réel dans un document.

**Un extrait de journal est présenté pour ce qu'il est :** écrit pour le défi, ou capturé sur une version et un
matériel nommés. Il ne contient ni nom, ni adresse réelle, ni secret.

## Traçabilité et recette future

`GAME-002` → `GAME-002-F02` → `GAME-002-US02` (T04 à T06). Cahier §6.4. **Aucun de ces essais n'est encore
exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| GAME-002-T04 : résoudre un défi | TEST-GAME-002-08 | Défi de l'exemple → répondre « bootloader », puis `/dev/mmcblk0p3`, puis juste, avec et sans `root=` → explication et leçon utile à chaque erreur, travail gardé, puis « Défi réussi. 100 points gagnés. » |
| GAME-002-T04 | TEST-GAME-002-09 | Demander tous les indices, puis réussir → 100 points. Voir le corrigé → essai terminé sans réussite ; recommencer et réussir → 100 points. Réussir encore → aucun point. Répondre, recharger → départ, indices refermés, réussite gardée. |
| GAME-002-T04 | TEST-GAME-002-10 | Écriture refusée → aucun point annoncé ; « Réessayer » → 100 points, une fois. Même réussite dans deux onglets, puis import → une seule réussite, défis comptés à part. Défi retiré → sous « Autres réussites », points gardés. Nouvelle version, ou leçon utile retirée → réussite gardée. |
| GAME-002-T05 : proposer un défi | TEST-GAME-002-11 | Aucune leçon faite → ouvrir le défi depuis le parcours → accessible, leçons conseillées ; rien sur l'accueil. Terminer ses leçons utiles → ligne sur l'accueil, « Reprendre » inchangé, aucun badge ni parcours modifié. Le réussir → la ligne montre le défi suivant ou disparaît. Relire une leçon pendant l'essai → nouvel onglet, réponses intactes. Chercher son titre → défi trouvé. Défi réussi sans aucune leçon → points affichés, sans « 0 leçon terminée ». Toutes les leçons terminées → défis restants cités après les projets. Progression illisible → défi utilisable, sans état. |
| GAME-002-T05 | TEST-GAME-002-12 | Clavier, lecteur d'écran, 360 px, « Très grande » → lire les documents, choisir une ligne, vérifier → numéros lus, résultat annoncé une fois, page non élargie. Réseau coupé après une ouverture → défi complet ; jamais ouvert → « Connexion nécessaire ». |
| GAME-002-T06 : contrôler un défi | TEST-GAME-002-13 | Deux leçons utiles, corrigé faux, départ déjà réussi, document sans nature ni version, un seul indice, aucune erreur probable, leçon utile non publiée, identifiant en double, relecture absente → contrôler → refus dans chaque cas. Leçon utile retirée et défi en brouillon dans la même PR → accepté. |

## Décisions et hypothèses

**Déjà fixé :** défis après le lancement (DEC-017) ; règles des exercices (DEC-011) ; 100 points (DEC-021) ; une
seule attribution (DEC-023) ; relecture par une personne (DEC-043).

**Hypothèses :** les leçons 13, 20, 21, 25 à 27 et 30 à 32 gardent leur sujet ; le contenu des défis 2 et 3 sera
écrit après elles.

**Accepté ensuite (DEC-049) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Aucun défi du jour ni de la semaine, **écart au cahier §6.4 et à l'audit §2 (GAME-003)** | Revenir par envie, pas par peur de manquer. Moins de contenu à produire. | Un défi mis en avant chaque semaine. |
| Tous les défis rapportent 100 points | Une seule règle ; un défi trop simple reste un exercice. | Plusieurs niveaux de difficulté. |
| Au moins trois leçons reliées | C'est ce qui distingue un défi d'un exercice. | Aucun minimum. |
| Règles des exercices et des corrections appliquées aux défis : indices sans perte de points, réponses effacées au rechargement, **ce qui étend DEC-011, DEC-012 et DEC-041** | Une seule règle à retenir. | Des points en moins, ou des réponses gardées. |
| 100 points même après avoir vu le corrigé, puis recommencé | Même règle que l'exercice. Limite : on peut répondre de mémoire. | D'autres données au nouvel essai. |
| Deux indices au moins, un seul dans un exercice | Un défi est plus long. | Même minimum. |
| Défi proposé en fin de leçon et sur l'accueil ; une réussite fait quitter la première visite, **ce qui complète DEC-015 et DEC-017** | Il arrive au bon moment. | Dans le parcours seulement. |
| Leçon relue dans un nouvel onglet ; import, recherche, adresse et cache comme un projet, **ce qui étend DEC-019, DEC-026, DEC-027, DEC-030 et DEC-032** | Même traitement que les projets. | Accès par le parcours seulement. |
| Au moins une réponse à saisir ou à repérer parmi beaucoup | On ne réussit pas en cliquant au hasard. | Des choix seulement. |
| Relecture humaine exigée pour un défi, **ce qui étend DEC-043** | Une panne mal décrite apprend une erreur. | Relecture conseillée. |
| Défi hors des badges et des parcours, **ce qui étend DEC-026** | Un défi ajouté ne rouvre pas un parcours terminé. | Un badge pour les défis. |
| Trois premiers défis : diagnostic, Kernel, Device Tree | Leurs leçons sont prévues au lancement. | Commencer par un seul. |

## Revue spécialisée

**Consultés :** `ela-defis-revision`, `ela-demarrage` et `ela-exigences`.

| Constat | Traitement |
| --- | --- |
| **Bloquant :** `unknown-block(0,0)` désignait une autre panne | Corrigé en `(179,3)` après lecture du code de Linux 6.12. |
| Question à deux réponses justes ; réponse trouvée en cliquant | Question précisée ; correction à saisir. |
| Aucun indice dans l'exemple | Deux indices ajoutés. |
| Défi Kernel : un pilote « intégré » n'explique pas la panne | Situation réécrite. |
| Accueil, retrait d'une leçon et choix nouveaux incomplets | Complétés, avec leurs tests. |
| Contre-relecture : explication fausse de `rootwait` | Corrigée après lecture du même code. |

Contre-relecture favorable des trois profils. Dernières retouches reprises de leurs textes, sans nouvelle
relecture.

## Passation

- **Leçon 27 :** prendre une autre panne ou un autre journal que ce défi.
- **`GAME-001-F01` :** ajouter la ligne « Défi réussi, 100 » au barème affiché, au premier défi publié.
- **`GAME-002-F01` :** trois défis portent le total à 2 060 points, et un seul défi donne déjà le niveau 2 : revoir
  les seuils.
- **`EDU-002-F05`, `GAME-001-F02` et `USER-001-F02` :** « défi réussi », nouvelle nature de réussite, et nouveau
  format de sauvegarde.
- **`EDU-001`, `OPS-001-F03` et `UI-001-F01` :** défi dans le catalogue, la liste des identifiants, les relectures
  et la navigation.
- **`USER-001-F01` à `F03`, `EDU-003-F01`, `CORE-001-F01` et `F03` :** ligne d'accueil, réussite, import,
  recherche, adresse `defis/<id>/` et cache.
- **Relecture Linux humaine :** le premier défi, avec une version du noyau et un journal obtenu réellement si
  possible.

**Suite :** `GAME-003-F01`, régularité.

## Sources

Consultées le 27 décembre 2026 : code de Linux 6.12,
[init/do_mounts.c](https://github.com/torvalds/linux/blob/v6.12/init/do_mounts.c) pour le texte des messages, et
[block/early-lookup.c](https://github.com/torvalds/linux/blob/v6.12/block/early-lookup.c) pour le numéro d'une
partition absente. Il n'a pas été exécuté. Les documents du défi sont des créations du projet.
