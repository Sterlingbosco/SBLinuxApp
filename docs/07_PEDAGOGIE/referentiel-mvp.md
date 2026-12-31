# EDU-002-F01 — Référentiel pédagogique du MVP

Phase documentaire 7 · **Proposition à relire, aucun cours nouveau publié**.
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Audit](../00_PROJECT_AUDIT.md) ·
[Format de leçon](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md) ·
[Couverture acceptée, DEC-006](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-couverture-mvp.md).

**Acteurs.** Un auteur prépare une leçon ; un débutant essaie le témoin ; un référent Linux relit les affirmations.
**Objectif.** Relier ce que l'élève doit savoir faire, ce qu'il essaie et ce qui permet d'apprécier sa réponse.
**Prérequis.** Liste des leçons du MVP, règles d'évaluation et sources connues. Aucun environnement à installer.
**Déclencheur.** Préparer le plan détaillé d'une leçon ou examiner le témoin avant rédaction en série.
**Livrable.** Objectifs et preuves attendues pour les 32 repères, progression conseillée, grille du témoin et
protocole de son essai. Il ne s'agit ni de 32 leçons rédigées ni d'un catalogue publié.

Lot principal `EDU-002-F01` / `EDU-002-US01`, dépendant de `EDU-001-F02/F04` sans changer leur périmètre.
DEC-006 fixe la liste ; DEC-007 rend les prérequis non bloquants. Le catalogue et le format éditorial complet
restent proposés. Les décisions acceptées sur quiz, exercices, correction et ordre d'affichage restent prioritaires.
Les formats de fichiers de phase 5 ne sont pas validés par ce référentiel.

## 1. Partir de la production, pas du titre

Pour chaque objectif, préparer : une situation de départ, un verbe observable, une production et un critère.
Éviter « comprendre Linux » seul. « Identifier le processus de l'application dans la liste fictive fournie »
permet, lui, de choisir la consigne et la correction.

| Étape de préparation | Question de relecture |
| --- | --- |
| Objectif | Est-il compréhensible hors du titre, avec un objet et une action observables ? |
| Explication | Définit-elle les mots nécessaires avant de les employer, sans exiger la leçon suivante ? |
| Manipulation | Peut-on tenter une réponse à partir du seul état fourni, avec les outils permis ? |
| Critère | Porte-t-il sur le résultat demandé, pas sur les commandes ou clics employés ? |
| Retour | Explique-t-il l'erreur et le passage à relire sans révéler un corrigé encore fermé ? |
| Quiz | Chaque objectif est-il évalué au moins une fois, sans nouvel enseignement caché dans la question ? |

La **Lecture** est une comparaison personnelle au corrigé ; ce n'est pas un exercice automatiquement réussi.
Le **Terminal** est simulé ; une lecture telle que `ps` exige un champ de réponse, puisqu'elle ne change pas l'état.
Un **Exercice** utilise les formes déjà prévues, pas du code libre à interpréter.
Les règles précises restent celles des [exercices](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-exercice.md),
du [quiz](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-quiz.md) et des
[corrections](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-correction.md).

Un résultat documente une réponse à une activité, pas une compétence professionnelle certifiée.
Les « objectifs travaillés » de DEC-051 ne deviennent pas « compétences acquises » par lecture ou cumul d'XP.

## 2. Cinq modules dans quatre parcours

Les repères ci-dessous viennent de DEC-006 ; ils ne sont pas des identifiants de données.
Les chapitres exacts et leurs reports restent dans le plan de couverture, sans seconde liste concurrente.
Le parcours Bootloader et Device Tree comprend les deux derniers modules.

| Module et repères | Capacité visée et niveau du programme | Prérequis conseillés et rappels | Charge indicative proposée |
| --- | --- | --- | --- |
| Introduction, 1–6 | Distinguer les composants et les couches d'un boîtier ; niveau 0, découverte | Aucun Linux requis. Définir noyau, pilote et espace utilisateur avant les questions ; le témoin peut se lire seul | 10–15 min par leçon, soit 60–90 min |
| Commandes, 7–14 | Explorer et organiser un système fictif ; niveau 1, premières manipulations | Lire un chemin et une consigne ; les introduire en 7. Ni installation ni compte. Expliquer le script fourni avant d'en demander la sortie | 15–20 min par leçon, soit 120–160 min |
| Architecture Kernel, 15–21 | Raisonner sur la frontière et des relevés ; niveau 2 | Rappels dans la leçon ; 13 avant 16 et 19, 9 avant 21. Ne pas demander de compiler un noyau | 15–20 min par leçon, soit 105–140 min |
| Démarrage, 22–27 | Distinguer chargement, lancement, racine et premier programme ; niveau 3, scénario guidé | Ordre interne conseillé ; définir en 24 les termes développés en 25, 26 et 28. SPL déjà placé en 22 | 15–20 min par leçon, soit 90–120 min |
| Device Tree, 28–32 | Lire et compléter une description limitée à partir de sources ; niveau 4 | Suite du même parcours ; 19 conseillé avant 31. Fournir les propriétés et bindings nécessaires, sans exiger les chapitres reportés | 20–25 min par leçon, soit 100–125 min |

Ces durées sont des **hypothèses de préparation**, non mesurées, hors projets et relectures volontaires.
Le témoin conserve sa propre estimation de 10 minutes à éprouver. Après essai, estimer chaque leçon puis le module ;
ne pas afficher ces fourchettes comme un temps constaté ou un délai pour réussir.
Un lien vers un prérequis est proposé seulement si sa leçon est publiée ; sinon, le rappel utile est fourni sur place.
Le lecteur peut ouvrir directement une leçon sans réussir les précédentes.

## 3. Objectifs et critères à décliner dans les plans détaillés

Les lignes précisent le plan accepté, sans fournir les cours ni leur corrigé final.
Chaque ligne peut mener à plusieurs objectifs explicites ; leurs identifiants seront ceux du contenu, pas ces numéros.
« Critère » signifie ici preuve pédagogique à préparer, non nouvelle règle de score.

| Repère | Type accepté | Objectif et production attendue | Critère et confusion à traiter |
| --- | --- | --- | --- |
| 01 | Exercice | Repérer processeur, RAM, stockage, capteurs et interfaces dans la fiche d'un boîtier | Chaque élément au bon rôle ; distinguer mémoire de travail et stockage |
| 02 | Lecture | Choisir MCU ou MPU pour les deux produits fournis et justifier à partir de leurs contraintes | Justification liée aux besoins et ressources, pas une supériorité universelle du MPU |
| 03 | Exercice | Associer noyau, bibliothèque C, shell et distribution à leur fonction | Séparer composant et assemblage ; ne pas présenter tout système Linux comme nécessairement GNU |
| 04 | Lecture | Attribuer mesurer/exposer/afficher et convertir des millièmes de degré en degrés Celsius | Rôles et unité expliqués ; exercice relu personnellement, quiz distinct pour vérifier |
| 05 | Lecture | Comparer deux inventaires de systèmes bureau/embarqué | Citer les différences fournies et leurs contraintes, pas seulement « gros/petit Linux » |
| 06 | Exercice | Associer les binaires aux trois cibles fournies et choisir leur chaîne de compilation | Utiliser les caractéristiques de cible ; un nom de fichier ne prouve pas la compatibilité |
| 07 | Terminal | Atteindre le répertoire demandé et interpréter son chemin | Répertoire courant correct, quel que soit le chemin de commandes |
| 08 | Terminal | Construire les répertoires et le fichier vide demandés | Types, emplacements et contenu final corrects ; fichier nommé `logs` distinct d'un répertoire |
| 09 | Terminal | Retrouver un réglage et le restituer dans le champ de réponse | Valeur demandée correcte, sans imposer `grep` plutôt que `cat` |
| 10 | Terminal | Lire puis corriger les permissions selon l'utilisateur et les groupes fournis | Neuf bits conformes à la consigne ; `777` ne remplace pas les droits demandés |
| 11 | Terminal | Identifier un processus dans le `ps` fictif et expliquer un signal dans le quiz | Bon processus, PID et commande distingués ; aucune action `kill` simulée |
| 12 | Exercice | Prédire la sortie du script fourni, interpréteur indiqué | Raisonnement fondé sur cet extrait ; aucune exécution ni écriture libre de script |
| 13 | Terminal | Identifier un périphérique dans les extraits `/dev`, `/proc` et `/sys` | Réponse justifiée par le relevé, pas lecture de l'appareil du lecteur |
| 14 | Terminal | Retrouver le service en échec dans le journal fourni | Ligne et service cohérents ; rôle de l'init évalué au quiz, pas gestion réelle de service |
| 15 | Exercice | Classer les opérations entre noyau et espace utilisateur | Frontière correctement placée ; le pilote n'est pas un programme utilisateur |
| 16 | Exercice | Ordonner le trajet d'un `read()` sur le `/dev` fictif, données disponibles | Dépendances respectées ; ne pas inventer une lecture matérielle pour tout accès fichier |
| 17 | Lecture | Commenter la chronologie fictive de processus | Justification à partir des événements fournis ; ni mesure ni garantie universelle de délai |
| 18 | Lecture | Expliquer la même adresse virtuelle dans deux processus, puis deux threads | Espaces distincts distingués de la mémoire partagée entre threads du même processus |
| 19 | Exercice | Repérer la ligne pertinente dans le relevé d'interruptions | Source demandée identifiée ; compteur seul non transformé en diagnostic complet |
| 20 | Exercice | Distinguer intégré, module disponible et module chargé à partir de listes | Présence d'un fichier distincte de son chargement et d'un pilote intégré |
| 21 | Terminal | Lire l'option `.config`, son mode et sa déclaration Kconfig | `y`/`m`/absence correctement interprétés ; Kbuild seulement montré, noyau non configuré |
| 22 | Exercice | Ordonner les événements de la carte d'exemple, SPL déjà placé | Chargement distinct du lancement ; ne pas recopier simplement les six titres de l'illustration |
| 23 | Lecture | Expliquer l'attente d'U-Boot complet avant préparation de la RAM externe | Raisonnement lié à la carte d'exemple ; SPL non déclaré obligatoire partout |
| 24 | Exercice | Identifier noyau, DTB, paramètres et initramfs éventuel dans le chargement | Distinguer programme et données ; aucun DTB exécuté comme une étape |
| 25 | Exercice | Repérer `console=` et `root=` et les relier à leur effet | Effets dans les hypothèses annoncées ; système racine expliqué sans attendre un autre cours |
| 26 | Lecture | Distinguer initramfs, système racine et init | Expliquer le chemin principal puis la variante, sans créer deux PID 1 |
| 27 | Exercice | Nommer la dernière étape attestée et choisir une vérification suivante | Déduire seulement ce que prouve le journal ; un message du chargeur ne prouve pas tout Linux |
| 28 | Exercice | Associer DTS, DTB et noyau à leur rôle | Source, données compilées et programme distingués, sans compilation dans le site |
| 29 | Exercice | Repérer nœud, propriété, valeur, référence et complément d'un nœud | Parenté distincte des références ; `&uart0` ne crée pas un second port |
| 30 | Exercice | Relier `compatible` au pilote proposé et lire `reg` selon le parent et le binding | Ne pas utiliser les cellules du nœud pour son propre `reg` ; correspondance non preuve de fonctionnement |
| 31 | Exercice | Compléter à partir du câblage et de l'extrait de binding fournis | Valeurs et références justifiées par les sources, sans deviner des propriétés reportées |
| 32 | Exercice | Corriger les nœuds demandés et citer la source de chaque valeur | Contrôleur/enfant, adresse et `status` cohérents ; activation déclarée non assimilée à un essai matériel |

Chaque leçon prépare son quiz : au moins trois questions, chaque objectif évalué, trois formes autorisées.
Les sept Lectures ont aussi un quiz ; les 25 activités vérifiées sont huit Terminal et dix-sept Exercice.
Le seuil reste celui de DEC-010, pas une note ajoutée à chaque ligne de ce tableau.
Les volumes sont **prévus**, jamais comptés comme publiés sur la seule présence de ce plan.

## 4. Deux projets pour réinvestir, aucun TP réel caché

| Projet accepté | Réinvestissement et production | Critère et prérequis |
| --- | --- | --- |
| [Découverte d'un système](../02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-decouverte-systeme.md), après 14 | Fiche d'un système fictif : arborescence, processus, périphériques et schéma reliant les couches | Quatre étapes réussies ; leçons 1, 3, 4, 7, 9, 11, 13, 14 conseillées |
| [Device Tree](../02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-device-tree.md), après 32 | Production `boitier-07.dts` complétée par champs et relecture d'un autre boîtier | Cinq étapes réussies ; leçons 25 et 28–32 conseillées, projet 1 non requis |

Les grilles et corrigés restent dans les projets. Leurs étapes sont accessibles dans n'importe quel ordre,
avec leurs avertissements ; ce référentiel ne crée pas d'examen bloquant.
Les exemples de cours ne remplacent pas les variantes des exercices ou projets et respectent les restrictions
d'aide de [LAB-002](../06_LABS/visualisations.md). Les fichiers initiaux du projet DTS restent distincts de la production.
Les essais `dtc` et bindings par l'auteur, avant publication, ne deviennent pas une compilation offerte à l'élève.
Les TP réels et leurs 40 points sont [après lancement](../06_LABS/laboratoires-futurs.md), pas une condition du MVP.

## 5. Préparer une leçon complète sans multiplier les cours trop tôt

Un plan détaillé précise, dans cet ordre : situation et question de départ ; objectifs et rappels nécessaires ;
explication avec schéma décrit ; exemple et limites ; manipulation avec départ, production, indice et critères ;
quiz et retours ; résumé sans notion nouvelle, sources et suite.
À l'affichage, **cours → exercice → quiz → résumé → sources → suite** selon DEC-057.
La manipulation peut être l'exercice lui-même : ne pas ajouter une seconde activité uniquement pour remplir une case.

Les figures sont fixes au lancement (DEC-058). L'alternative textuelle, les valeurs et unités restent lisibles sans
image, couleur ou mouvement. Suivre les [composants et règles de focus](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-composants-focus.md),
y compris clavier, 360 px et reflow à 320 CSS px/zoom ; ne pas appeler cela un essai d'interface déjà fait.
Les [ressources](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md) donnent les versions de référence :
Linux 6.12, U-Boot 2024.10 et Devicetree Specification 0.4 pour ces modules ; manuels des commandes selon l'extrait.
Chaque affirmation dépendante d'une version garde sa source locale ; une version commune ne dispense pas de la citer.
Un schéma original n'autorise pas à reprendre sans licence une image d'un manuel.

Cas à anticiper : réponse manquante, fausse ou non prévue, explication indisponible, activité non gardée hors ligne,
stockage refusé, rechargement et reprise. Appliquer les SFD existantes, sans note zéro pour une panne technique.
Une leçon conseillée non publiée ne devient pas un lien cassé ; aucun besoin de matériel ou de C n'est dissimulé.

## 6. Relecture documentaire du témoin existant

Le [témoin `intro-chemin-temperature`](../02_FUNCTIONAL_SPECIFICATIONS/exemples/lecture-temperature.md)
reste un document de conception, non publié. Ses balises de présentation ne sont pas une permission de HTML dans
les futurs contenus (DEC-060). La conversion dans les formats de phase 5 attend leur accord et le lot de code.

| Point examiné | Constat documentaire et portée |
| --- | --- |
| Deux objectifs | Rôles et conversion présents. Reformulés pour rester compréhensibles séparément, avec l'unité explicite ; sens, identifiants et réponses attendues inchangés |
| Explication | Matériel, noyau et espace utilisateur nommés ; pilote, hwmon et I²C introduits ; texte équivalent au schéma |
| Manipulation | Lecture documentaire, départ et indice présents. La valeur 23,5 °C est déjà montrée dans le cours : exercice guidé, pas preuve d'autonomie |
| Quiz | Q1 vérifie la conversion avec 8500 ; Q2 les rôles ; Q3 le transfert au changement d'affichage. Le témoin dit explicitement que Q2 compte pour une question, juste seulement si ses trois paires le sont ; règle existante, réponses et version inchangées |
| Corrections | Division par 100 ou absence de conversion, inversion des rôles et changement injustifié de couche expliqués ; renvois vers les passages utiles |
| Version et limites | Linux 6.12, carte fictive et suffixe `hwmon0` non garanti ; unité limitée au capteur et à l'interface de l'exemple |
| Sources | Lecture automatique le 28 décembre 2026 : les deux URL officielles hwmon et lm75 6.12 du témoin ont répondu HTTP 200 ; passages sur la température et ses unités consultés. Ce constat ne remplit pas la vérification humaine des ressources ; aucune mesure sur carte |
| Fin de lecture | Résumé et retour au plan, aucune leçon suivante brouillon proposée ; aucun acquis créé par la lecture |

Cette vérification de contenu ne constate ni compréhension par un débutant, ni bon rendu navigateur,
ni exactitude validée par une personne référente. La durée de 10 minutes reste proposée.
La documentation hwmon distingue aussi des canaux particuliers exprimés en millivolts : ne pas généraliser
l'unité du LM75 de cet exemple à toutes les températures exposées sous `/sys`.

## 7. Essai humain du témoin à réaliser

Utiliser ce même témoin et ses corrections, sans inventer un cours supplémentaire pour l'essai.
Un premier essai volontaire avec un débutant Linux suffit à observer des obstacles, pas à prouver l'efficacité
pour tous. Expliquer le but, autoriser pause et arrêt ; pas de compte, capture d'écran personnelle ou enregistrement
audio nécessaire. Noter seulement les observations utiles, sans identité ni progression personnelle dans le dépôt.

| Étape proposée à l'animateur | Action du lecteur | Observation attendue, pas résultat déjà obtenu |
| --- | --- | --- |
| Présenter le cadre | Dire ce qu'il pense lire, puis parcourir le cours | Sait que carte et valeur sont illustratives ; mots inconnus et prérequis manquants notés sans le pénaliser |
| Expliquer avec ses mots | Situer capteur, pilote/noyau et application | Distingue matériel et programmes ; noter les mots de l'explication plutôt qu'un simple « compris » |
| Essayer la manipulation | Répondre avant de demander indice ou corrigé | Démarche de conversion et rôles observés ; noter l'aide utilisée, pas inventer une réussite automatique |
| Faire le quiz sur papier | Donner les trois réponses, puis comparer | 8,5 °C, trois paires exactes, application ; distinguer une erreur de contenu, de calcul ou de lecture de consigne |
| Retrouver une explication | Revenir du corrigé à son passage, puis reprendre la lecture | Renvoi trouvé et correction reformulée ; une réponse recopiée n'est pas une preuve d'explication autonome |
| Conclure | Dire ce que le témoin ne prouve pas sur une carte réelle | Limites comprises ; recueillir temps volontairement observé, obstacles et suggestions, sans imposer un délai |

Présenter d'abord le cours ; garder indice et corrigé accessibles sur demande, sans les montrer par défaut.
Si le corrigé du quiz est demandé avant la réponse, noter ce choix comme une consultation, pas comme un échec ou
un quiz réussi. Une nouvelle tentative repart sans réponses ni corrigé affichés, selon EDU-002.
Sur papier ou document, on ne valide pas le fonctionnement de ces commandes du futur site.

Le référent Linux relit séparément rôles, unités, chemin sysfs, hypothèses LM75, sources et limites.
Après ces deux retours, consigner ce qui bloque, la correction et ce qui doit être réessayé ; faire trancher
les changements de périmètre par le mainteneur. Ne pas déduire d'un score parfait la qualité de toute la formation.
**État actuel : aucun essai débutant ni retour de référent humain recueilli dans ce lot.**

## 8. Traçabilité et preuves futures

Rattachement : `EDU-002-F01` → `EDU-002-US01`, avec `EDU-001-F02/F04` pour ordre et couverture.
Les tâches ci-dessous sont des tâches locales proposées de phase 7, pas de nouvelles fonctionnalités WBS.
P01 à P08 sont des preuves locales proposées, non des tests applicatifs exécutés.

| Tâche proposée | Preuve : état initial → action → résultat attendu | Référence |
| --- | --- | --- |
| Relier les productions | P01 : les 32 repères → comparer chaque type et production au plan DEC-006 → même liste, 8 Terminal/17 Exercice/7 Lecture, aucun cours vide compté publié | EDU-001-F04 ; TEST-EDU-001-06 et TEST-EDU-001-07 |
| Préparer les objectifs | P02 : objectif vague ou sans question de quiz associée → relecture du plan détaillé → défaut nommé, objectif ou activité revu, pas de publication par simple nombre de titres | EDU-002-F01/F02 ; TEST-EDU-002-01 |
| Vérifier le témoin | P03 : 23500 puis 8500 dans l'unité indiquée, trois acteurs → suivre exercice et quiz → conversions et rôles cohérents, corrections expliquant les erreurs ; pas de mesure réelle annoncée | EDU-002-F01 ; TEST-EDU-002-02 |
| Distinguer les résultats | P04 : lecture du corrigé avant tentative, ou association partiellement juste → appliquer les règles → ni réussite par consultation ni demi-point d'association ; réussite déjà enregistrée jamais retirée | EDU-002-F02/F03 ; TEST-EDU-002-09, TEST-EDU-002-10, TEST-EDU-002-14 et TEST-EDU-002-27 |
| Éprouver l'ordre | P05 : lien direct en 16, 21 ou 31 sans historique → lire rappel et conseil → 13, 9 ou 19 conseillés sans blocage et sans lien vers un brouillon | EDU-001-F02 ; TEST-EDU-001-05 |
| Observer sans prétendre valider l'UI | P06 : premier essai humain du témoin → protocole §7 → observations anonymisées, aides et obstacles distingués des scores ; constat absent tant que non réalisé | EDU-002-F01 ; TEST-EDU-002-02 |
| Préparer l'accessibilité et les cas dégradés | P07 : futur site au clavier/lecteur d'écran, 360 px puis 320 CSS px/zoom, image/script ou stockage refusé → même sens et règles métier, panne non notée comme réponse fausse ; configuration notée pour chaque essai | EDU-002-F01/UI-001 ; TEST-EDU-002-02, TEST-EDU-002-05 et TEST-UI-001-27 |
| Préparer la production suivante | P08 : leçon ou projet sans preuve humaine/source/version, ou plan traité comme publication → revue → statut conservé en relecture et défaut traité ; pas de TP ou de compilation ajoutés pour compléter artificiellement le volume | EDU-001-F03/EDU-002-F01 ; TEST-EDU-002-01 |

Les contrôles de liens, nombres et présence ne remplacent pas la justesse du contenu, l'essai débutant,
la relecture Linux ni les futurs essais du site. Les liens de ressources hors de ce témoin restent à vérifier
selon leur propre passation ; deux pages ouvertes ne valident pas l'ensemble des treize ressources.

## 9. Arbitrages, relectures et suite

Les productions et durées de module sont proposées, pas une décision nouvelle sur le catalogue ou le format.
Les 32 leçons, leurs types, les quatre conseils transverses et les deux projets viennent déjà des décisions.
Le graphe complet de prérequis, les objectifs finaux et les durées de chaque leçon seront détaillés dans leurs
plans, puis ajustés à l'essai. Les quatre conseils transverses ne ferment pas l'accès aux parcours.

**Relectures :** cinq lectures croisées et contre-relectures ciblées, sans réserve bloquante restante.

| Mandats consultés | Constat et traitement |
| --- | --- |
| `ela-pedagogie` | Alignement des 32 repères, différence entre exercice guidé et autonomie, durées hypothétiques et protocole humain cohérents ; avis favorable. Les définitions anticipées en leçon 24 restent à vérifier dans son plan détaillé. |
| `ela-catalogue` | Types, quatre parcours/cinq modules, quatre conseils transverses et place des projets conformes à DEC-006/007 ; prérequis des deux projets confirmés dans leurs fiches en contre-relecture. |
| `ela-quiz` | Deux objectifs couverts par trois questions, seuil et association tout-ou-rien conformes. Règle de Q2 explicitée dans le témoin sans changement de sens ou de réponse ; contre-relecture favorable, version 1 conservée. |
| `ela-linux-embarque`, mandats pilotes et ressources | Rôles, conversions, interface fictive et limites du schéma cohérents ; objectifs reformulés à sens inchangé. Avis favorable, sans revendiquer une nouvelle mesure ou une validation humaine Linux. |
| `ela-accessibilite`, `ela-ressources`, `ela-recette`, `ela-licences` | Lecture automatique des sources datée et séparée de la vérification humaine ; références P04 complétées pour l'association et l'acquis conservé, P07 précisé. Contre-relecture favorable, aucun test UI ou essai humain inventé. |

La présence et le contenu des cas `TEST-EDU-002-10` et `TEST-EDU-002-14` ont été vérifiés dans la SFD quiz,
pas présentés comme de nouveaux arbitrages. Les avis ne valent ni accord humain ni validation des durées.
**Base :** `a925b55`, lots de phase 6 conservés dans leurs branches, non publiés ; garder ce découpage lors d'une PR.
**Prolongement :** [plans détaillés Introduction](plans-introduction.md),
[Commandes Linux](plans-commandes.md), [Architecture Kernel](plans-kernel.md),
[Démarrage](plans-demarrage.md) et [Device Tree](plans-device-tree.md), proposés sous le même lot fonctionnel.
Les cinq modules ont maintenant leur plan ; ne pas rédiger les cours en série avant essai débutant
et relecture humaine du témoin.
La phase 7 est engagée, pas déclarée complète. Aucun code, rendu navigateur ou résultat d'essai humain n'est livré ici.
