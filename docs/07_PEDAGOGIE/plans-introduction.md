# EDU-002-F01 — Plans du module Introduction

Phase documentaire 7 · **Plans proposés, pas six cours prêts à publier**.
[Référentiel](referentiel-mvp.md) · [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Couverture DEC-006](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-couverture-mvp.md) ·
[Format de leçon](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md).

**Public.** Débutant Linux, niveau 0 ; ni C, compte, carte ou installation requis.
**Acteur.** L'auteur prépare chaque explication et sa preuve ; le lecteur pourra travailler sur documents.
**Déclencheur.** Préparer les six leçons, sous `EDU-002-F01` / `EDU-002-US01`.
**Données.** Fiches fictives ci-dessous, questions à rédiger et sources à qualifier.
**But.** Passer d'un boîtier et de ses composants à ses couches logicielles, puis distinguer ordinateur de
construction et cible d'un programme. Aucun noyau, script ou compilateur n'est lancé.

Les repères 01 à 06 et O1/O2 sont locaux à ce plan, pas des identifiants à créer dans le catalogue.
Les chapitres N0.x sont ceux du programme, pas un échelon du catalogue. L'arbitrage de phase 5 sur cet échelon
reste ouvert ; ces plans ne le suppriment ni ne le valident.
Les intentions de quiz ne sont pas des énoncés finalisés ni un fichier d'activité. Avant publication, rédiger
chaque énoncé, tous ses choix et les explications de chaque mauvais choix selon DEC-012, puis les faire relire.
L'essai débutant et la relecture humaine Linux du témoin restent à réaliser avant production des autres cours
en série. Ces plans peuvent être corrigés sans prétendre avoir franchi cette étape.

## Cadre commun

| Repère | Type accepté | Chapitres du programme | Durée proposée |
| --- | --- | --- | --- |
| 01 | Exercice | N0.1, N0.3 | 10 min |
| 02 | Lecture | N0.2 | 10 min |
| 03 | Exercice | N0.4, N0.7, N0.8 | 15 min |
| 04 | Lecture | N0.6 | 10 min |
| 05 | Lecture | N0.5 | 10 min |
| 06 | Exercice | N0.9, N0.10, N0.11, N0.12 | 15 min |

Total proposé : **70 minutes**, hors reprises, dans la fourchette 60–90 du référentiel ; aucune durée mesurée.
Un accès direct reste possible. Les leçons antérieures sont conseillées ; le rappel utile précède l'activité.
L'ordre affiché reste cours → exercice → quiz → résumé → sources → suite (DEC-057).
Chaque quiz a ici trois intentions couvrant O1/O2 ; le seuil commun implique trois questions justes.
Les Lectures se corrigent personnellement : seul leur quiz peut terminer la leçon.
Pour les Exercices, tous les critères demandés doivent être atteints ; pas de réussite à la simple consultation.

Les dessins à produire sont originaux et fixes : nommer les zones et décrire en texte chaque relation, sans
image de carte commerciale, logo ou donnée indispensable portée par la couleur.
Utiliser des listes et contrôles nommés, pas du glisser-déposer obligatoire. Prévoir texte agrandi, clavier,
lecteur d'écran, 360 px et reflow 320 CSS px selon [UI-001](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-composants-focus.md).
Réponse vide, fausse ou non prévue, indice, corrigé, rechargement et stockage refusé suivent les
[exercices](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-exercice.md) et
[quiz](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-quiz.md). Une panne technique n'est pas une mauvaise réponse.
Les documents gardés restent lisibles sans ouvrir les sources externes ; une ressource nécessaire absente
n'autorise pas à annoncer toute la leçon disponible hors connexion.

## 01 — Reconnaître un système embarqué

**O1.** Repérer processeur, RAM, stockage, capteur et interface dans la fiche d'un appareil.
**O2.** Distinguer le rôle de la mémoire de travail de celui du stockage persistant.
**Prérequis conseillé :** aucun. Définir composant, programme et donnée sans demander de lire du C.

**Situation et déroulé à préparer.**
1. Un boîtier surveille une serre même sans écran : partir de sa fonction, pas d'une photo de PC miniature.
2. Présenter le processeur qui exécute les instructions, la RAM de travail, volatile dans cette fiche, et la
   mémoire persistante. Expliquer « volatile » : les données de cette RAM ne sont pas conservées hors tension.
3. Ajouter son capteur et son interface série, définie comme une liaison échangeant des bits l'un après l'autre.
   Ne pas déduire la présence de Linux d'un connecteur ; aucun protocole ou réglage série à apprendre ici.
4. Préparer un schéma du matériel ; une seconde ligne situe le logiciel sans l'appeler composant électronique.
   Description : le processeur utilise la RAM, accède au stockage et échange avec le capteur par une interface.
5. Conclure sur fonction dédiée et contraintes, pas « tout appareil petit fonctionne sous Linux ».

**Manipulation/exercice.** Fournir cinq blocs A–E : processeur, RAM, mémoire flash, sonde numérique, interface
série. Associer ces cinq blocs à exécuter, travailler en mémoire, conserver le programme, mesurer, communiquer.
Départ : aucune association. Production : cinq paires ; un critère d'association, toutes exactes.
**Indice prévu :** distinguer ce qui exécute une instruction de ce qui conserve le programme à l'arrêt.
**Corrigé à rédiger :** expliciter les cinq rôles ; pour RAM/flash inversées, revenir à la persistance.
Après vérification, indiquer le nombre de paires à revoir sans livrer les paires corrigées (DEC-012).
Les blocs et liens sont illustratifs, pas une mesure ou une inspection du matériel du lecteur.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Associer trois composants à leur rôle, sur une autre fiche | O1 | Processeur/exécution, capteur/mesure, interface/échange ; traiter la confusion capteur-programme |
| Choisir ce qui conserve le programme hors tension dans cette fiche | O2 | La flash fournie ; la RAM de travail n'est pas le stockage persistant |
| Choisir ce qui arrive à une valeur restée seulement en RAM à l'arrêt du boîtier fourni | O2 | Elle n'est pas conservée par la RAM volatile de cette fiche ; ne pas supposer un enregistrement en flash |

**Résumé/suite.** Fonction dédiée, cinq rôles et distinction RAM/stockage ; 02 si publiée, sinon retour au plan.
**Sources à préparer :** fiches originales et définitions recoupées avec les manuels Arm précis (§Sources).

## 02 — Microcontrôleur ou microprocesseur ?

**O1.** Comparer les ressources et fonctions des deux cartes décrites.
**O2.** Justifier un choix de carte pour deux besoins à partir des contraintes fournies.
**Rappel conseillé :** rôles vus en 01. Définir KiB et MiB avant de comparer les capacités.
Donner la relation `1 KiB = 1024 octets` et `1 MiB = 1024 KiB`, avec un exemple de comparaison ;
ne pas exiger une conversion que le cours n'a pas expliquée.

**Situation et déroulé à préparer.**
1. Opposer une sonde simple à un pupitre avec interface Linux ; aucun produit n'est meilleur dans l'absolu.
2. Expliquer l'intégration courante d'un MCU et les ressources d'un système à MPU ; ce sont des tendances,
   pas « MCU = jamais Linux » ni « MPU = Linux obligatoire ».
3. Montrer les fiches inventées ci-dessous ; coût en unités pédagogiques, pas prix ni consommation mesurée.
4. Deux colonnes textuelles décrivent les composants et la mémoire de chaque carte ; aucun dessin commercial.
5. Distinguer choix de matériel et disponibilité du logiciel : l'image fournie ici n'est pas universelle.

| Fiche fictive | M : MCU | P : MPU |
| --- | --- | --- |
| RAM | 256 KiB | 256 MiB |
| Stockage du programme | Flash 1 MiB | Stockage persistant fourni |
| Logiciel prévu dans le cas | Firmware dédié | Image Linux prise en charge par cette carte |
| Coût de comparaison | 10 unités | 40 unités |

**Manipulation de Lecture.** Besoin S : sonde, 64 KiB de RAM et 128 KiB de programme, firmware dédié,
budget 20 unités. Besoin P : pupitre avec l'image Linux fournie, au moins 32 MiB de RAM, budget 50 unités.
Départ : les deux besoins et fiches, sans choix. Production personnelle : une carte par besoin et justification.
**Indice :** écarter d'abord les fiches qui dépassent le budget ou manquent de ressources/support.
**Corrigé à prévoir :** M pour S ; P pour P. Expliquer chaque contrainte ; les ressources sont celles de
l'exemple, pas des limites universelles de famille. Une justification libre n'est pas notée par l'application.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Choisir la fiche conforme au besoin de RAM du pupitre | O1 | P ; 256 KiB ne fournissent pas 32 MiB, même si le nom du processeur paraît adapté |
| Associer sonde/pupitre à la carte respectant leurs contraintes | O2 | M/P d'après les fiches ; une association compte pour une question |
| Choisir ce que ces deux fiches permettent de conclure sur Linux | O2 | P prend en charge l'image fournie ; cela ne prouve pas « aucun MCU ne peut utiliser Linux ». Ne pas poser une question sur une MMU non enseignée |

**Résumé/suite.** Ressources, contraintes et support logiciel guident le choix ; 03 si publiée.
**Sources :** manuel du composant à préciser ; documentation Linux 6.12 sans MMU, avec sa portée limitée.

## 03 — Noyau, GNU, distribution : qui fournit quoi ?

**O1.** Associer noyau, bibliothèque C et shell à leur rôle.
**O2.** Reconnaître une distribution comme un assemblage et distinguer rôle, provenance et licence.
**Rappel conseillé :** matériel/programme vus en 01. Définir bibliothèque et commande au premier usage.

**Situation et déroulé à préparer.**
1. Le boîtier a besoin d'un noyau et de programmes : le noyau n'est pas le terminal de l'utilisateur.
2. Séparer matériel, noyau Linux et espace utilisateur. Bibliothèque C et shell sont dans ce dernier.
3. Présenter GNU comme projet fournissant de nombreux outils, pas comme le nom de toute bibliothèque ou de Linux.
4. Montrer deux inventaires fictifs : Linux + glibc + Bash + outils GNU ; Linux + musl + BusyBox.
   BusyBox rassemble des outils et peut fournir un shell : ce n'est pas une variante de noyau.
5. Introduire distribution et droits du logiciel libre, distincts du prix ; ne pas déclarer toutes les licences
   identiques ni attribuer à un fournisseur tous les composants. Prévoir les sources GNU et BusyBox.

**Schéma à produire.** Une zone matériel sous une zone noyau ; au-dessus, bibliothèque, shell et application.
Description : le shell et les programmes demandent des services au noyau ; la distribution assemble des
composants et leurs configurations, elle n'est pas une quatrième couche qui exécute les trois autres.

**Manipulation/exercice.** Fiches fournies pour noyau/bibliothèque/shell et pour un inventaire complet.
Associer les trois rôles puis choisir l'inventaire représentant une distribution.
Départ sans association ni choix ; deux critères, l'association complète et le choix d'assemblage.
**Indice :** chercher qui fournit les services du noyau, qui aide les programmes, qui lit les commandes.
**Corrigé à rédiger :** noyau/services, bibliothèque/fonctions utilisables par les programmes,
shell/interprétation des commandes ; distribution/assemblage. Traiter « Bash est le noyau » sans révéler
la solution après chaque erreur d'association.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Associer les trois composants à leur rôle | O1 | Trois paires exactes ; bibliothèque et noyau ne sont pas interchangeables |
| Choisir le sens d'une distribution et de la provenance GNU | O2 | Un assemblage, dont les composants ont leurs propres origines ; tous les outils d'un système Linux ne sont pas GNU |
| Choisir ce que « libre » ne garantit pas | O2 | Pas nécessairement gratuit ; parler des droits selon la licence, pas d'absence de licence |

**Résumé/suite.** Rôles, assemblage et provenance séparés ; 04 si publiée.
**Sources :** GNU (définitions/projet), BusyBox ; préciser la source de musl avant de finaliser cet inventaire.

## 04 — Du capteur à l'écran

**O1.** Attribuer au capteur, au pilote dans le noyau et à l'application leurs rôles dans une lecture.
**O2.** Convertir une valeur en millièmes de degré Celsius en degrés Celsius.
**Rappel conseillé :** noyau et espace utilisateur de 03 ; les redéfinir pour garder le témoin autonome.
03 est un conseil de révision, pas la leçon suivante ; la suite du module reste 05 si elle est publiée.

Réutiliser le [témoin existant](../02_FUNCTIONAL_SPECIFICATIONS/exemples/lecture-temperature.md),
ses identifiants et sa version 1 ; ne pas rédiger une seconde leçon concurrente.
Plan : situation de l'armoire → LM75/pilote/hwmon/application → schéma décrit → lecture documentaire → quiz.
La chaîne décrit le trajet de la valeur, pas chaque transaction I²C.
Départ : `23500`, millièmes de degré, chemin sysfs illustratif. Production personnelle : 23,5 °C et trois rôles.
Indice, corrigé et erreurs prévues sont déjà dans le témoin. Ce nombre est montré dans le cours : exercice guidé,
pas preuve d'autonomie. Aucune commande à lancer ; `hwmon0` n'est pas une identité permanente du capteur.

| Quiz existant, sans nouvelle question | Cible | Réponse et raisonnement déjà prévus |
| --- | --- | --- |
| Valeur `8500` à convertir | O2 | 8,5 °C ; expliquer 85 et 8500 |
| Associer les trois descriptions | O1 | Pilote/application/capteur ; trois paires pour une question |
| Changer seulement le texte affiché | O1 | L'application ; ne pas changer matériel ou pilote pour la présentation |

**Résumé/suite.** Grandeur, valeur et affichage distincts ; 05 seulement lorsqu'elle est publiée.
Dans le témoin isolé actuel, garder son retour au plan.
**Sources :** deux pages hwmon/lm75 Linux 6.12 citées par le témoin.
Le [protocole humain, §7](referentiel-mvp.md) reste à exécuter, pas à remplacer
par une nouvelle relecture automatisée.

## 05 — Linux de bureau et Linux embarqué

**O1.** Comparer deux inventaires logiciels et matériels.
**O2.** Relier une différence de configuration à une contrainte de produit fournie.
**Rappel conseillé :** composants et distribution vus en 01/03 ; expliquer chaque rubrique avant comparaison.

**Situation et déroulé à préparer.**
1. Comparer poste d'atelier et boîtier de mesure, tous deux fictifs et sous Linux.
2. Donner leurs contraintes : travail humain polyvalent pour le poste ; acquisition et maintenance prévues
   pour le boîtier. Ne pas confondre « pas d'écran » et « pas d'espace utilisateur ».
3. Fiches originales : poste avec bureau graphique et outils variés ; boîtier avec application de mesure,
   services prévus et stockage défini. Pas de quantité de RAM présentée comme définition de l'embarqué.
4. Deux inventaires textuels gardent les mêmes catégories matériel/noyau/espace utilisateur ; décrire ce
   qui est commun et ce qui change. Un système embarqué peut aussi avoir un écran ou un environnement graphique.
5. Ne pas enseigner que le noyau est nécessairement différent, qu'embarqué veut dire temps réel ou que
   le boîtier est automatiquement plus sûr.

**Manipulation de Lecture.** Départ : les deux inventaires et leurs contraintes ; production personnelle :
relever un élément commun et deux différences reliées aux usages. Les rubriques viennent de la fiche.
**Indice :** comparer d'abord la fonction du produit puis ses programmes, pas seulement ses capacités.
**Corrigé à prévoir :** noyau Linux commun, programmes d'interface et de mesure adaptés aux fonctions.
Accepter d'autres comparaisons justifiées par les inventaires ; pas de notation de texte libre.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Associer éléments d'inventaire aux couches | O1 | Composants matériels, noyau et programmes distincts ; même vocabulaire pour les deux fiches |
| Choisir pourquoi le boîtier fourni n'a pas de bureau graphique | O2 | Ce n'est pas demandé par sa fonction décrite ; ce n'est pas une interdiction de Linux embarqué |
| Choisir ce qu'on ne peut déduire des inventaires | O2 | Ni garantie temps réel ni sécurité validée ; une liste de composants ne mesure pas ces propriétés |

**Résumé/suite.** Fonction et contraintes, pas taille ou apparence seules ; 06 si publiée.
**Sources :** inventaires originaux ; documentation Linux et manuels des composants cités au moment de leur sélection.

## 06 — Pourquoi le programme du PC ne s'exécute-t-il pas sur la carte ?

**O1.** Associer un binaire aux caractéristiques de la cible fournie.
**O2.** Choisir une chaîne qui tourne sur l'hôte annoncé et produit pour la cible annoncée.
**Rappel conseillé :** programme, processeur et bibliothèque ; définir binaire, architecture et ABI avant l'exercice.

**Situation et déroulé à préparer.**
1. Un programme construit pour le PC doit rejoindre deux cartes ; ne pas lui demander de l'exécuter.
2. Distinguer carte, processeur et famille d'architecture. Situer Cortex-A dans l'écosystème Arm sans
   faire de ce nom une distribution ou une carte. Mentionner Raspberry Pi et BeagleBone comme familles
   de cartes, avec un modèle et une source constructeur précis avant publication, sans achat requis.
3. Fournir les fiches fictives ci-dessous ; expliquer les champs par mots, sans imposer `readelf`.
4. Schéma hôte → chaîne de compilation → binaire pour la cible, avec description de chaque flèche.
5. Expliquer que même architecture ne garantit pas tout : ABI, instructions et environnement comptent.
   Les chargeurs et bibliothèques dynamiques seront approfondis avec les toolchains, pas cachés dans la notation.

| Fiche de cible fictive | Architecture et format annoncés | ABI et environnement de l'exemple |
| --- | --- | --- |
| PC de construction | x86-64, ELF64, petit-boutiste | Linux x86-64 |
| Carte A | ARMv7-A 32 bits, ELF32, petit-boutiste | Linux, EABI hard-float |
| Carte B | AArch64 64 bits, ELF64, petit-boutiste | Linux, ABI LP64 ; pas de compatibilité 32 bits dans le système fourni |

Les trois binaires B-PC/B-A/B-B portent les mêmes caractéristiques que leurs fiches respectives.
Ce sont des métadonnées pédagogiques normalisées, pas des sorties obtenues sur des fichiers compilés.
Dans ce jeu, les instructions et interfaces du noyau nécessaires sont supposées satisfaites, les programmes
liés statiquement ; on ne généralise pas cette simplification à toute application.
Hôte des trois chaînes : **Linux x86-64 fictif**, pas l'ordinateur réel du lecteur. Proposer les cibles
`x86_64-linux-gnu`, `arm-linux-gnueabihf` et `aarch64-linux-gnu`, toutes avec ABI et capacités précisées.
Les préfixes sont des conventions de noms, pas la preuve qu'un outil est installé ou tourne sur cet hôte.
Avant la manipulation, donner la correspondance lisible : première chaîne vers PC, deuxième vers A, troisième
vers B. Expliquer que `arm`, `linux` et `gnueabihf` renseignent ici la cible et son ABI, pas l'hôte.
Conserver les libellés cible/ABI à côté des préfixes dans les choix : on évalue la relation hôte/cible,
pas la mémorisation d'une convention de nom.

**Manipulation/exercice.** Associer les trois binaires aux trois cibles puis choisir la chaîne produisant
pour A depuis le PC. Départ sans réponse ; critère d'association complète puis critère de chaîne correcte.
**Indice :** comparer la cible du programme à la machine qui devra le lancer, pas à celle du développeur.
**Corrigé à rédiger :** B-PC/PC, B-A/A, B-B/B ; chaîne pour ARM EABI hard-float sur l'hôte donné.
Le cas B exclut explicitement le 32 bits : ne pas enseigner qu'un système 64 bits ne peut jamais le prendre en charge.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Choisir la cible d'un autre binaire fictif nommé `programme-pc`, mais décrit ELF64 AArch64 LP64 | O1 | B selon les métadonnées et les hypothèses du jeu, pas PC selon le nom ; ELF64 seul ne distingue pas x86-64 d'AArch64 |
| Choisir où tournent la chaîne et son résultat | O2 | Chaîne sur l'hôte x86-64, résultat sur la cible annoncée ; le compilateur n'a pas à tourner sur la carte |
| Choisir ce qui suffit pour garantir une exécution réelle | O1 | Le seul mot « ARM » ne suffit pas ; l'exercice a fourni des hypothèses, pas une preuve d'exécution |

**Résumé/suite.** Hôte, cible et ABI ; fin du module → retour au plan. Conseiller Commandes Linux si publié.
**Sources :** GCC 14.2.0 ARM/AArch64, manuels Arm précis et sources constructeurs à qualifier ci-dessous.

## Sources et vérifications à compléter

Les pages relèvent des ressources déjà prévues par
[EDU-001-F03](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md). Les manuels constructeurs nécessiteront
leurs propres fiches lors de leur citation : une page Raspberry Pi n'est pas un manuel publié par Arm.
Aucune fiche de ressource ni date de vérification humaine n'est créée ou approuvée dans ce lot.

| Source primaire proposée | Apport aux plans | État de préparation |
| --- | --- | --- |
| [GNU, Linux and the GNU System](https://www.gnu.org/gnu/linux-and-gnu.html) ; [définition du logiciel libre](https://www.gnu.org/philosophy/free-sw.html) | GNU, noyau, assemblage et droits ; version non figée | Première page : délai de lecture automatique dépassé ; seconde page à lire. Aucune ouverture humaine constatée |
| [About BusyBox](https://busybox.net/about.html) | Outils rassemblés, alternative à certains utilitaires ; version non figée | Réponse automatique HTTP 200, présentation consultée ; cela ne choisit pas une version BusyBox pour le cours |
| [GCC 14.2.0, ARM Options](https://gcc.gnu.org/onlinedocs/gcc-14.2.0/gcc/ARM-Options.html) et [AArch64 Options](https://gcc.gnu.org/onlinedocs/gcc-14.2.0/gcc/AArch64-Options.html) | Différences d'architectures et ABI, notamment hard-float et LP64 | Deux réponses automatiques HTTP 200 ; options consultées, aucun compilateur exécuté |
| [Linux 6.12, No-MMU memory mapping support](https://docs.kernel.org/6.12/admin-guide/mm/nommu-mmap.html) | Ne pas déclarer Linux universellement impossible sans MMU | Réponse automatique HTTP 200, section de portée consultée ; aucune compatibilité promise pour M |
| [Documentation Arm](https://support.arm.com/documentation) | Définitions MCU/MPU et Cortex-A | Manuel et révision précis à choisir puis lire ; ne pas présenter cet index comme vérification d'un composant |
| [Raspberry Pi, processeurs](https://www.raspberrypi.com/documentation/computers/processors.html) | Distinguer famille de cartes, modèle et processeur en 06 | Lecture automatique refusée HTTP 403 ; ouverture humaine nécessaire, sans contourner ce refus |
| [BeagleBone Black Overview](https://docs.beagleboard.org/boards/beaglebone/black/ch04.html) | Exemple de modèle de carte à distinguer de son processeur | Réponse automatique HTTP 200, aperçu consulté ; documentation variable à dater pour le cours |

Constats automatiques du **28 décembre 2026**, pas contrôles humains des ressources. Ils ne prouvent pas que les
pages seront encore identiques à la publication. Ne pas masquer les refus ni annoncer toutes les sources vérifiées.
Si musl est retenue en 03, citer sa documentation officielle et préparer son rattachement avant publication ;
ne pas attribuer sa bibliothèque au projet GNU faute de source.
Les tableaux et dessins restent originaux ; aucun binaire, extrait de manuel ou visuel tiers n'est redistribué.

## Traçabilité et preuves futures

`EDU-002-F01` → `EDU-002-US01`, avec couverture `EDU-001-F04` et prérequis `F02`.
Les tâches sont locales et proposées ; P01 à P08 décrivent la relecture et la recette à poursuivre.
Dans ce lot, seuls les décomptes, rattachements et cohérences documentaires sont contrôlés ; aucun scénario
n'est exécuté sur un cours publié, une interface ou avec un participant.

| Tâche proposée | Preuve : état initial → action → résultat attendu | Référence |
| --- | --- | --- |
| Conserver le périmètre | P01 : six plans → comparer repères/types/chapitres → trois Exercice, trois Lecture, aucun terminal ou cours publié ajouté, mêmes chapitres N0 | EDU-001-F04 ; TEST-EDU-001-07 |
| Aligner les objectifs | P02 : O1/O2 de chaque plan → suivre manipulation puis trois intentions de quiz → objectifs couverts, libre justification des Lectures jamais notée automatiquement | EDU-002-F01/F02 ; TEST-EDU-002-06 |
| Éprouver les fiches | P03 : RAM/flash inversées, choix P pour la sonde hors budget, noyau confondu avec Bash → relire les critères → défaut expliqué à partir des données, pas de règle universelle inventée | EDU-002-F03/F04 ; TEST-EDU-002-01 |
| Garder le témoin unique | P04 : plan 04 → suivre son lien → mêmes identifiants et trois questions, lecture sans acquis automatique ; statut d'essai humain toujours non réalisé tant que sans retour | EDU-002-F01/F03 ; TEST-EDU-002-27 |
| Distinguer les cibles | P05 : B-A proposé à B, ou ELF64 seul utilisé pour choisir → vérifier selon les fiches → refus expliqué, hôte/cible séparés et limite de compatibilité rappelée ; aucun lancement de binaire | EDU-002-F01 ; TEST-EDU-002-01 |
| Relire l'accès | P06 : futur site au clavier/lecteur d'écran, 360 px puis 320 CSS px/zoom, images absentes → schémas compris en texte, associations sans geste exclusif, pas de page élargie | UI-001 ; TEST-UI-001-27 |
| Traiter les limites | P07 : réponse vide, indice/corrigé, stockage refusé ou rechargement → règles EDU-002 existantes, pas de point pour la consultation, acquis déjà enregistrés conservés | EDU-002-F02/F03 ; TEST-EDU-002-09 et TEST-EDU-002-10 |
| Préparer la publication | P08 : source bloquée, manuel sans révision, manque de correction ou essai humain absent → revue de préparation → état nommé et traité avant les cours concernés ; les plans ne deviennent pas des leçons publiées | EDU-001-F03/EDU-002-F01 ; TEST-EDU-002-01 |

## Relectures, arbitrages et passation

Fiches, objectifs et durées sont proposés ; aucun nouvel identifiant, format de données ou barème n'est accepté.
Il reste à préparer les énoncés, variantes, distracteurs, corrections et illustrations finales, avec les sources
précises et les observations humaines. Aucun résultat sur carte, navigateur, compilateur ou participant n'est inventé.
**Relectures :** six lectures croisées, puis quatre contre-relectures ciblées ; aucun blocage documentaire restant.

| Profil ou mandats consultés | Constats et traitement |
| --- | --- |
| `ela-pedagogie` | Définition de l'interface série, facteur KiB/MiB et correspondance préfixe/cible rendus explicites avant les questions ; contre-relecture favorable. Durées et compréhension réelles restent à éprouver. |
| `ela-linux-embarque` | Rôles, contraintes M/P, couches, GNU/BusyBox et limites du bureau/embarqué cohérents ; avis favorable. Qualification des sources et avis humain toujours nécessaires avant les cours. |
| `ela-toolchains` | Métadonnées fictives, hôte/cible/ABI et limites de la liaison statique explicites ; contre-relecture favorable après ajout des libellés à côté des préfixes et de la variante de quiz. |
| `ela-catalogue` | Six types et douze chapitres conformes ; contre-relecture distinguant prérequis 03 et suite 05 du témoin. L'échelon chapitre du catalogue reste un arbitrage de phase 5, non tranché par ce plan. |
| `ela-quiz` | Rattachements des intentions 01/02 précisés ; quiz 06 fondé sur un autre binaire au nom trompeur, pas la recopie de l'exercice. Contre-relecture favorable ; les énoncés/distracteurs complets restent à écrire. |
| `ela-ressources`, `ela-accessibilite`, `ela-licences`, `ela-recette` | Dates et limites des lectures automatiques, refus d'accès, textes alternatifs, droits et huit scénarios de relecture/recette correctement séparés des validations humaines ou navigateur ; avis favorable. |

Ces avis n'approuvent ni les durées, ni le format du catalogue, ni les cours non encore écrits.
**Base :** `bf1190b`, référentiel local non publié ; conserver le découpage des lots antérieurs dans une future PR.
**Suite documentaire :** [plans du module Commandes Linux](plans-commandes.md), huit leçons, même ID principal ;
ce travail de préparation ne dispense pas de l'essai débutant et de la relecture humaine du témoin avant les
cours en série.
