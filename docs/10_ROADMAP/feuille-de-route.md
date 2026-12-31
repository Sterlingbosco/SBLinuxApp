# Feuille de route

Phase documentaire 10 · **Proposée le 31 décembre 2026, rien n'est développé** · Du lancement `1.0.0` à la suite.

**Pour qui :** le mainteneur, qui choisit l'ordre, et toute personne qui veut savoir ce qui vient ensuite.

Le détail du lancement est dans le [plan de développement](../08_PLAN_DEVELOPPEMENT/plan-de-developpement.md) : il n'est
pas recopié ici.

## L'idée

1. **Une étape à la fois** ([choix 3](#à-arbitrer), proposé).
2. **Des étapes nommées, sans numéro réservé.** Le numéro publié suit ce que l'élève constate
   ([`OSS-001-F04`](../02_FUNCTIONAL_SPECIFICATIONS/OSS-001-versions-livraison.md)) : `1.1.0` pour un ajout, `2.0.0` si
   une promesse s'arrête ou si l'élève doit agir. Le cadrage demandait MVP, 1.0, 1.5 et 2.0 ; DEC-045 s'en écarte déjà :
   le MVP sort en `1.0.0`.
3. **Aucun service en ligne sans les conditions d'[`OPS-001-F04`](../02_FUNCTIONAL_SPECIFICATIONS/OPS-001-exploitation.md)**
   (DEC-054). Tout reste un site statique jusque-là.

## Les étapes

| Étape | Ce que l'élève y gagne | Cas de recette | Service en ligne |
| --- | --- | ---: | --- |
| **0. Lancement `1.0.0`** | 32 leçons, quiz, exercices, terminal simulé, deux projets, hors ligne | 532 | Non |
| **1. Revenir et progresser** | Notes, révisions, historique, progression détaillée, niveaux, défis, régularité | 38 | Non |
| **2. De nouveaux cours** | La suite du programme et d'autres projets | à écrire | Non |
| **3. Pratiquer plus loin** | Ateliers simulés (noyau, pilotes, réseau) et travaux pratiques sur son propre ordinateur | 27 | Non |
| **4. En anglais** | Le site et des cours en anglais | 9 | Non |
| **5. Avec un service** | Compte, synchronisation, compilation à distance | 27 | **Oui** |

L'ordre des étapes 1 à 5 est le [choix 1](#à-arbitrer). Le service est proposé en dernier parce que lui seul demande un
budget, un suivi et, pour les comptes, des données personnelles.

Une correction urgente (sécurité, élément contesté, erreur qui trompe) n'attend pas l'étape suivante. Chaque version,
même corrective, demande l'accord du mainteneur.

### 0. Lancement

| Rubrique | Contenu |
| --- | --- |
| Objectif | Une première version utile, sans compte, sur ordinateur et téléphone |
| Fonctionnalités | Les 45 fonctionnalités de la [matrice](../09_ASSURANCE_QUALITE/matrice-de-tracabilite.md) |
| Dépend de | Accords du lot 0 ; personnes débutante et relectrice |
| Livrables | Site publié, sources, notes, compte rendu de recette |
| Risques | Ceux du plan, et ceux [du projet](#risques-du-projet) |
| Sortie | Les listes « Toujours », « version accessible au public » et « lancement » d'`OSS-001-F04`, puis l'accord propre à cette livraison |

### 1. Revenir et progresser

| Rubrique | Contenu |
| --- | --- |
| Objectif | Donner une raison de revenir sans pression : ni rappel, ni série quotidienne |
| Fonctionnalités | `USER-002-F01` à `F03`, `GAME-002-F01` et `F02`, `GAME-003-F01` |
| Dépend de | La date, le jour et les questions fausses, enregistrés dès le lancement (DEC-050, DEC-051) ; un nouveau format de progression pour les révisions et les défis ([modèle](../05_DATA_MODEL/modele-de-donnees.md)) ; une personne qui relit les défis |
| Livrables | Pages d'historique, de progression et de notes ; trois premiers défis relus ; conversion des données |
| Risques | Une conversion qui perd des acquis ; des notes que l'élève croyait sauvegardées ailleurs |
| Sortie | Progression et export de chaque format publié, et de la version précédente, ouverts directement ; défis relus (DEC-049) |

### 2. De nouveaux cours

| Rubrique | Contenu |
| --- | --- |
| Objectif | Aller au-delà du lancement : les 25 chapitres reportés des niveaux 0 à 4 (DEC-006), les niveaux 5 à 13 et les six autres projets du cahier §8 |
| Fonctionnalités | Aucune nouvelle pour les leçons : le format sert tel quel, à vérifier sur le premier module. Certains projets demandent une vraie compilation, dont le projet du pilote : ils attendent les travaux pratiques de l'étape 3 |
| Dépend de | Plans de leçons et fiches à écrire, comme en phase 7 ; une personne qui relit chaque sujet |
| Livrables | Des modules relus, avec leurs exercices |
| Risques | Aucune personne pour relire un sujet pointu ; une leçon qui exige du matériel sans le dire |
| Sortie | Chapitres reportés du niveau 2 et modules des niveaux 6 et 7 en ligne ([choix 3](#à-arbitrer)) ; l'ajout ne touche que `contenu/` (TEST-OPS-001-59) |

Ces leçons sont celles que l'étape 3 attend. Les autres cours continuent ensuite, à côté des étapes suivantes.

### 3. Pratiquer plus loin

| Rubrique | Contenu |
| --- | --- |
| Objectif | Essayer des gestes de noyau, de pilotes et de réseau, **en simulation annoncée comme telle**, puis en vrai chez soi |
| Fonctionnalités | `LAB-003-F01` à `F04`, et l'étape A de `F05` (guides sur l'ordinateur de l'élève, sans serveur) |
| Dépend de | Les leçons des niveaux 2, 6 et 7, donc de l'étape 2 ; « TP réussi », un nouvel acquis, donc un nouveau format (DEC-052) |
| Livrables | Ateliers et travaux pratiques essayés et relus, page « Où pratiquer ? » |
| Risques | Un élève croit avoir agi sur du matériel ; un résultat faux pour une version du noyau ou d'un outil |
| Sortie | Chaque atelier dit ce qu'il simule, chaque travail pratique ses versions et sa date d'essai ; relecture humaine |

### 4. En anglais

| Rubrique | Contenu |
| --- | --- |
| Objectif | Ouvrir le site à des personnes qui lisent l'anglais |
| Fonctionnalités | `I18N-001-F02` |
| Dépend de | Le socle entier, au moins un module et ses définitions ; une personne qui lit les deux langues (DEC-055) |
| Livrables | Textes `en`, contrôle de parité, avis de traduction en retard |
| Risques | Chaque correction française à reporter ; une traduction non relue |
| Sortie | Parité contrôlée ; relecture complète avant ouverture |

### 5. Avec un service

| Rubrique | Contenu |
| --- | --- |
| Objectif | Retrouver sa progression sur un autre appareil ; compiler sans rien installer |
| Fonctionnalités | `OPS-001-F04`, puis `USER-003-F01` et `F02`, et l'étape B de `LAB-003-F05` |
| Dépend de | Pour tout service, les neuf conditions d'ouverture d'`OPS-001-F04`, dont domaine propre, avis juridique et remplaçant ; pour la compilation, les quatorze conditions de `LAB-003-F05` en plus |
| Livrables | Service, sauvegardes essayées, procédure de fermeture |
| Risques | Fuite de données ; coût ; abus de la compilation ; une personne seule pour répondre aux pannes |
| Sortie | Conditions remplies avec leur preuve ; départ du mainteneur à l'ouverture et à chaque mise à jour, hors accord permanent |

Comptes et compilation sont **deux décisions séparées** : l'un peut ouvrir sans l'autre.

## Backlog après le lancement

Les [fonctionnalités déjà spécifiées](../02_FUNCTIONAL_SPECIFICATIONS/), dans l'ordre proposé. Le nombre de cas donne une
idée de la taille, pas une durée. « Attend » liste les dépendances ; le reste de l'ordre est une préférence.

| Rang | Fonctionnalité | Étape | Cas | Attend |
| ---: | --- | --- | ---: | --- |
| 1 | `USER-002-F01` notes, favoris et « À revoir » | 1 | 7 | Sa propre base |
| 2 | `USER-002-F02` historique et révisions | 1 | 7 | Rang 1 (marques « À revoir ») ; nouveau format |
| 3 | `USER-002-F03` progression détaillée | 1 | 5 | Rang 2 |
| 4 | `GAME-003-F01` régularité | 1 | 6 | — |
| 5 | `GAME-002-F01` niveaux | 1 | 7 | — |
| 6 | `GAME-002-F02` défis guidés | 1 | 6 | Nouveau format ; relecture |
| 7 | `LAB-003-F04` comparaison et « Où pratiquer ? » | 3 | 4 | — |
| 8 | `LAB-003-F05` étape A : travaux pratiques chez soi | 3 | 5 | Leçons du sujet ; nouveau format |
| 9 | `LAB-003-F01` noyau | 3 | 5 | Leçons du niveau 2 |
| 10 | `LAB-003-F02` pilotes | 3 | 6 | Rang 9 ; leçons du niveau 6 |
| 11 | `LAB-003-F03` réseau | 3 | 7 | Leçons du niveau 7 |
| 12 | `I18N-001-F02` traduction | 4 | 9 | Socle stable |
| 13 | `OPS-001-F04` exploitation | 5 | 9 | Ses conditions d'ouverture |
| 14 | `USER-003-F01` compte | 5 | 7 | Rang 13 |
| 15 | `USER-003-F02` synchronisation | 5 | 9 | Rang 14 |
| 16 | `LAB-003-F05` étape B : compilation à distance | 5 | 2 | Rang 13 ; quatorze conditions |

Le backlog du lancement est le plan : 107 tâches, avec leurs priorités.

**Sans fiche à ce jour,** donc sans rang : nouveaux parcours et projets (étape 2), simulation de panne et éditeur Device
Tree enrichi, environnement Linux complet dans le navigateur, classement, certificats, défis communautaires. Chacun
demande d'abord sa spécification.

## Jalons, et ce qu'il faut obtenir

Pas de date ([choix 2](#à-arbitrer)) : un jalon est atteint quand son résultat se constate.

| Jalon | Tâche du plan | À obtenir avant, ou à décider à ce moment |
| --- | --- | --- |
| Contrôle des documents actif | 0.1 | Lecture et fusion de la PR nº 39 ; accord pour rendre « Documents » obligatoire |
| Le code peut commencer | 0.4 | **Accord écrit du mainteneur pour commencer le code** ; catalogue et format de leçon (0.2) ; qui fusionne les PR de code (choix 6 du plan) ; phases 9 à 11 finies |
| Contenus lus | 1.6 | En-tête des leçons lu une seule fois ([à arbitrer](../05_DATA_MODEL/contenus.md)) |
| Hors connexion | 1.33 | Champ `format` de la liste et reprise d'une leçon incomplète ([à arbitrer](../05_DATA_MODEL/progression.md)) |
| Leçon témoin essayée | 0.5 | Une personne débutante et une relectrice |
| Essais sur appareils | 1.41 et 1.43 | Un iPhone, un Android, les lecteurs d'écran ; un dépôt temporaire |
| Preuve faite | 1.44 | À ce moment : continuer, corriger ou revoir ; durée limite des contrôles |
| Cours écrits | 5.1 à 5.7 | Bilan 1.44 et décision du mainteneur après l'essai 0.5 |
| Cours relus et essayés | 5.8 et 5.9 | Relecture Linux de tous les contenus ; essais de débutants |
| Version d'essai | après 6.4 | Privée par défaut ; publique, elle suit les mêmes conditions et le même accord qu'une mise en ligne |
| Première publication, essai public compris | 6.8 à 6.10 | Recette (6.9) pour `1.0.0` ; nom, adresse et contact ; question à la Linux Foundation (DEC-042) ; lots fusionnés sans relecture lus ; **accord propre à cette livraison (DEC-045)** |
| Chaque étape suivante | — | Accord du mainteneur pour sa version ; pour l'étape 5, départ selon DEC-054 |

- **L'adresse choisie en 6.8 pèse sur l'étape 5.** Elle demande un domaine propre, et changer d'adresse fait perdre les
  acquis à qui n'a pas exporté.
- **Avant la version qui suit `1.0.0` :** dire si la sortie normale d'un ancien navigateur change le numéro majeur
  ([à arbitrer](../09_ASSURANCE_QUALITE/strategie-de-test.md)).

## Tailles et planning

Le lancement compte 16 tâches **S**, 65 **M** et 26 **L**. Aucune durée n'a été mesurée. **Le planning indicatif est donc
un ordre**, avec le [chemin le plus long](../08_PLAN_DEVELOPPEMENT/plan-de-developpement.md#le-chemin-le-plus-long) du
lancement. Après la preuve, les tâches réellement faites donneront une première mesure.

## Risques du projet

Les risques techniques du lancement sont dans le plan.

| Risque | Effet | Réponse |
| --- | --- | --- |
| Une seule personne décide, lit et publie | Tout attend ; rien n'est relu par un second regard | Petits lots ; chercher une personne relectrice avant le lot 5 |
| Documents fusionnés sans lecture humaine | Une règle fausse découverte pendant le code | Les lire avant la première publication (DEC-043) ; corriger par une nouvelle décision |
| Rien n'a été programmé | Une hypothèse des documents peut tomber | La preuve du lot 1, avant le reste |
| Nom « Linux » et marque | Renommer le site | Question à la Linux Foundation avant toute mise en ligne (DEC-042) |
| Stockage du navigateur effacé | Progression perdue, surtout sur téléphone | Export, et demande de conservation ; aucune promesse |
| Changement d'adresse | Acquis inaccessibles | Choisir l'adresse avant le lancement |
| Cours inexacts | L'élève apprend une erreur | Sources par version ; relecture Linux obligatoire |
| Plusieurs changements de format | Conversions à garder pour toujours | Conversion essayée depuis chaque format publié |

## Livrer

Les règles sont celles d'[`OSS-001-F04`](../02_FUNCTIONAL_SPECIFICATIONS/OSS-001-versions-livraison.md) et
d'[`OPS-001-F02`](../02_FUNCTIONAL_SPECIFICATIONS/OPS-001-mise-en-ligne.md) :

- Le **contenu essayé est celui qui est publié**. Les fichiers sont fabriqués une fois après la fusion, contrôlés, puis
  envoyés sans nouvelle fabrication.
- La fusion de la PR de livraison, l'étiquette et l'approbation de l'envoi (sous 24 heures) reviennent au mainteneur.
  L'accord permanent ne les couvre pas.
- Des versions d'essai avant le lancement ; une réparation passe par une nouvelle version.

## Prêt, puis terminé

| | Prêt à commencer (*Definition of Ready*) | Terminé (*Definition of Done*) |
| --- | --- | --- |
| **Une tâche** | Les [prérequis communs](../08_PLAN_DEVELOPPEMENT/plan-de-developpement.md#lire-une-tâche) du plan | [Quand une tâche est-elle finie ?](../08_PLAN_DEVELOPPEMENT/plan-de-developpement.md#quand-une-tâche-est-elle-finie-) |
| **Une étape** ([choix 4](#à-arbitrer)) | Étape précédente en ligne ; fiches acceptées, ou plans de leçons pour des cours ; reports des « Passation » de ces fiches faits ; tâches écrites et ordonnées comme au plan ; cas de recette placés | Cas exigés par `OSS-001-F04` réussis ; un manque sur les essais seulement, accepté par le mainteneur avec sa raison écrite, jamais sur une relecture ; version publiée et vérifiée |

## À arbitrer

| Choix proposé | Raison | Autre possibilité |
| --- | --- | --- |
| 1. Après le lancement : revenir et progresser, nouveaux cours, ateliers, anglais, puis service ; dans chaque étape, les rangs du backlog | La première étape emploie des données enregistrées dès le premier jour ; les ateliers attendent des cours ; le service coûte et engage | Nouveaux cours d'abord : plus à apprendre, mais rien de plus pour revenir |
| 2. Ni date ni durée, comme pour le plan ; ordre revu après chaque étape | Aucune mesure n'existe | Donner des dates indicatives, sans base |
| 3. Une étape à la fois. L'étape 2 se ferme avec les chapitres reportés du niveau 2 et les modules des niveaux 6 et 7 ; les autres cours continuent à côté, un module par version | Une seule personne décide et publie ; sans borne, l'étape 2 bloquerait tout | Fermer l'étape 2 quand tous les cours sont écrits, ou mener deux étapes en parallèle |
| 4. Une étape est prête et terminée selon le tableau ci-dessus | Reprend les règles du lancement | Décider au cas par cas |

## Relectures et passation

Deux lectures en lecture seule le 31 décembre 2026 (`ela-pilotage`, `ela-gouvernance`). Toutes deux ont relevé des
points bloquants, corrigés.

| Profil | Constats et traitement |
| --- | --- |
| `ela-pilotage` | Dépendances fausses : travaux pratiques placés derrière un service, ateliers sans leurs cours, révisions avant les marques, conditions d'un service mal attribuées, étape 2 sans fin. Corrigé ; la fin de l'étape 2 est proposée au choix 3. |
| `ela-gouvernance` | Accords omis (début du code, livraison, service), règle de fin trop permissive, phrase contraire à DEC-056. Corrigé. |

Ces avis ne valent pas validation humaine.

**Suite documentaire :** la préparation au code (11).
