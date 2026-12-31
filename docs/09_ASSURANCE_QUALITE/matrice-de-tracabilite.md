# Matrice de traçabilité

Phase documentaire 9 · **Établie le 31 décembre 2026, aucun test n'est encore écrit ni joué** · Suite de la
[stratégie de test](strategie-de-test.md).

Elle relie chaque exigence à ses fonctionnalités, histoires, tâches et cas de recette, puis aux tâches du
[plan de développement](../08_PLAN_DEVELOPPEMENT/plan-de-developpement.md). Le détail de chaque cas, avec son état de
départ, son action et son résultat attendu, reste **dans la fiche** : il n'est pas recopié ici. Les tâches techniques
`LAB-001-T22` à `T27` et `LAB-002-T17` à `T21` sont dans les contrats de la phase 6, avec leurs preuves P.

Elle porte sur les **534 cas de recette du lancement**, répartis sur 45 fonctionnalités. Les 101 cas des
fonctionnalités prévues après le lancement restent dans leurs fiches.

**Chaîne complète :** exigence (le domaine et son critère) → fonctionnalité → histoire → tâche fonctionnelle → cas de
recette → tâche du plan qui le termine.

## A. Socle · CORE-001

**Critère d'acceptation (WBS) :** MVP : ouvrir une leçon sous le chemin du dépôt hors connexion après cache ; une mise à jour n'efface pas les acquis.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **CORE-001-F01** [configuration et chemins Pages](../02_FUNCTIONAL_SPECIFICATIONS/CORE-001-adresses.md) | CORE-001-US01 | CORE-001-T01 à T04 | TEST-CORE-001-01 à 08 | 1.32, 2.1, 3.10, 6.6, 6.10 |
| **CORE-001-F02** [manifeste et installation](../02_FUNCTIONAL_SPECIFICATIONS/CORE-001-installation.md) | CORE-001-US02 | CORE-001-T05 à T08 | TEST-CORE-001-09 à 20 | 1.40, 3.11 |
| **CORE-001-F03** [cycle de cache](../02_FUNCTIONAL_SPECIFICATIONS/CORE-001-cache.md) | CORE-001-US03 | CORE-001-T09 à T13 | TEST-CORE-001-21 à 35 | 1.34, 1.35, 1.37, 1.39, 1.41, 4.9 |
| **CORE-001-F04** [récupération après mise à jour](../02_FUNCTIONAL_SPECIFICATIONS/CORE-001-mise-a-jour.md) | CORE-001-US04 | CORE-001-T14 à T18 | TEST-CORE-001-36 à 55 | 1.36, 1.37, 1.38, 1.39, 3.2 |

## A. Interface · UI-001

**Critère d'acceptation (WBS) :** MVP : finir un quiz à 360 px et au clavier sans geste exclusif ni information donnée par la seule couleur.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **UI-001-F01** [navigation desktop/mobile](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-navigation.md) | UI-001-US01 | UI-001-T01 à T05 | TEST-UI-001-01 à 15 | 1.4, 1.31, 1.32, 1.41, 3.1, 3.5, 3.10 |
| **UI-001-F02** [composants et focus](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-composants-focus.md) | UI-001-US02 | UI-001-T06 à T10, T17 | TEST-UI-001-16 à 31, 60 à 65 | 1.28, 3.1, 3.4, 3.5, 3.7, 3.8, 4.1, 4.12 |
| **UI-001-F03** [états vides/erreurs](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-etats-erreurs.md) | UI-001-US03 | UI-001-T11 à T15 | TEST-UI-001-32 à 45, 66 | 1.29, 3.3, 3.7 |
| **UI-001-F04** [illustrations et mouvement réduit](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-illustrations-mouvement.md) | UI-001-US04 | UI-001-T16 à T20 | TEST-UI-001-46 à 59 | 2.6, 3.5, 4.11, 4.12 |

## B. Catalogue · EDU-001

**Critère d'acceptation (WBS) :** MVP : quatre parcours, aucun prérequis introuvable et accès direct à la leçon suivante.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **EDU-001-F01** [parcours → module → leçon](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-catalogue.md) | EDU-001-US01 | EDU-001-T01 | TEST-EDU-001-01 | 2.2 |
| **EDU-001-F02** [prérequis et ordre](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-catalogue.md) | EDU-001-US01 | EDU-001-T02, T05 | TEST-EDU-001-02, 05 | 3.1 |
| **EDU-001-F03** [ressources et versions](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md) | EDU-001-US02 | EDU-001-T08 à T10 | TEST-EDU-001-08 à 14 | 4.7, 4.9, 5.8, 6.7 |
| **EDU-001-F04** [catalogue FR](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-couverture-mvp.md) | EDU-001-US01 | EDU-001-T03, T04, T06, T07 | TEST-EDU-001-03, 04, 06, 07 | 2.2, 3.1, 3.10 |

## B. Leçon et découverte · EDU-002 / EDU-003

**Critère d'acceptation (WBS) :** MVP : les 30 leçons minimales sont lisibles indépendamment des composants de navigation ; une recherche vide explique comment continuer.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **EDU-002-F01** [format d'une leçon](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md) | EDU-002-US01 | EDU-002-T01 à T04 | TEST-EDU-002-01 à 05 | 2.3, 4.2, 5.3, 5.5 |
| **EDU-003-F01** [index de recherche](../02_FUNCTIONAL_SPECIFICATIONS/EDU-003-recherche.md) | EDU-003-US01 | EDU-003-T01 à T05 | TEST-EDU-003-01 à 12 | 4.3, 4.4 |
| **EDU-003-F02** [glossaire et renvois](../02_FUNCTIONAL_SPECIFICATIONS/EDU-003-glossaire.md) | EDU-003-US02 | EDU-003-T06 à T08 | TEST-EDU-003-13 à 19 | 4.5, 4.6, 5.8 |

## C. Évaluation · EDU-002

**Critère d'acceptation (WBS) :** MVP : réponse fausse expliquée, nouvelle tentative possible ; distinguer consultation, tentative et validation. Évaluations de certification ultérieures.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **EDU-002-F02** [quiz et tentatives](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-quiz.md) | EDU-002-US02 | EDU-002-T05 à T09 | TEST-EDU-002-06 à 16 | 1.12, 1.24, 1.25, 1.35, 1.37, 2.3 |
| **EDU-002-F03** [exercice et indices](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-exercice.md) | EDU-002-US03 | EDU-002-T10 à T16 | TEST-EDU-002-17 à 33, 64 | 1.28, 1.37, 2.3, 4.1, 4.2 |
| **EDU-002-F04** [correction](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-correction.md) | EDU-002-US04 | EDU-002-T17 à T20 | TEST-EDU-002-34 à 44 | 1.12, 1.28, 2.4, 3.12, 4.1, 5.9 |
| **EDU-002-F05** [événement de réussite](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-reussite.md) | EDU-002-US05 | EDU-002-T21 à T24 | TEST-EDU-002-45 à 63 | 1.18, 1.29, 3.7, 3.12 |

## D. Terminal · LAB-001

**Critère d'acceptation (WBS) :** MVP : vérifier le résultat d'une manipulation plutôt que le seul texte tapé ; aucune commande exécutée sur l'hôte.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **LAB-001-F01** [système de fichiers virtuel](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-systeme-fichiers.md) | LAB-001-US02 | LAB-001-T06 à T08 | TEST-LAB-001-02 à 08, 54 | 1.13, 1.15, 1.16, 1.28, 1.35 |
| **LAB-001-F02** [commandes autorisées](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-commandes.md) | LAB-001-US01 | LAB-001-T01, T09 à T11 | TEST-LAB-001-01, 09 à 17, 53, 57 | 1.15, 1.26, 4.14, 4.15 |
| **LAB-001-F03** [prompt, historique et aide](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-aide-historique.md) | LAB-001-US03 | LAB-001-T12 à T14 | TEST-LAB-001-18 à 28, 55, 56 | 1.26, 1.27 |
| **LAB-001-F04** [vérification de l'état attendu](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-verification.md) | LAB-001-US04 | LAB-001-T15 à T18 | TEST-LAB-001-29 à 41 | 1.17, 1.28, 1.35, 2.5, 4.15 |
| **LAB-001-F05** [réinitialisation](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-reinitialisation.md) | LAB-001-US05 | LAB-001-T19 à T21 | TEST-LAB-001-42 à 52 | 1.28, 1.35, 1.37, 4.15 |

## D. Visualisations · LAB-002

**Critère d'acceptation (WBS) :** Illustrations dans les cours MVP ; simulation de panne et éditeur enrichi après validation d'un besoin. Un validateur pédagogique n'est pas `dtc`.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **LAB-002-F01** [séquence de démarrage](../02_FUNCTIONAL_SPECIFICATIONS/LAB-002-demarrage.md) | LAB-002-US01 | LAB-002-T01 à T05 | TEST-LAB-002-01 à 12 | 2.6, 4.12, 5.4 |
| **LAB-002-F02** [nœuds/propriétés DTS](../02_FUNCTIONAL_SPECIFICATIONS/LAB-002-noeuds-proprietes.md) | LAB-002-US02 | LAB-002-T06 à T10 | TEST-LAB-002-13 à 26 | 2.6, 4.13, 5.5 |
| **LAB-002-F03** [lien matériel/noyau](../02_FUNCTIONAL_SPECIFICATIONS/LAB-002-materiel-noyau.md) | LAB-002-US03 | LAB-002-T11 à T15 | TEST-LAB-002-27 à 38 | 4.13, 5.5 |

## E. Motivation · GAME-001/002/003

**Critère d'acceptation (WBS) :** MVP : le même événement rejoué ne rapporte pas deux fois les XP. Défis, seuils de niveaux et streak spécifiés séparément.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **GAME-001-F01** [barème XP](../02_FUNCTIONAL_SPECIFICATIONS/GAME-001-bareme.md) | GAME-001-US01 | GAME-001-T01 à T03 | TEST-GAME-001-01 à 07 | 1.18, 2.9, 3.2, 3.9 |
| **GAME-001-F02** [attribution unique](../02_FUNCTIONAL_SPECIFICATIONS/GAME-001-attribution.md) | GAME-001-US02 | GAME-001-T04 à T06 | TEST-GAME-001-08 à 17 | 1.18, 1.29, 2.1, 3.2, 3.7, 3.8 |
| **GAME-001-F03** [badges](../02_FUNCTIONAL_SPECIFICATIONS/GAME-001-badges.md) | GAME-001-US03 | GAME-001-T07 à T09 | TEST-GAME-001-18 à 26 | 1.18, 1.29, 2.9, 3.2, 3.7, 3.9 |

## F. Invité · USER-001

**Critère d'acceptation (WBS) :** MVP : rechargement et réimport conservent la progression ; un import invalide n'écrase rien.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **USER-001-F01** [tableau de bord et reprise](../02_FUNCTIONAL_SPECIFICATIONS/USER-001-tableau-de-bord.md) | USER-001-US01 | USER-001-T01 à T04 | TEST-USER-001-01 à 16, 55 | 3.2 |
| **USER-001-F02** [sauvegarde locale versionnée](../02_FUNCTIONAL_SPECIFICATIONS/USER-001-sauvegarde-locale.md) | USER-001-US02 | USER-001-T05 à T09 | TEST-USER-001-17 à 32, 54, 56 à 58 | 1.20, 1.21, 1.29, 3.2, 3.8 |
| **USER-001-F03** [export/import](../02_FUNCTIONAL_SPECIFICATIONS/USER-001-export-import.md) | USER-001-US03 | USER-001-T10 à T13 | TEST-USER-001-33 à 44, 59 à 61 | 3.6, 3.7, 3.8 |
| **USER-001-F04** [préférences](../02_FUNCTIONAL_SPECIFICATIONS/USER-001-preferences.md) | USER-001-US04 | USER-001-T14 à T16 | TEST-USER-001-45 à 53 | 3.5 |

## G. Projets · PROJ-001

**Critère d'acceptation (WBS) :** MVP : deux projets guidés, chacun avec production observable et corrigé. Les six autres projets du §8 restent au programme ultérieur.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **PROJ-001-F01** [découverte d'un système](../02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-decouverte-systeme.md) | PROJ-001-US01 | PROJ-001-T01 à T03 | TEST-PROJ-001-01 à 08 | 5.6 |
| **PROJ-001-F02** [lecture/configuration d'un Device Tree](../02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-device-tree.md) | PROJ-001-US02 | PROJ-001-T04 à T06 | TEST-PROJ-001-09 à 16 | 5.7 |
| **PROJ-001-F03** [étapes, livrable et grille d'évaluation](../02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-regles-communes.md) | PROJ-001-US03 | PROJ-001-T07 à T10 | TEST-PROJ-001-17 à 27 | 2.7, 4.8, 4.9, 4.10 |

## H. Infrastructure · OPS-001

**Critère d'acceptation (WBS) :** Gouvernance dès le démarrage ; au MVP déploiement du seul artefact vérifié et sans secrets client. Backend/monitoring distant différés.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **OPS-001-F01** [contrôles de PR](../02_FUNCTIONAL_SPECIFICATIONS/OPS-001-controles-pr.md) | OPS-001-US01, OPS-001-US02 | OPS-001-T01 à T03 | TEST-OPS-001-01 à 17, 58 | 0.1, 1.2, 1.3 |
| **OPS-001-F02** [build et déploiement Pages](../02_FUNCTIONAL_SPECIFICATIONS/OPS-001-mise-en-ligne.md) | OPS-001-US06 | OPS-001-T13 à T16 | TEST-OPS-001-40 à 47 | 6.4, 6.5, 6.6 |
| **OPS-001-F03** [validation de contenu et dépendances](../02_FUNCTIONAL_SPECIFICATIONS/OPS-001-contenu-dependances.md) | OPS-001-US03, OPS-001-US04 | OPS-001-T04 à T08 | TEST-OPS-001-18 à 30, 48 à 57, 59 à 61 | 1.7, 1.42, 2.1, 2.3, 2.6, 2.12, 5.1, 6.5, 6.7 |

## I. Contribution · OSS-001

**Critère d'acceptation (WBS) :** Dépôt utilisable depuis un clone neuf. Aucun auteur ou co-auteur assistant. Les sources externes restent créditées.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **OSS-001-F01** [licence et attribution](../02_FUNCTIONAL_SPECIFICATIONS/OSS-001-licence-attribution.md) | OSS-001-US01, OSS-001-US02 | OSS-001-T01 à T06 | TEST-OSS-001-01 à 11 | 2.11, 6.1, 6.8 |
| **OSS-001-F02** [issues/PR et revue](../02_FUNCTIONAL_SPECIFICATIONS/OSS-001-issues-pr-revue.md) | OSS-001-US03, OSS-001-US04 | OSS-001-T07 à T10 | TEST-OSS-001-12 à 24 | 6.3 |
| **OSS-001-F03** [guide de contribution](../02_FUNCTIONAL_SPECIFICATIONS/OSS-001-guide-contribution.md) | OSS-001-US05, OSS-001-US06 | OSS-001-T11 à T13 | TEST-OSS-001-25 à 33 | 6.3 |
| **OSS-001-F04** [versionnement et notes de livraison](../02_FUNCTIONAL_SPECIFICATIONS/OSS-001-versions-livraison.md) | OSS-001-US07, OSS-001-US08 | OSS-001-T14 à T17 | TEST-OSS-001-34 à 46 | 6.2, 6.6, 6.10 |

## Transverse · I18N-001

**Critère d'acceptation (WBS) :** FR au MVP, catalogue anglais ultérieur ; traduire un titre ne change pas la clé de progression.

| Fonctionnalité | Histoires | Tâches fonctionnelles | Cas de recette | Tâches du plan |
| --- | --- | --- | --- | --- |
| **I18N-001-F01** [séparation langue/identité](../02_FUNCTIONAL_SPECIFICATIONS/I18N-001-langue-identite.md) | I18N-001-US01, I18N-001-US02 | I18N-001-T01 à T03 | TEST-I18N-001-01 à 09 | 2.10, 3.7, 4.10 |

## Répartition des cas par niveau

Le niveau est **proposé** : déduit de la tâche du plan qui termine le cas, puis corrigé d'après son action et son
résultat. Celui qui écrit le test peut le
descendre (du navigateur vers la règle, par exemple) si le même résultat reste vérifié, et le dit dans sa PR. Les niveaux
sont décrits dans la [stratégie](strategie-de-test.md#les-cinq-niveaux).

| Niveau | Cas | Liste |
| --- | ---: | --- |
| Règle | 44 | TEST-EDU-002-07, 08, 14, 36, 37, 39, 47 à 49, 56, 62 ; TEST-EDU-003-01 à 04, 19 ; TEST-GAME-001-02, 03, 08, 10, 20 ; TEST-LAB-001-01, 03 à 05, 09, 11 à 14, 17, 29, 31, 32, 34 à 36, 40, 41, 43, 53, 54, 57 ; TEST-PROJ-001-18 |
| Fabrication | 57 | TEST-CORE-001-07, 10, 35 ; TEST-EDU-001-01, 06, 07, 12 ; TEST-EDU-002-01, 06, 17, 18, 34, 35 ; TEST-EDU-003-09, 18 ; TEST-GAME-001-04, 16, 24 ; TEST-I18N-001-04, 05 ; TEST-LAB-001-39 ; TEST-LAB-002-11, 12, 24 à 26 ; TEST-OPS-001-01, 02, 04, 16, 18 à 24, 28, 30, 41, 48, 49, 51 à 56, 58, 60, 61 ; TEST-OSS-001-01, 02, 06 ; TEST-PROJ-001-09, 26 ; TEST-UI-001-57 |
| Navigateur | 348 | TEST-CORE-001-01 à 06, 08, 09, 11, 12, 14 à 28, 30 à 34, 36 à 55 ; TEST-EDU-001-02 à 05, 08 à 11, 13 ; TEST-EDU-002-02 à 05, 09 à 13, 15, 16, 19 à 33, 38, 40, 43 à 46, 50 à 55, 57 à 61, 63, 64 ; TEST-EDU-003-05 à 08, 10 à 17 ; TEST-GAME-001-01, 05 à 07, 09, 11 à 15, 17 à 19, 21 à 23, 25, 26 ; TEST-I18N-001-01 à 03, 06 à 09 ; TEST-LAB-001-02, 06 à 08, 10, 15, 16, 18 à 28, 30, 33, 37, 38, 42, 44 à 52, 55, 56 ; TEST-LAB-002-06 à 10, 19 à 23, 35 à 38 ; TEST-OPS-001-57 ; TEST-OSS-001-03 à 05, 07, 10, 35, 37, 38, 43 ; TEST-PROJ-001-01 à 08, 10 à 17, 19 à 25, 27 ; TEST-UI-001-01 à 56, 58 à 61, 63 à 66 ; TEST-USER-001-01 à 61 |
| Dépôt | 49 | TEST-EDU-001-14 ; TEST-OPS-001-03, 06 à 15, 17, 25 à 27, 29, 40, 42 à 47, 50, 59 ; TEST-OSS-001-12 à 33, 42 |
| Personne seule | 36 | TEST-CORE-001-13, 29 ; TEST-EDU-002-41, 42 ; TEST-LAB-002-01 à 05, 13 à 18, 27 à 34 ; TEST-OPS-001-05 ; TEST-OSS-001-08, 09, 11, 34, 36, 39 à 41, 44 à 46 ; TEST-UI-001-62 |

| Cas automatisables qui demandent **aussi** une personne | Nombre | Liste |
| --- | ---: | --- |
| Lecteur d'écran, vrai appareil, relecteur ou débutant nommé dans le cas | 62 | TEST-CORE-001-01, 04, 12, 14 à 20, 31, 49, 50 ; TEST-EDU-001-08 ; TEST-EDU-002-12, 28, 40, 54 ; TEST-EDU-003-05, 14 ; TEST-GAME-001-06, 15, 25 ; TEST-I18N-001-07 ; TEST-LAB-001-08, 16, 26, 28, 37, 49, 55, 56 ; TEST-LAB-002-11, 21, 24, 36, 38 ; TEST-OPS-001-09, 10, 30, 47 ; TEST-OSS-001-05, 26, 27, 29, 38 ; TEST-PROJ-001-07, 15, 24 ; TEST-UI-001-14, 15, 27, 31, 44, 46, 57, 61 ; TEST-USER-001-11, 30, 44, 51, 52 |
