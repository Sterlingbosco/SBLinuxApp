# Modèle de données du site

Phase documentaire 5 · **Proposition à arbitrer, rien n'est développé** · Première version (MVP).
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §10](../Cahier_de_charge.md) ·
[Méthode, §9](../recommandation.md) · [Architecture du code](../04_ARCHITECTURE/architecture-du-code.md) (DEC-060)

**À qui sert ce document ?** Aux auteurs de cours et à la personne qui écrira le code. Il dit quelles données
existent, où elles sont et comment elles sont reliées. Deux autres documents donnent le détail :

- [Les contenus](contenus.md) : écrire une leçon, un quiz, un exercice, un projet ;
- [La progression](progression.md) : ce qui est gardé sur l'appareil, l'export et le hors connexion.

**Ce qu'il suppose.** Le [catalogue](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-catalogue.md) et le
[format de leçon](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md) attendent encore l'accord du mainteneur. S'ils
changent, ce modèle change aussi.

## L'idée en une minute

Il y a deux sortes de données, qui ne se mélangent jamais :

| | Les contenus | Les données de l'élève |
| --- | --- | --- |
| **Exemples** | Leçons, quiz, projets, glossaire | Réussites, badges, réglages |
| **Où** | Dans le dépôt, visibles par tous | Dans le navigateur de l'élève seulement |
| **Qui les change** | Un auteur, dans une PR relue | Le site, quand l'élève agit |
| **Si leur forme change** | On corrige les fichiers dans la même PR | On convertit, sans rien perdre |

**Un seul lien entre les deux : l'identifiant.** Awa réussit le quiz `demarrage-messages-noyau-quiz`. Son
navigateur garde ce nom, la version du quiz et la date. Il ne garde ni le titre, ni les questions, ni ses réponses.
L'auteur peut donc corriger le titre : la réussite d'Awa reste.

## Comment les données sont reliées

```mermaid
flowchart LR
  parcours["Parcours"] --> module["Module"] --> lecon["Leçon"]
  lecon --> quiz["Quiz"]
  lecon --> exercice["Exercice"]
  parcours --> projet["Projet"] --> etape["Étape"]
  module --> badge["Badge"]
  lecon --> source["Source"] --> ressource["Ressource"]
  lecon --> notion["Notion du glossaire"]
  subgraph eleve["Sur l'appareil de l'élève"]
    reussite["Réussite"]
    essai["Essai de quiz"]
    obtenu["Badge obtenu"]
  end
  quiz -. identifiant .-> essai
  quiz -. identifiant .-> reussite
  exercice -. identifiant .-> reussite
  lecon -. identifiant .-> reussite
  etape -. identifiant .-> reussite
  projet -. identifiant .-> reussite
  badge -. identifiant .-> obtenu
```

**En mots.** Un parcours contient des modules, qui contiennent des leçons. Un trait plein est écrit par l'auteur.
Un trait pointillé est un simple identifiant gardé sur l'appareil de l'élève.

| Lien | Combien | Où il est écrit |
| --- | --- | --- |
| Parcours → modules | 1 ou plus, dans l'ordre. Un module est dans un seul parcours | Fichier du parcours |
| Module → leçons | 1 ou plus, dans l'ordre. Une leçon est dans un seul module | Fichier du parcours |
| Leçon → quiz | Exactement 1. Un quiz sert à une seule leçon | Leçon |
| Leçon → exercice | Exactement 1. Un exercice sert à une seule leçon | Leçon |
| Leçon → objectifs | 1 ou plus | Leçon |
| Question → objectif | Exactement 1. Chaque objectif a au moins une question | Quiz |
| Leçon → leçons conseillées avant | 0 ou plus, sans boucle | Leçon |
| Parcours → projets | 0 ou plus, chacun après une leçon de ce parcours. Un projet est dans un seul parcours | Fichier du parcours |
| Projet → étapes | 1 ou plus, dans l'ordre | Projet |
| Projet → leçons conseillées | 1 ou plus | Projet |
| Leçon ou projet → sources | 1 ou plus | Leçon ou projet |
| Source → ressource | Exactement 1 | Source |
| Notion → leçons | 0 ou plus. La première est celle qui l'explique | Notion |
| Badge → module | Exactement 1 | Badge |

**Sur l'appareil :** 0 ou 1 réussite par contenu, 0 ou 1 date par badge, autant d'essais que voulu par quiz.

**Chaque lien est écrit à un seul endroit.** Les outils calculent l'autre sens, par exemple « les leçons qui citent
cette ressource ». Deux listes à tenir à jour finiraient par se contredire.

## Les identifiants

- **Écriture (DEC-030) :** minuscules sans accent, chiffres et tirets ; 60 caractères au plus.
- **Unique dans tout le site,** quelle que soit la nature du contenu. Une leçon et un projet ne portent donc jamais
  le même. Cela évite les confusions dans une sauvegarde ou une relecture.
- **Une question, un critère, un objectif ou un passage** a un identifiant unique **dans son fichier**. Celui d'une
  question ne sert jamais une deuxième fois.
- **Une réponse, une paire, une étape à ordonner, une ligne ou une erreur prévue** a un identifiant unique **dans sa
  question ou son critère**. Une traduction les retrouve avec les deux identifiants.
- **Jamais réutilisé** pour un autre contenu (DEC-023).
- **La liste des identifiants** est un seul fichier, décrit dans [Les contenus](contenus.md).

## Les données demandées par la méthode

La [méthode, §9](../recommandation.md), cite 25 données. Voici ce que chacune devient.

| Donnée demandée | Dans le site | Où |
| --- | --- | --- |
| LearningPath | **Parcours** | [Contenus](contenus.md) |
| Course | Regroupée avec le parcours : même contenu, même page | Contenus |
| Module | **Module** | Contenus, dans le parcours |
| Chapter | **Pas de chapitre au lancement.** Les leçons sont directement dans le module | — |
| Lesson | **Leçon** | Contenus |
| LearningObjective | **Objectif**, une phrase avec son identifiant | Contenus, dans la leçon |
| Prerequisite | **Leçon conseillée avant** ou connaissance écrite | Contenus, dans la leçon |
| Exercise | **Exercice** | Contenus |
| Quiz, Question, Answer | **Quiz**, ses questions et leurs réponses proposées | Contenus |
| Attempt | **Essai de quiz**. Un essai d'exercice n'est pas gardé (DEC-011) | [Progression](progression.md) |
| Progress | **Réussites** et dernière leçon ouverte. Le pourcentage est calculé | Progression |
| Achievement, Badge | **Badge** : sa règle dans les contenus, sa date sur l'appareil | Contenus et progression |
| XPTransaction | **Rien.** Les points sont recalculés à partir des réussites (DEC-018) | — |
| Project, ProjectTask | **Projet** et **étape** | Contenus |
| Lab | **Exercice de type Terminal** : sa situation de départ | Contenus, dans l'exercice |
| LabSession | **Rien n'est gardé.** Le terminal repart au début (DEC-016) | — |
| User, UserProfile | Aucun au lancement (DEC-001) | Plus tard, `USER-003-F01` |
| Challenge | Aucun au lancement | Plus tard, `GAME-002-F02` |
| Bookmark, PersonalNote | Aucun au lancement | Plus tard, `USER-002-F01` |

S'y ajoutent le **glossaire**, les **ressources**, les **figures**, les **fiches de licence**, les **réglages** et
les données du **hors connexion**.

## Faire évoluer le modèle

**Un contenu change de forme.** Tous les fichiers de la révision sont corrigés dans la même PR. Aucun ancien
format source n'est maintenu dans cette révision. Les fichiers déjà fabriqués restent ceux de leur version :
une page ancienne garde ses données compatibles, selon DEC-060 ; ce choix ne permet pas de vider ses caches.

**La progression change de forme.** L'ancienne est convertie sur l'appareil ([règles](progression.md)). Toutes les
conversions restent dans le code, même anciennes : un élève peut revenir après deux ans.

**Les données prévues après le lancement :**

| Donnée | Où elle ira | Ce qui est déjà prêt |
| --- | --- | --- |
| Notes, favoris et marques | Leur propre base (DEC-060) | Les identifiants. **Reporté :** limites, export et date de chaque favori |
| Révisions et régularité | Calculées. Les choix « Plus tard », « Ne plus proposer » et « C'est revu » seront enregistrés avec leur date, dans un nouveau format | Date, jour local et questions fausses, gardés dès le premier jour |
| Compte et synchronisation | Un service séparé | Un identifiant par essai de quiz. Le repère d'effacement au hasard ne suffira pas : `USER-003-F02` demande une marque numérotée |
| Défis et TP réussis | Nouveaux acquis, donc nouveau format avant leur ouverture | Leurs identifiants ; ajouter ensemble sauvegarde, export, points et historique. Décider explicitement si un TP compte pour la régularité |
| Essais écartés par la synchronisation | Données distinctes des essais qui comptent, dans un nouveau format | Le conflit strict d'un import MVP ne change pas ; préciser leur réimport avant d'ouvrir les comptes (DEC-053) |
| Anglais | `contenu/en/` | Textes séparés des réponses, voir [Les contenus](contenus.md) |

Aucun champ vide n'est ajouté « au cas où ».

## Ce que les essais ont montré

Trois essais jetables, les 28 et 31 décembre 2026, sous Windows. Leur code reste hors du dépôt.

**1. Écrire un quiz en YAML.** YAML est une façon d'écrire des données dans un fichier texte. Le quiz de la
[leçon témoin](../02_FUNCTIONAL_SPECIFICATIONS/exemples/lecture-temperature.md) a été écrit et relu avec le paquet
`yaml` 2.9.1.

| Ce que l'auteur écrit, sans guillemets | Ce que l'ordinateur lit | Conséquence |
| --- | --- | --- |
| `propriété #reg` | `propriété` : **la fin disparaît sans erreur** | Nos contrôles doivent refuser ce cas |
| `6.10` | 6.1 | Une version s'écrit entre guillemets |
| `0x48` | 72 | Une réponse s'écrit entre guillemets |
| `0640` | 640 | Des droits s'écrivent entre guillemets |
| `non`, `no` | Du texte, comme attendu | Rien à faire |
| `Attention : lire` | Refusé, avec le numéro de ligne | Mettre des guillemets |
| Deux fois le même champ | Refusé | Rien à faire |

**2. Enregistrer la progression dans un seul document,** avec Chrome sans fenêtre. Chaque mesure lit le document,
contrôle les essais de quiz, en ajoute un et attend l'écriture.

| Progression | Taille | Temps médian | Processeur ralenti 4 fois |
| --- | --- | --- | --- |
| Tout le lancement réussi, 300 essais de quiz | 86 ko | 3 ms | 10 ms |
| 2 000 essais | 548 ko | 19 ms | 61 ms |
| 20 000 essais, cas extrême | 5,5 Mo | 104 ms | 409 ms |

Le document unique de DEC-060 convient donc. **Pas essayés :** un vrai téléphone, Safari, Firefox, un disque lent.
Ces mesures sont consignées dans le travail repris avant l'interruption ; elles n'ont pas été rejouées lors de
cette revue. Au premier code, conserver des jeux fictifs versionnés pour rendre ces mesures reproductibles.

**3. Écrire les exercices et les projets déjà acceptés.** Le premier format ne le permettait pas : rien
n'accueillait les documents à lire, la production d'un projet ni les essais de l'auteur. Le format a été complété,
puis essayé :

| Cas repris des fiches | Résultat |
| --- | --- |
| Projet Device Tree : modèle et trois parties | Le fichier de départ et le fichier terminé sont recomposés à l'identique |
| Étape 5 : 23 lignes numérotées, dont des vides | Les numéros tombent juste |
| Leçon 10 : droits `640`, `660`, `600`, `777` | Les messages de `LAB-001-F04`. Pour `650`, aucun message faux |

L'essai lit les données et compare des textes. Il n'exécute ni terminal, ni page du site.

## À arbitrer

| Choix proposé | Pourquoi | Alternative |
| --- | --- | --- |
| Pas de chapitre au lancement : parcours, module, leçon ; **écart au cahier et à `EDU-001`** | Cinq modules de 5 à 8 leçons sont assez courts. | Un niveau de plus, presque vide. |
| Identifiant unique dans tout le site ; **précise DEC-030** | Aucune confusion entre deux natures. | Unique par nature seulement. |
| Chaque lien écrit à un seul endroit | Deux listes finissent par se contredire. | L'écrire des deux côtés. |
| Contenus sans numéro de format | Le dépôt n'a qu'un état à la fois. | Numéroter aussi leur format. |

Les choix sur l'écriture des cours sont dans [Les contenus](contenus.md). Ceux sur la sauvegarde sont dans
[La progression](progression.md).

## Relectures

Six relectures croisées en lecture seule et leurs contre-relectures ont couvert les mandats suivants :

| Mandats consultés | Constats et traitement |
| --- | --- |
| `ela-donnees`, `ela-catalogue`, `ela-quiz`, `ela-exercices`, `ela-ressources` | Règle française fixe pour les valeurs attendues, version d'activité entière distincte d'une version d'outil, erreur probable obligatoire pour la lecture ; séparation entre reconnaissance d'erreur et message montré. Réserves levées après correction. |
| `ela-architecture`, `ela-pwa`, `ela-ux-navigation`, `ela-accessibilite` | Compatibilité des messages du nouveau service worker avec les pages anciennes explicitée ; repère dans les notes survivantes proposé, absent et inconnu distingués. Contre-relecture favorable. |
| `ela-gouvernance`, `ela-ci-pages`, `ela-licences`, `ela-localisation` | Statuts proposés, relectures sensibles et absence d'attribution à un outil vérifiés ; mesures antérieures distinguées des vérifications de reprise. Correctifs CI existants à intégrer séparément, voir ci-dessous. |
| `ela-defis-revision`, `ela-espace-personnel`, `ela-comptes-sync`, `ela-environnements-labs`, `ela-exploitation` | Natures défi/TP et essais écartés renvoyés à un nouveau format avant leur ouverture ; participation d'un TP à la régularité à décider ensemble. Les seuils de niveau déjà acceptés ne sont pas changés : les points ne certifient pas une compétence. |
| `ela-device-tree` | Cohérence des visualisations intégrées relue. Réserve sur le cache de température LM75 retirée après vérification du code 6.12 : registre déclaré volatile, ancien cache logiciel absent. Pas de modification inutile de la fiche. |

**Complément du 31 décembre 2026.** Deux avis de la première relecture étaient arrivés après la fusion.

| Profils | Constats et traitement |
| --- | --- |
| `ela-exercices` | **Bloquant :** documents à lire, production d'un projet et essais de l'auteur sans place ; constats sans nom ni précision. Champs ajoutés dans [Les contenus](contenus.md). |
| `ela-donnees` | **Bloquant :** erreurs prévues sans identifiant, contraire à DEC-048 ; phrases de recherche et commandes sans place ; parcours d'un contenu retiré perdu. Corrigé, avec dix autres précisions. |
| `ela-projets-guides` | Documents communs, code pris pour du Markdown, place des documents. Corrigé. |
| `ela-pedagogie` | **Bloquant :** la leçon témoin ne s'écrivait pas en entier. Exemples complets, encadré « À retenir », description d'un schéma en texte, prérequis d'un parcours et mots expliqués ajoutés. |
| `ela-quiz` | Reconnaissance d'une association imprécise, erreur prévue non exigée, règle de version incomplète, aucun extrait possible dans une question. Corrigé ; le dernier point est à arbitrer. |
| Contre-relecture | `ela-exercices` : aucun bloquant, cinq remarques reprises, puis `\|2` pour un relevé décalé, essayé. `ela-donnees` : bloquants levés ; trois contradictions restantes (`dans`, `meme-sens`, identifiants des réponses) corrigées avec ses formulations. `ela-quiz` : favorable, deux oublis mineurs repris. |

Le comptage de la méthode est confirmé : 25 entités, regroupées en 19 lignes. Aucun point bloquant restant sur
la proposition de phase 5. **Aucun de ces avis ne vaut validation humaine**, ni essai sur l'application.

## Passation

- **Reprise du 28 décembre 2026 :** `main` à `d3800ab`, 29 PR et 67 fichiers modifiés depuis `4e73bec`.
  Les trois documents de phase 5 déjà préparés ont été conservés et complétés, sans repartir de l'ancien lot
  `LAB-002`, désormais intégré.
- **Contrôles du dépôt :** les écarts de `main` sur les prénoms humains, les lancements en double et les durées
  limitées ont déjà leurs correctifs dans `chore/ops-001-f01-controles` (`17c1b6f`), non intégrée à `main`.
  Ne pas dupliquer ce travail ni le considérer livré. Le vérificateur documentaire de cette branche a été
  exécuté en lecture seule sur le présent arbre, sans changer de branche ni modifier ses fichiers.
- **Vérifications de reprise :** 179 documents, 895 liens internes, 60 décisions et 614 cas de recette futurs
  contrôlés, sans référence absente, doublon ni trou de numérotation des recettes ; 46 profils et 92 définitions
  natives conformes ; attribution des 67 commits depuis `4e73bec` contrôlée. Aucun test applicatif exécuté.
- **Phase documentaire 6 (laboratoires) :** détail de la situation de départ et des critères du terminal, dans la
  forme proposée ici, après arbitrage du modèle. Les exercices réels restent hors du MVP.
- **Phase documentaire 7 (pédagogie) :** plan de chaque leçon, avec les champs de cette page.
- **Phase documentaire 8 :** outils de contrôle des contenus, une tâche par nature.
- **Après accord :** noter la décision ; retirer les chapitres d'`UI-001-F01`, d'`UI-001-F02` et des maquettes ;
  mettre à jour `EDU-001`, `EDU-002-F01` à `F05`, `PROJ-001-F03`, `LAB-001-F01`, `USER-001-F02` et `F03`,
  `I18N-001-F01`, `OPS-001-F03`, `OSS-001-F01`, `OSS-001-F02` et la liste des dossiers de l'architecture.

## Sources

Consultées le 28 décembre 2026.

- [Astro, collections de contenus](https://docs.astro.build/en/guides/content-collections/) : lit Markdown, YAML,
  JSON et TOML.
- [Astro, Markdown](https://docs.astro.build/en/guides/markdown-content/) : donne un identifiant automatique à
  chaque titre, modifiable par une extension.
- [Paquet `yaml`](https://eemeli.org/yaml/) : suit YAML 1.2 par défaut. Licence ISC, lue dans le paquet.
- [Copie versionnée de `lm75.c`, Linux 6.12](https://cregit.linuxsources.org/code/6.12/drivers/hwmon/lm75.c.html) :
  contre-vérification du registre de température volatile ; ne prouve ni une mesure neuve ni un essai matériel.
