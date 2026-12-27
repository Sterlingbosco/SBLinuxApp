# LAB-002-F01 — Suivre une séquence de démarrage illustrée

**Règles acceptées, non développées · illustration du MVP.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §§5.4 et 7](../Cahier_de_charge.md) ·
[Décisions](../00_PROJECT_AUDIT.md) · [Illustrations](UI-001-illustrations-mouvement.md).

**LAB-002-US01.** En tant que débutant qui découvre le démarrage, je veux suivre qui
s'exécute et ce qu'il prépare, pour distinguer un programme chargé d'un programme lancé.

**Compétence observable.** Reconstituer les dépendances de l'exemple, situer le premier
programme utilisateur et dire ce qu'un message isolé ne permet pas de conclure.
**Public et prérequis.** Parcours Bootloader et Device Tree, niveau 3 du programme ;
notions de processeur, mémoire, stockage, noyau et application, rappelées dans le texte.
Pas de carte, de compte, de logiciel installé ou de ligne de commande requis.
**Durée de lecture visée.** Trois à cinq minutes, à vérifier avec un débutant :
ce n'est pas une durée mesurée de démarrage.

**Déclencheur.** Ouvrir le passage d'une leçon publiée qui contient cette illustration.
**Données.** Scénario et versions de référence, six étapes avec acteur, rôle, données
et suite attendue ; textes et figures fixes correspondantes, préférence d'affichage.
**État initial proposé.** Étape 1 sur 6. La position reste dans la page courante ;
changer la taille, consulter une aide ou revenir d'un autre onglet ne la remet pas au départ.

**Périmètre.** Storyboard textuel et contrat d'une illustration, pas une nouvelle leçon,
un émulateur ou un simulateur de panne. Aucune carte ni aucun noyau ne sont exécutés.
Ni terminal U-Boot, commande hôte, fichier à fournir, compilation, temps mesuré ou journal
produit par une exécution. Les visuels et l'interface restent à produire.
L'interface, le hors-ligne et la mise à jour suivent DEC-032 à DEC-037.

## Rattacher le dessin aux apprentissages prévus

Les numéros ci-dessous sont les repères du [plan de couverture](EDU-001-couverture-mvp.md),
pas des adresses ou de nouveaux identifiants de leçons.

| Leçon prévue | Apport de l'illustration |
| --- | --- |
| 22 — De la mise sous tension au noyau | Ordre de cet exemple, SPL déjà placé ; distinguer chargement et lancement. |
| 23 — Pourquoi un SPL avant U-Boot sur certaines cartes ? | Mémoire interne et RAM externe, sans rendre le SPL obligatoire sur toute carte. |
| 24 — Charger le noyau et le Device Tree | Noyau, DTB, ligne de commande et initramfs éventuel : programme et données ne sont pas confondus. |
| 25 — Lire la ligne de commande du noyau | Les paramètres sont des données d'entrée ; ils ne sont pas une étape qui s'exécute. |
| 26 — Du noyau à la première application | Système racine, init et variante initramfs séparés. |
| 27 — Le système ne démarre plus | Limite d'un dernier message, pas un diagnostic automatique ni une panne à injecter. |

Le cours conserve son exercice, son quiz et leurs règles
[EDU-002](EDU-002-exercice.md). Parcourir les images n'est pas un exercice supplémentaire
et ne remplace pas la remise en ordre de la leçon 22.

**Exercices protégés.** L'exercice de la leçon 22 ne reprend ni les six titres ni leur découpage : il
fait ordonner des événements plus précis, comme « le noyau est en RAM » et « le noyau s'exécute ».
L'extrait de la leçon 27 ne s'arrête pas à `Starting kernel ...`, déjà expliqué ici.

Aucun nouveau contenu n'est annoncé
publié du seul fait que cette spécification existe.

## Hypothèses de la carte pédagogique

Exemple original simplifié, **pas une procédure pour une carte commerciale** :

- processeur ARM 32 bits ; ROM de démarrage du fabricant et petite mémoire interne ;
- stockage contenant les éléments nécessaires ; RAM externe préparée par le SPL ;
- U-Boot 2024.10 complet, puis Linux 6.12 avec un DTB adapté à la carte ;
- chemin principal sans archive initramfs externe ni fichier `/init` dans la racine initiale
  en RAM : le noyau dispose des pilotes intégrés nécessaires à l'accès au stockage et au
  système de fichiers racine ;
- système racine persistant prévu par les paramètres, contenant `/sbin/init` et ses
  dépendances ; init démarre ensuite les services et l'application de l'exemple.

Le comportement exact de la ROM et de l'initialisation mémoire dépend du composant.
Il est **supposé ici**, pas déduit d'une mesure ou d'un manuel de carte non cité.
D'autres cartes n'ont pas de SPL, ont d'autres firmwares ou un autre chemin de démarrage.
La compression de l'image, les détails des registres, les autres processeurs et les
initialisations parallèles ne sont pas représentés : le dessin suit les dépendances utiles.
Ce n'est ni une chaîne universelle ni une recette de configuration.

## Les six étapes de référence

Chaque étape doit pouvoir être lue comme une carte verticale : numéro, titre, acteur,
texte explicatif et suite. Le tableau est le storyboard, pas une grille à imposer sur mobile.

| Étape et titre | Qui s'exécute ? | Ce qui est préparé et ce qui suit |
| --- | --- | --- |
| 1 — Le code de départ | Boot ROM, avant Linux | Dans cet exemple, le code du fabricant charge le petit SPL depuis le stockage vers la mémoire interne puis le lance. Linux ne s'exécute pas encore. |
| 2 — Préparer la RAM externe | SPL, avant Linux | Il prépare la RAM externe, y charge U-Boot complet puis lui passe la main. Le processeur exécute déjà du code ; il n'attend pas Linux pour fonctionner. |
| 3 — Préparer puis lancer Linux | U-Boot complet, avant Linux | Il place l'image du noyau et le DTB en RAM, prépare les paramètres, transmis ici dans le DTB (nœud `/chosen`), puis lance le noyau selon le protocole de la cible. Montrer deux moments distincts : fichiers prêts, puis transfert de contrôle. |
| 4 — Initialiser et accéder à la racine | Noyau Linux | Le noyau utilise les informations reçues et initialise les sous-systèmes nécessaires. Dans le chemin principal, il monte la racine persistante prévue, puis lance `/sbin/init`, aucun autre programme n'étant demandé par `init=`. Le système racine est une arborescence, pas un programme. |
| 5 — Le premier programme utilisateur | `/sbin/init`, PID 1, en espace utilisateur | Le programme choisi pour init démarre l'environnement utilisateur et les services. Il n'est pas nécessairement systemd. Le noyau reste actif : il n'est pas remplacé par init. |
| 6 — Les services et l'application | Programmes en espace utilisateur, avec les services du noyau | Dans l'exemple, init et ses descendants lancent les services nécessaires puis l'application du boîtier. L'apparition d'une application ne prouve pas que tous les périphériques sont correctement configurés. |

**Données, pas programmes.** Le DTB décrit le matériel ; il n'est pas exécuté après
U-Boot comme s'il était un second noyau. La ligne de commande transmet des paramètres.
Un système racine contient des fichiers et programmes ; on le monte, on ne « l'exécute » pas.
La RAM reçoit ici des images et des données : elle ne devient pas pour autant le stockage
persistant du système racine.

### Description complète, sans image

Le processeur commence par le code de la Boot ROM dans cette carte pédagogique.
La ROM lance le SPL en mémoire interne. Le SPL prépare la RAM externe et y charge
U-Boot complet. U-Boot prépare en RAM le noyau et les données dont il aura besoin.
**À ce moment, charger Linux ne signifie pas encore l'exécuter.** U-Boot lui passe ensuite
le contrôle. Dans le chemin principal retenu, Linux prépare l'accès à la racine persistante,
la monte et lance `/sbin/init` en espace utilisateur avec le PID 1. Init et ses descendants
démarrent les services et l'application. Le noyau continue à gérer les ressources.

```text
Avant Linux : Boot ROM -> SPL -> U-Boot
                               |
                  noyau, DTB et parametres prets
                               |
                      U-Boot lance Linux
                               v
Noyau Linux : initialisation -> montage de la racine choisie
                               |
                    lancement de /sbin/init
                               v
Espace utilisateur : init (PID 1) -> services -> application
```

Les flèches représentent les dépendances et passages expliqués, pas des durées ni
l'ordre complet de chaque accès au stockage. Avant Linux, les firmwares ne sont pas
des processus Linux en « espace utilisateur ». Les trois zones restent nommées sans couleur.

## Variante expliquée, pas branche de simulateur : initramfs

Le chemin précédent n'est pas celui de tous les systèmes. Un initramfs est une archive
de fichiers, éventuellement compressée, intégrée au noyau ou fournie séparément par le
chargeur. Le noyau l'extrait dans le système initial en mémoire.

Si ce système contient un `/init` utilisable, Linux le lance comme PID 1 **avant** le
montage éventuel d'une racine persistante. C'est alors ce programme utilisateur qui peut
préparer l'accès à une autre racine, y basculer et remplacer son programme par un autre init.
Ce remplacement ne crée pas un deuxième PID 1. Le système peut aussi rester sur sa racine
en mémoire sans monter de racine persistante.

Cette variante est décrite à part, surtout pour les leçons 24 et 26 : ne pas ajouter
« initramfs » comme un programme obligatoire entre noyau et init dans les six cartes.
Elle ne reçoit pas de bouton de configuration ou d'injection de panne.
Si un pilote indispensable à l'accès à la racine n'est pas intégré au noyau, le chemin
principal retenu n'est pas applicable tel quel ; un initramfs peut notamment fournir ce pilote.

## Exemple de relecture et limite d'observation

**Question de lecture, sans saisie ni score.** À l'étape 3, les fichiers du noyau et du DTB
sont prêts en RAM. Quel programme s'exécute encore avant le transfert ?

**« Comparer avec l'explication »,** partie à ouvrir, utilisable sans script : « C'est U-Boot. La
présence des fichiers ne prouve pas que Linux a commencé. »

Cette question ne crée ni tentative ni corrigé d'exercice à révéler.

**Un message ne suffit pas.** Dans le code ARM de U-Boot 2024.10, `Starting kernel ...`
est un message du chargeur avant l'appel au noyau. Ce n'est pas un message attestant
l'initialisation de Linux. Le montrer comme exemple documentaire, pas comme résultat
produit en avançant l'illustration. Sans la suite des observations, ne pas conclure que
le noyau fonctionne, que la racine est montée ou qu'une cause unique explique un silence.
La leçon 27 garde son propre extrait et ses critères : cette figure ne fabrique pas son journal.

## Parcourir l'illustration dans une leçon

**Six états fixes pour tous**, même si les animations sont autorisées.
Pas d'autoplay, de chronomètre ou de moteur de démarrage à développer pour ce lot.
Les règles de réduction acceptées sous DEC-020 restent applicables aux autres mouvements.

- Montrer « Exemple illustré : aucun démarrage réel » et « Étape N sur 6 », avec le titre,
  l'acteur et le texte de l'étape. La description complète reste visible à proximité.
- « Étape précédente » et « Étape suivante » nomment leur contexte d'illustration.
  Le focus reste sur la commande ; nouveau rang, titre et texte sont lus une fois.
  Aux bornes, pas de boucle ni retrait du contrôle focalisé ; indisponibilité perceptible.
- Tab et Maj+Tab sortent normalement. Aucun survol, glisser-déposer ou raccourci global requis.
  Les textes, zones et relations suivent [UI-001-F04](UI-001-illustrations-mouvement.md).
- La position de lecture n'est pas enregistrée dans la progression, exportée ou transformée
  en fragment d'URL. L'illustration est dans la leçon, sans nouvelle page « laboratoire ».
- Lire, relire ou revenir à une étape ne valide ni quiz, exercice, étape de projet, XP ou badge
  et ne modifie pas « Reprendre ». L'ouverture de la leçon suit, elle, ses règles habituelles.
- Une aide, un réglage d'affichage ou un retour sur l'onglet conserve l'étape et le travail voisin.
  Une nouvelle ouverture de la page repart à l'étape 1 ; ne pas promettre de sauvegarde du rang.

Les liens vers un autre cours ne sont proposés que si le contenu est publié, avec les règles
d'ouverture protégeant l'activité en cours. La figure n'ajoute pas une seconde navigation de parcours.

## Cas dégradés et cohérence des contenus

| Situation | Résultat attendu |
| --- | --- |
| Image absente ou refusée | Titre, acteur, texte et description complète restent lisibles ; appliquer le réessai d'illustration proposé en UI-001-F04, sans rechargement ni modification de l'essai. |
| Script d'illustration indisponible | Le récit complet reste lisible ; ne pas promettre le fonctionnement du quiz ou d'un terminal sans script. |
| Réduction ou taille modifiée, écriture de préférence refusée | Effet et conservation selon USER-001-F04, sans perte de position, de focus ou de réponse. Aucun mouvement nécessaire pour comprendre. |
| Progression inaccessible ou d'un format plus récent | Aucun effet sur la lecture du schéma. Les protections USER-001 restent distinctes, sans effacement pour réparer une image. |
| Hors connexion | Selon CORE-001-F03, les fichiers nécessaires des six états et leurs textes appartiennent à l'unité de la leçon ; une partie manquante interdit de la déclarer complète. Pas de transfert supposé depuis l'autre contexte navigateur/application. |
| Illustration ou leçon mise à jour | Ne pas assembler une ancienne explication avec une figure d'une autre version. Les règles de cache et de mise à jour sont celles de CORE-001-F03/F04. |
| Scénario absent ou contradictoire dans une future publication | Signaler le contenu et la contradiction ; ne pas remplacer silencieusement la carte pédagogique par un autre scénario ni publier une séquence dite universelle. |

Réutiliser les contrôles de lisibilité UI-001 : 360 px en « Très grande », reflow à 320 CSS px,
zoom, clavier/lecteur d'écran et grand écran. Le tableau documentaire ne devient pas un tableau
large obligatoire dans l'application. Les figures originales gardent leur description et leurs
sources dans le contenu de cours ; pas de chargement d'image ou de page depuis un tiers.

## Recette future

`LAB-002` → `LAB-002-F01` → `LAB-002-US01`. Critère WBS : illustration compréhensible du
démarrage dans les cours MVP, sans dépendance cachée à une simulation enrichie.
**Aucun de ces cas n'est implémenté ou exécuté sur le produit ; aucune carte, VM ou image
Linux n'a été démarrée pour ce document.** Les contrôles documentaires ne prouvent pas le
fonctionnement d'une cible. Noter scénario, versions, étape, préférences et mode d'entrée.
Les variantes de préférences et de largeur indiquées se vérifient séparément, avec un résultat
par configuration : un essai ne vaut pas validation de toute la matrice.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| LAB-002-T01 : décrire les acteurs et dépendances | TEST-LAB-002-01 | Scénario principal → parcourir les six cartes et leur description → Boot ROM/SPL/U-Boot avant Linux, noyau puis PID 1 et services distingués ; noyau chargé à l'étape 3 non présenté comme déjà lancé. |
| LAB-002-T01 | TEST-LAB-002-02 | Documentation des phases U-Boot 2024.10 citée, où SPL est facultatif → comparer avec les limites de l'illustration → SPL maintenu dans notre exemple mais non imposé à toutes les cartes ; aucune procédure pour une carte réelle non documentée. |
| LAB-002-T01 | TEST-LAB-002-03 | Étapes 3 à 5 → nommer noyau, DTB, paramètres et racine → programme, données et arborescence distingués ; racine montée, pas « exécutée » ; init en espace utilisateur sans disparition du noyau ; hypothèse de pilotes nécessaires intégrés visible. |
| LAB-002-T02 : expliquer la variante et ses limites | TEST-LAB-002-04 | Cas avec initramfs et `/init` utilisable → lire la variante → archive extraite, `/init` lancé PID 1 avant l'éventuelle racine persistante, remplacement éventuel gardant PID 1 ; pas d'initramfs obligatoire ni de mélange avec le chemin principal. |
| LAB-002-T02 | TEST-LAB-002-05 | Exemple `Starting kernel ...` seul → demander ce qu'il atteste → message U-Boot identifié, aucune preuve de démarrage Linux complet ni cause unique de panne ; pas de faux journal généré par les boutons. |
| LAB-002-T03 : parcourir sans évaluer | TEST-LAB-002-06 | Ouverture puis commandes précédente/suivante au clavier et au toucher → étape 1 puis étapes demandées, annonces uniques et focus conservé, bornes sans boucle ni disparition, Tab libre ; aucune navigation de leçon involontaire. |
| LAB-002-T03 | TEST-LAB-002-07 | Exercice voisin saisi, puis lecture et relecture de la figure → réponse intacte, aucun résultat, XP, badge, projet ou Reprendre modifié par les commandes d'illustration ; pas de rang ajouté à l'export. |
| LAB-002-T03 | TEST-LAB-002-08 | À l'étape 4, quatre combinaisons appareil/site, modification d'affichage puis retour d'onglet → figure fixe, position et focus conservés selon USER-001 ; 360 px Très grande puis 320 CSS px/zoom et grand écran : acteurs, relations et contrôles lisibles sans couleur seule. |
| LAB-002-T04 : garder le récit utilisable | TEST-LAB-002-09 | Images puis script d'illustration indisponibles → lecture du récit → mêmes dépendances, variante et limites compréhensibles ; pas de blocage de toute la leçon ni promesse d'exécution Linux. Réessai d'image : pas de rechargement de l'activité. |
| LAB-002-T04 | TEST-LAB-002-10 | Hors connexion ou mise à jour (CORE-001-F03/F04), fichier nécessaire d'une étape absent ou version incohérente → pas d'unité annoncée complète ni de mélange de versions ; récit disponible conservé, acquis intacts, contexte navigateur/application respecté. |
| LAB-002-T05 : contrôler le contenu avant publication | TEST-LAB-002-11 | Scénario sans hypothèses, image sans description variante présentant deux PID 1, ou exercice de la leçon 22 reprenant les six titres dans l'ordre → revue du contenu → contradiction et contenu nommés avant publication ; présence automatisable distincte de la relecture humaine technique/pédagogique. |
| LAB-002-T05 | TEST-LAB-002-12 | Leçons 22–27 encore planifiées ou en brouillon → intégrer la référence dans le futur catalogue → aucun lien vers un brouillon ni page de laboratoire inventée ; sources/versions et mention illustrative conservées, aucun environnement réel lancé ou téléchargement tiers automatique. |

## Décisions

**Déjà fixé :** périmètre illustratif LAB-002 de la WBS, leçons planifiées du MVP (DEC-006),
évaluation séparée de la consultation, préférences (DEC-020), adresses des contenus publiés
(DEC-030), hors-ligne, mise à jour et interface (DEC-032 à DEC-037).

**Accepté ensuite (DEC-038) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Référence pédagogique ARM32 avec SPL, U-Boot 2024.10 et Linux 6.12 | Réutiliser les versions documentaires du projet et expliciter les hypothèses. | Prétendre à une séquence commune à toutes les cartes ou choisir une carte réelle sans validation. |
| Six cartes fixes avec description complète | Montrer les acteurs et le passage chargé/lancé sans moteur de simulation. | Animation ou simulateur configurable dès ce lot. |
| Chemin principal sans `/init` d'initramfs, variante expliquée séparément | Éviter un ordre faux entre PID 1 et montage de la racine persistante. | Mélanger les deux chemins dans une chronologie unique. |
| Illustration dans les leçons, rang local et aucune évaluation propre | Ne pas dupliquer parcours, sauvegarde ou règles de réussite. | Page de laboratoire et progression de lecture supplémentaires. |

## Revue et passation

Quatre relectures en lecture seule ont croisé les mandats `ela-demarrage` /
`ela-linux-embarque`, `ela-noyau` / `ela-rootfs`, `ela-pedagogie` / `ela-labs-visuels` /
`ela-exigences`, ainsi que `ela-accessibilite`, `ela-espace-personnel`, `ela-pwa` et
`ela-recette`. Aucun point bloquant relevé. Deux contre-relectures ont confirmé :

- la définition d'initramfs du [corpus de notions](EDU-003-notions.md), précisée pour
  inclure l'archive intégrée ou fournie au démarrage, sans rendre le pilote d'exemple obligatoire ;
- la comparaison du test 02 fondée sur la source U-Boot citée, plutôt qu'une carte non nommée,
  et les résultats à consigner séparément pour chaque configuration du test 08.

Le repère de lecture reste à éprouver avec un débutant. La consultation de ce lot est
datée du 27 décembre, sans redater les références antérieures du projet.
Le mainteneur a ensuite accepté les choix ci-dessus (DEC-038).
Ces avis ne remplacent ni la relecture humaine du glossaire et du scénario ni les essais
des visuels et de l'interface ; ils ne prouvent aucun comportement sur matériel.

**Relecture de cohérence du 27 décembre 2026,** avant publication : `ela-demarrage` et `ela-exigences`.
Corrigé : exercices des
leçons 22 et 27 protégés, choix d'init et paramètres précisés.

- **`EDU-002` :** la leçon 22 évalue l'ordre de son exemple et la 24 les entrées du noyau ;
  la figure ne remplace ni leurs questions ni leurs critères.
- **`UI-001` :** produire les figures, leurs variantes et contrôles ; vérifier dimensions,
  annonces, focus et absence de mouvement nécessaire avant toute déclaration de compatibilité.
- **`LAB-002-F02` :** décliner nœuds et propriétés d'un DTS, sans éditeur enrichi ni prétention
  de compilation ; conserver la distinction entre DTB de données et programme exécuté.
- **Sources et relecture humaine :** confronter toute adaptation à une carte concrète à son
  manuel et à sa configuration, puis faire essayer l'explication par un débutant et un référent boot.
- **CORE / OPS :** unités complètes, cohérence des versions, attribution et liens publiés ;
  aucun choix d'architecture ou de domaine tranché par cette illustration.

**Suite :** `LAB-002-F02`, nœuds et propriétés du Device Tree illustrés.

## Sources de conception

Consultation documentaire le 27 décembre 2026 ; pas de construction ni d'essai sur cible.
Le scénario et les descriptions sont originaux ; les documents externes restent sous leurs droits.

- [U-Boot 2024.10, chargement par TPL/SPL](https://docs.u-boot-project.org/en/v2024.10/usage/spl_boot.html) :
  SPL facultatif, préparation de la RAM et chargement d'U-Boot complet ; autres chaînes possibles.
- [Linux 6.12, démarrer ARM Linux](https://docs.kernel.org/6.12/arch/arm/booting.html) :
  responsabilités du chargeur, mémoire et données transmises au noyau ; pas un manuel de notre carte fictive.
- [Linux 6.12, ramfs, rootfs et initramfs](https://docs.kernel.org/6.12/filesystems/ramfs-rootfs-initramfs.html) :
  extraction, `/init`, PID 1 et bascule éventuelle de racine.
- [Linux 6.12, init introuvable](https://docs.kernel.org/6.12/admin-guide/init.html) :
  accès à la racine, pilotes et dépendances du programme init.
- [U-Boot 2024.10, code ARM de démarrage](https://github.com/u-boot/u-boot/blob/v2024.10/arch/arm/lib/bootm.c) :
  annonce `Starting kernel ...` avant l'appel au noyau, pas une attestation de son initialisation.
