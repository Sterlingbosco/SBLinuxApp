# EDU-002-F01 — Plans du module Architecture Kernel

Phase documentaire 7 · **Plans proposés, pas sept cours prêts à publier**.
[Référentiel](referentiel-mvp.md) · [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Couverture DEC-006](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-couverture-mvp.md) ·
[Figures du noyau](../02_FUNCTIONAL_SPECIFICATIONS/LAB-002-materiel-noyau.md) ·
[Format des contenus](../05_DATA_MODEL/contenus.md)

**À qui sert ce document ?** À l'auteur des leçons 15 à 21. Il dit quoi expliquer, quoi faire faire et quelles erreurs
prévoir. **Acteur final :** un débutant qui connaît quelques commandes Linux, sans savoir programmer en C.
**But du module.** Comprendre le rôle du noyau et lire ce qu'il montre. L'élève ne compile ni ne modifie aucun noyau.
**Déclencheur.** Préparer les sept leçons, sous `EDU-002-F01` / `EDU-002-US01`.

Les repères 15 à 21 et O1/O2 sont locaux à ce plan. Les questions de quiz sont des intentions : avant publication,
rédiger chaque énoncé, ses choix et une phrase par mauvais choix, puis les faire relire. Une question qui demande une
valeur ou une association a aussi au moins une erreur prévue (DEC-012) ; elle est notée « Erreur » dans les tableaux.
**Avant d'écrire ces cours :** faire essayer la leçon témoin par un débutant et la faire relire par une personne qui
connaît Linux.

## Cadre commun

| Repère | Type accepté | Chapitres du programme | Durée proposée |
| --- | --- | --- | --- |
| 15 | Exercice | N2.1, N2.3 | 15 min |
| 16 | Exercice | N2.4 | 20 min |
| 17 | Lecture | N2.5, N2.6 | 15 min |
| 18 | Lecture | N2.7, N2.9, N2.10 | 20 min |
| 19 | Exercice | N2.8 | 15 min |
| 20 | Exercice | N2.2, N2.20 | 15 min |
| 21 | Terminal | N2.21, N2.22 | 20 min |

Total proposé : **120 minutes**, dans la fourchette 105–140 du référentiel. Aucune durée n'est mesurée.

- **Ordre affiché :** cours, exercice, quiz, résumé, sources, suite (DEC-057).
- **Quiz :** trois questions, qui couvrent O1 et O2. Les trois réponses doivent être justes.
- **Leçons 17 et 18 :** l'élève compare lui-même sa réponse au corrigé. Seul le quiz termine la leçon.
- **Prérequis :** conseillés, jamais bloquants. Chaque leçon rappelle ce qui lui manque.
- **Version :** Linux 6.12. Tous les relevés sont inventés et le disent, à l'écran et au lecteur d'écran.
- **Exemples protégés :** les exercices ne reprennent ni le capteur LM75, ni le contrôleur I²C, ni `/sys`, employés par
  les figures de `LAB-002-F03`.
- **Associations :** les choix ne s'affichent pas dans l'ordre des réponses.
- **Accès :** listes et boutons nommés, sans glisser-déposer obligatoire ; relevés longs dans un cadre qui défile ; page
  lisible à 360 px, avec un texte agrandi et au clavier.
- Panne, corrigé, rechargement et sauvegarde refusée suivent `EDU-002`. Une panne n'est jamais une mauvaise réponse.

**Un même fil : la porte d'un local technique.** Un boîtier surveille un détecteur de porte et un bouton d'arrêt. Il
envoie un message sur le réseau. Cet exemple est inventé.

## 15 — De quel côté de la frontière ?

**O1.** Dire si une opération est faite par le noyau ou par un programme.
**O2.** Expliquer pourquoi un programme passe par le noyau pour utiliser le matériel.
**Conseillé avant :** leçons 3 et 4. Rappeler noyau, pilote et bibliothèque. Rappeler aussi processus, un programme en
cours d'exécution, et `root`, l'administrateur.

**Déroulé à préparer.**
1. Partir d'une question : si l'application du boîtier plante, pourquoi le reste continue-t-il en général ?
2. Présenter le noyau : il partage le processeur, la mémoire et le matériel entre les programmes.
3. Définir **espace noyau** et **espace utilisateur**. Le processeur a plusieurs niveaux de droits. En
   retenir deux : le **mode noyau** et le **mode utilisateur**, plus limité, celui des programmes ordinaires.
4. Dire la limite : un défaut **dans le noyau**, pilote compris, peut arrêter tout le système. La séparation protège
   surtout des erreurs des programmes.
5. Écarter une confusion : `root` est un utilisateur. Un programme lancé par `root` reste en espace utilisateur.
6. Figure : la version courte « Qui touche au matériel ? » de `LAB-002-F03`, avec son propre texte.

**Exercice.** Départ : six opérations, sans choix. Consigne : « Qui fait le travail : le noyau ou un programme ? »
Un critère : les six paires.

| Opération | Réponse |
| --- | --- |
| Calculer la moyenne de dix nombres déjà en mémoire | Programme |
| Choisir quel processus utilise le processeur ensuite | Noyau |
| Découper en mots une ligne tapée dans le shell | Programme |
| Vérifier les droits quand un programme ouvre un fichier | Noyau |
| Commander la carte réseau pour envoyer un message | Noyau |
| Mettre un nombre en forme avec la bibliothèque C | Programme |

**Erreurs prévues.** Carte réseau placée côté programme, ou bibliothèque C placée côté noyau. Le site dit seulement
le nombre de paires à revoir, sans les nommer (`EDU-002-F04`), puis : « Un programme peut demander un travail sans
le faire lui-même. Pour chaque ligne, qui fait vraiment ce travail ? » **Indice :** « Cherchez ce qui touche au
matériel, ou ce qui se décide pour tous les programmes. » **Corrigé :** expliquer les six choix : par exemple, une
bibliothèque aide les programmes et tourne avec eux. Dire aussi que l'affichage du nombre, lui, demanderait ensuite
le noyau.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Associer pilote, shell et éditeur de texte à leur côté | O1 | Noyau, programme, programme. Erreur : pilote côté programme |
| Choisir où tourne un programme ordinaire lancé par `root` | O1 | Espace utilisateur ; `root` donne des autorisations, pas une place dans le noyau |
| Choisir pourquoi le programme passe par le noyau | O2 | Le noyau contrôle l'accès et le partage entre tous ; ce n'est pas une question de vitesse |

**Résumé/suite.** Deux espaces, une frontière, un seul partageur ; 16 si publiée.

## 16 — Suivre un appel système

**O1.** Remettre dans l'ordre les étapes d'une lecture avec `read()`.
**O2.** Interpréter le nombre rendu par `read()`.
**Conseillé avant :** leçons 13 et 15. Rappeler `/dev`, pilote, octet, mode noyau et mode
utilisateur.

**Déroulé à préparer.**
1. Situation : l'application veut lire le détecteur de porte, présenté sous `/dev/porte`, un nom inventé.
2. Définir **appel système** : une demande faite au noyau par un programme. La bibliothèque C fournit en général une
   fonction du même nom.
3. Expliquer ouvrir, lire, fermer. L'ouverture rend un petit nombre, le **descripteur**, qui désigne le fichier ouvert.
4. Expliquer le résultat de `read()` : un nombre d'octets, parfois plus petit que demandé ; `0` pour une fin de
   fichier ; `-1` pour une erreur, dont la cause est donnée à part. Montrer le C comme un texte à lire, traduit en mots.
5. Une seule phrase sur ce qui varie : « Ici, les données sont déjà prêtes. »
6. Figure 2 de `LAB-002-F03` en entier, avec sa lecture guidée.

**Exercice.** Départ : le fichier est déjà ouvert, l'application en demande 64 et deux octets sont prêts dans le
pilote. Les étapes s'affichent dans
l'ordre **3, 6, 1, 5, 2, 4** ; la page ne montre pas ces numéros. Consigne : « Le fichier est déjà ouvert et
deux octets sont prêts. L'application en demande 64. Remettez cette lecture dans l'ordre. »

| Ordre juste | Étape |
| --- | --- |
| 1 | L'application appelle la fonction `read()` de la bibliothèque C. |
| 2 | Le processeur passe en mode noyau. |
| 3 | Le noyau retrouve le fichier ouvert grâce au descripteur. |
| 4 | Le pilote copie les deux octets prêts dans la mémoire de l'application. |
| 5 | Le processeur revient en mode utilisateur. |
| 6 | L'application lit le résultat : `2`. |

Un critère : l'ordre complet. Chaque étape dépend de la précédente, donc un seul ordre est juste.
**Erreurs prévues.** Étape 4 avant 3 : « Comment le noyau sait-il quel pilote appeler ? » Étape 5 avant 4 : « Au retour,
l'application doit déjà avoir ses octets. »
**Indice :** « Suivez l'aller, puis le retour. La frontière est franchie deux fois. »
**Corrigé :** raconter l'aller et le retour. Préciser que le relevé est simplifié : le noyau fait aussi des contrôles.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Donner le nombre d'octets reçus quand `read()`, à qui on en demande 64, rend `12` | O2 | 12 ; recevoir moins que demandé n'est pas une erreur. Erreur : `64`, le nombre demandé |
| Choisir ce que signifie `0` pour un fichier ordinaire, quand on a demandé 64 octets | O2 | La fin du fichier est atteinte ; une erreur donnerait `-1`. Ne pas proposer « le fichier est vide » : ce serait défendable |
| Sur un autre fichier, placer trois faits avant le passage en mode noyau, pendant, ou après le retour | O1 | L'application choisit combien d'octets demander ; les données sont copiées dans sa mémoire ; elle affiche la valeur. Erreur : la copie placée après le retour |

**Résumé/suite.** Demande, traitement dans le noyau, retour avec un nombre ; 17 si publiée.

## 17 — Processus et ordonnanceur

**O1.** Distinguer un processus en cours, prêt ou en attente.
**O2.** Expliquer une attente à partir d'une chronologie.
**Conseillé avant :** leçon 11. Rappeler processus et milliseconde (ms).

**Déroulé à préparer.**
1. Situation : le boîtier a un seul processeur, mais deux processus : `porte` surveille, `ecran` affiche.
2. Définir trois états simplifiés : **en cours**, **prêt**, **en attente** d'un événement. Dire que Linux en a
   d'autres, et que la commande `ps` réelle ne sépare pas « en cours » et « prêt ».
3. Présenter l'**ordonnanceur** : la partie du noyau qui choisit quel processus prêt utilise le processeur.
4. Distinguer deux attentes : attendre un événement ne demande pas le processeur ; être prêt, si.
5. Dire ce que ce modèle ne montre pas : priorités, plusieurs processeurs, durée du changement. Le choix réel suit
   des règles qui ont changé avec les versions de Linux.
6. Schéma : deux lignes de temps, avec un mot pour chaque état et une description complète.

**Lecture à commenter.** « Chronologie inventée, un seul processeur. Elle illustre un ordre possible, pas une mesure. »

| Temps | `porte` | `ecran` | Processeur |
| --- | --- | --- | --- |
| 0 à 10 ms | En cours | Prêt | `porte` |
| 10 à 30 ms | En attente du détecteur | En cours | `ecran` |
| 30 à 40 ms | Prêt | En cours | `ecran` |
| 40 à 50 ms | En cours | Prêt | `porte` |
| 50 à 60 ms | En attente du détecteur | En cours | `ecran` |
| 60 à 70 ms | En attente du détecteur | En attente d'une commande | Inactif |

Consigne : « Regardez de 10 à 40 ms. Pendant combien de temps `porte` attend-il le détecteur ? Puis combien de temps
attend-il le processeur ? Enfin, pourquoi le processeur est-il inactif de 60 à 70 ms ? »
**Indice :** « Cherchez d'abord ce qui manque à `porte` : un événement, ou le processeur ? »
**Corrigé :** 20 ms pour le détecteur, puis 10 ms pour le processeur. À la fin, aucun processus n'est prêt.
**À retrouver :** les deux durées ; la différence entre « prêt » et « en attente » ; l'absence de processus prêt.
**Erreur probable :** répondre 30 ms pour le détecteur. Dès 30 ms, l'événement est arrivé : seul le processeur manque.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Associer trois situations aux états en cours, prêt, en attente | O1 | Utilise le processeur ; pourrait l'utiliser ; attend un événement. Erreur : prêt et en attente inversés |
| Sur une autre chronologie, où le processus n'est prêt qu'une fois, donner la durée de cette attente | O2 | Valeur lue dans la seule ligne « Prêt », en ms. Erreur : la durée « en attente » |
| Un processus attend une touche. Le processeur devient libre, mais aucune touche n'est appuyée. Que devient ce processus ? | O2 | Il reste en attente : il lui manque l'événement, pas le processeur |

**Résumé/suite.** Trois états, un choix du noyau, deux sortes d'attente ; 18 si publiée.

## 18 — À chaque processus sa mémoire

**O1.** Expliquer pourquoi la même adresse peut désigner deux contenus dans deux processus.
**O2.** Expliquer ce que partagent deux threads d'un même processus.
**Conseillé avant :** leçons 1 et 11. Rappeler RAM et processus. Définir adresse avec une image : le numéro d'une case.

**Déroulé à préparer.**
1. Situation : deux programmes affichent la même adresse, mais pas la même valeur. Est-ce une panne ?
2. Définir **adresse virtuelle**, celle que voit le programme, et **adresse physique**, une place dans la RAM.
3. Expliquer la **page** : un bloc de mémoire de taille fixe. Le noyau tient une table qui relie les pages d'un
   processus à la RAM ; un circuit du processeur, la MMU, l'emploie à chaque accès.
4. Définir **thread** : un fil d'exécution dans un processus. Les threads d'un processus voient la même mémoire.
5. Dire les limites : deux processus peuvent partager une zone s'ils le demandent. Certains petits systèmes Linux n'ont
   pas de MMU. Deux threads qui écrivent ensemble doivent se coordonner : ce sujet vient plus tard.
6. Schéma : les deux threads de A mènent à une seule table, B a la sienne ; une flèche part de chaque table vers sa page
   de RAM. Le tout est décrit en mots.
7. Relier à la leçon 17 : chaque processus n'y avait qu'un thread. C'est en fait un thread que l'ordonnanceur choisit.

**Lecture à commenter.** « Valeurs inventées. Pages de 4 096 octets. » Avant le tableau : « `0x` annonce un nombre
écrit en hexadécimal, une autre façon d'écrire les nombres. Ces adresses servent d'étiquettes : comparez-les, sans
calculer. »

| Qui lit l'adresse `0x00410000` ? | Page de RAM | Valeur lue |
| --- | --- | --- |
| Processus A, thread 1 | `0x81234000` | 23 |
| Processus A, thread 2 | `0x81234000` | 23 |
| Processus B | `0x85678000` | 99 |

Consigne : « Le thread 1 du processus A remplace 23 par 24, et cette écriture est terminée. Que lisent ensuite, à la
même adresse, le thread 2 de A et le processus B ? Expliquez avec la colonne du milieu. » **Indice :** « Deux lignes
mènent à la même page de RAM. Lesquelles ? » **Corrigé :** le thread 2 lit 24, B lit toujours 99. A et B ont chacun
leur table ; les deux threads de A partagent la même. **À retrouver :** les deux valeurs ; une table par processus ;
une mémoire commune aux threads. **Erreur probable :** répondre 24 partout. L'adresse virtuelle est la même, mais
elle mène à deux pages de RAM.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Choisir ce que prouve la même adresse affichée par deux processus ordinaires | O1 | Rien sur la RAM : chacun a sa table |
| Associer adresse virtuelle, adresse physique et table des pages à leur rôle | O1 | Vue du programme, place en RAM, lien entre les deux. Erreur : les deux adresses inversées |
| Deux threads partageaient une mesure. On les remplace par deux processus ordinaires, sans zone partagée. Le premier change sa mesure : pourquoi le second ne le voit-il pas ? | O2 | Les threads avaient la même mémoire ; chaque processus a la sienne |

**Résumé/suite.** Une table par processus, une mémoire commune à ses threads ; 19 si publiée.

## 19 — Quand le matériel demande l'attention

**O1.** Repérer la ligne d'un matériel dans un relevé de `/proc/interrupts`.
**O2.** Expliquer ce qu'est une interruption, et ce que prouve son compteur.
**Conseillé avant :** leçons 13 et 15. Rappeler `/proc` et pilote.

**Déroulé à préparer.**
1. Situation : l'application n'interroge pas le bouton d'arrêt en permanence. Comment le noyau sait-il qu'on a appuyé ?
2. Définir **interruption** : une demande d'attention envoyée au processeur par un matériel. Celui-ci suspend son
   travail, exécute le code prévu dans le noyau, puis reprend.
3. Comparer avec la **scrutation** : demander régulièrement « y a-t-il du nouveau ? ». Aucune des deux méthodes n'est
   toujours la meilleure.
4. Distinguer l'interruption du signal vu en leçon 11 : l'une va du matériel vers le noyau ; l'autre est destiné à un
   processus.
5. Lire un relevé : numéro, compteur de chaque processeur, contrôleur, puis nom donné par le pilote. Dire que la forme
   change selon l'appareil.
6. Figure 2 de `LAB-002-F03`, avec son paragraphe « Et l'interruption ? ».

**Exercice.** « Extrait inventé, un seul processeur. »

```text
           CPU0
 24:      15230   irq0    30 Level   minuterie
 31:        904   irq0    37 Level   port-serie
 47:        318   gpio0   17 Edge    bouton-arret
 48:          0   gpio0   18 Edge    detecteur-porte
```

Légende à afficher : « De gauche à droite : numéro de l'interruption, nombre reçu depuis le démarrage, contrôleur et
détails, nom. `CPU0` est le premier processeur. Le contrôleur est le circuit qui transmet ces demandes au
processeur. `Level` et `Edge` sont des détails : ils ne servent pas ici. » Ne pas numéroter les lignes à cocher :
ces numéros se confondraient avec 24 à 48. Trois critères :

| Question | Réponse | Erreur prévue |
| --- | --- | --- |
| Cochez la ligne du bouton d'arrêt. | Ligne 47 | Ligne 48 : « Même contrôleur, autre matériel. Lisez le dernier mot. » |
| Combien de ses interruptions ont été comptées ? | 318 | 47 : « C'est le numéro de l'interruption. » 17 : « C'est un numéro propre au contrôleur, pas un nombre d'interruptions. » |
| Que prouve le `0` du détecteur de porte ? | Aucune de ses interruptions n'a été comptée depuis le démarrage | « Il est en panne » : « Peut-être que la porte n'a pas bougé. Que faudrait-il essayer ? » |

**Indice :** « Lisez la ligne par la fin : le nom d'abord, puis le nombre de la colonne `CPU0`. »
**Corrigé :** lire la ligne en mots. 318 interruptions ne veulent pas dire 318 appuis : un seul
appui peut produire plusieurs contacts très rapides.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Associer interruption, scrutation et compteur à leur description | O2 | Le matériel prévient ; on demande régulièrement ; le nombre déjà reçu. Erreur : les deux méthodes inversées |
| Sur un autre extrait, donner le compteur d'un matériel nommé | O1 | Valeur de la colonne du processeur. Erreur : le numéro de l'interruption |
| Choisir ce que montre un compteur qui augmente entre deux relevés | O2 | Des interruptions arrivent ; cela ne prouve pas que l'application les traite bien |

**Résumé/suite.** Le matériel prévient, le noyau compte ; un compteur n'est pas un diagnostic ; 20 si publiée.
Cette leçon est conseillée avant la 31.

## 20 — Intégré au noyau ou en module ?

**O1.** Distinguer un pilote intégré, un module disponible et un module chargé.
**O2.** Expliquer pourquoi le noyau Linux est dit monolithique et modulaire.
**Conseillé avant :** leçon 15. Rappeler pilote et fichier.

**Déroulé à préparer.**
1. Situation : une caméra est branchée au boîtier, mais aucun programme ne peut s'en servir. Que vérifier d'abord ?
2. Définir **monolithique** : les parties du noyau tournent ensemble, dans le même espace. **Modulaire** : certaines
   s'ajoutent pendant que le système tourne, sous forme de **modules**. Un module chargé fait partie du noyau, avec les
   mêmes droits.
3. Montrer trois relevés et la question à laquelle chacun répond : liste des éléments intégrés, fichiers de modules,
   modules chargés. Dire que `lsmod` est la commande qui liste les modules chargés. Elle n'est pas dans le terminal
   du site : le relevé est fourni.
4. Dire que `.ko` est la fin du nom d'un fichier de module. Expliquer un piège : la liste des éléments intégrés
   écrit aussi des noms en `.ko`, alors qu'aucun fichier de ce nom n'est à charger. Cette liste ne contient pas tout
   le code intégré : une partie qui ne peut pas être un module peut y manquer.
5. Dire la phrase prévue par `LAB-002-F03` : « Un pilote ne sert que s'il est présent dans le noyau : intégré, ou chargé
   comme module. Sinon, le matériel est là, mais Linux ne sait pas s'en servir. »
6. Schéma : trois boîtes, « Dans le noyau dès le départ », « Fichier présent », « Ajouté au noyau », avec leur
   description.

**Exercice.** « Extraits inventés du même boîtier, au même moment. »

```text
Elements integres (modules.builtin)
  kernel/drivers/demo/demo_serie.ko

Fichiers de modules presents
  kernel/drivers/demo/demo_radio.ko
  kernel/drivers/demo/demo_son.ko

Modules charges (lsmod)
  Module          Size  Used by
  demo_radio     20480  0
```

Consigne : « Quel est l'état de chaque pilote ? » Un critère : les quatre paires.

| Pilote | Réponse | Preuve |
| --- | --- | --- |
| `demo_serie` | Intégré au noyau | Première liste |
| `demo_radio` | Module chargé | Troisième liste |
| `demo_son` | Module disponible, pas chargé | Deuxième liste seulement |
| `demo_camera` | Absent des trois listes | Aucune ligne |

**Erreurs prévues.** `demo_serie` absent, ou `demo_son` chargé. Le site dit le nombre de paires à revoir, sans les
nommer, puis : « Chaque liste répond à une seule question : intégré, fichier présent ou chargé ? » **Indice :**
« Pour chaque nom, lisez les trois listes avant de choisir. » **Corrigé :** donner la preuve de chaque réponse.
`Used by 0` ne veut pas dire que le module ne sert à rien : aucun autre module ne dépend de lui et son compteur
d'emploi est à zéro à ce moment.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Associer trois constats à intégré, disponible ou chargé | O1 | Nom dans la liste des éléments intégrés ; fichier présent, nom absent de `lsmod` ; nom présent dans `lsmod`. Erreur : disponible et chargé inversés |
| Choisir ce que prouve un nom absent de `lsmod` | O1 | Il n'est pas chargé comme module ; il peut être intégré |
| Linux accepte des modules. Choisir pourquoi son noyau est quand même dit monolithique | O2 | Un module chargé rejoint le noyau, dans le même espace et avec les mêmes droits |

**Résumé/suite.** Intégré, disponible, chargé : trois questions, trois listes ; 21 si publiée.

## 21 — Lire une configuration du noyau

**O1.** Trouver une option dans un `.config` et dire si elle est intégrée, en module ou absente.
**O2.** Relier une option à sa déclaration Kconfig.
**Conseillé avant :** leçons 9 et 20. Rappeler `grep -F` et module.

**Déroulé à préparer.**
1. Situation : avant de chercher une panne, vérifier que le noyau du boîtier a été préparé avec le bon pilote.
2. Présenter `.config` : les choix faits **avant** de fabriquer le noyau. Lire `=y` (intégré), `=m` (module) et `#
   CONFIG_… is not set` (absent). Une option sans aucune ligne est absente aussi : en général, une autre option dont
   elle a besoin n'est pas choisie.
3. Dire ce que ce fichier ne prouve pas : que ce noyau est celui qui tourne, ni que le module est chargé.
4. Présenter Kconfig : le texte qui déclare les options. Lire `config`, `bool` (deux choix : intégrée ou absente),
   `tristate` (trois choix : intégrée, en module ou absente) et `depends on`. Préciser que Kconfig écrit le nom sans
   `CONFIG_`.
5. Présenter Kbuild, les règles qui servent à fabriquer le noyau. Montrer, sans l'évaluer, une ligne écrite pour le
   cours : `obj-$(CONFIG_BOITIER_JOURNAL) += journal.o`. Avec `m`, elle devient `obj-m` : le fichier sera un module.
6. Rappeler que `ls` masque `.config`, et que `grep -F` trouve aussi les noms plus longs.

**Exercice, terminal simulé.** Départ : utilisateur `eleve`, dans `/projet`, avec deux fichiers inventés à lire. `/`
est à `root:root`, droits `755` ; `/projet` à `eleve:eleve`, `755` ; les deux fichiers à `eleve:eleve`, `644`. Les
fiches du terminal citent `CONFIG_I2C` comme exemple. Ici, des noms inventés évitent de faire croire à un vrai
noyau. La page dit : « Configuration d'un autre boîtier que celui de la leçon 20. » Consigne : « Le répertoire
`/projet` contient deux fichiers, `.config` et `Kconfig`. Lisez-les, puis répondez aux trois questions. `ls`
n'affiche pas `.config`, mais `cat` et `grep -F` peuvent le lire. »

`.config` :

```text
CONFIG_BOITIER_STOCKAGE=y
CONFIG_BOITIER_JOURNAL=m
# CONFIG_BOITIER_RADIO is not set
CONFIG_BOITIER_RADIOMETRE=y
```

`Kconfig` :

```text
config BOITIER_STOCKAGE
	bool "Stockage du boitier"

config BOITIER_JOURNAL
	tristate "Journal sur le stockage"
	depends on BOITIER_STOCKAGE

config BOITIER_RADIO
	tristate "Liaison radio"

config BOITIER_RADIOMETRE
	bool "Mesure du rayonnement"
```

| Question, sous le terminal | Réponse | Erreur prévue |
| --- | --- | --- |
| État de `CONFIG_BOITIER_JOURNAL` | En module | Intégrée : « Quelle lettre suit le signe `=` ? » |
| État de `CONFIG_BOITIER_RADIO` | Absente | Intégrée : « Une option au nom plus long est intégrée. Comparez le nom entier. » |
| De quelle option dépend le journal ? | `BOITIER_STOCKAGE` ou `CONFIG_BOITIER_STOCKAGE` | `BOITIER_JOURNAL` ou `CONFIG_BOITIER_JOURNAL` : « C'est l'option elle-même. Lisez la ligne `depends on`. » |

**Indices :** « Cherchez le nom entier de l'option dans `.config`. » Puis : « `Kconfig` déclare les options.
La ligne utile commence par `depends on`. »
**Corrigé :** `grep -F CONFIG_BOITIER_JOURNAL .config`, `grep -F CONFIG_BOITIER_RADIO .config`, puis `cat Kconfig`.
Expliquer les deux lignes que rend la deuxième commande. Autre démarche juste, à essayer aussi : `cat .config`.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Associer `=y`, `=m` et `is not set` à leur sens | O1 | Intégrée, en module, absente. Erreur : `=y` et `=m` inversés |
| Choisir ce que prouve `=m` dans un `.config` | O1 | Un choix fait avant la fabrication ; le chargement reste à vérifier |
| Choisir l'effet de `depends on`, quand l'option citée est absente | O2 | L'option qui en dépend ne peut pas être choisie. Ne pas proposer « elle reste absente » : c'est vrai aussi |

**Résumé/suite.** Une option, un état, une déclaration. Retour au plan ; 22 si publiée.

## Sources

Pages ouvertes par un outil le **31 décembre 2026**, puis comparées aux affirmations de ces plans. Une personne doit
encore les ouvrir avant publication.

| Source | Ce qu'elle appuie | Leçon |
| --- | --- | --- |
| [Introduction aux appels système](https://man7.org/linux/man-pages/man2/intro.2.html) et [`read`](https://man7.org/linux/man-pages/man2/read.2.html) | Fonction de la bibliothèque C ; nombre rendu, `0` et `-1` | 16 |
| [Ordonnanceur EEVDF, Linux 6.12](https://docs.kernel.org/6.12/scheduler/sched-eevdf.html) | Les règles du choix ont changé avec les versions | 17 |
| [Mémoire virtuelle, Linux 6.12](https://docs.kernel.org/6.12/admin-guide/mm/concepts.html) | Adresses virtuelles et physiques, pages, tables | 18 |
| [`pthreads`](https://man7.org/linux/man-pages/man7/pthreads.7.html) | Mémoire commune aux threads d'un processus | 18 |
| [`/proc/interrupts`](https://man7.org/linux/man-pages/man5/proc_interrupts.5.html) et [`/proc`, Linux 6.12](https://docs.kernel.org/6.12/filesystems/proc.html) | Compteur par processeur et par matériel | 19 |
| [Kbuild, Linux 6.12](https://docs.kernel.org/6.12/kbuild/kbuild.html) et [`lsmod`](https://man7.org/linux/man-pages/man8/lsmod.8.html) | Liste des éléments intégrés ; modules chargés | 20 |
| [Langage Kconfig](https://docs.kernel.org/6.12/kbuild/kconfig-language.html) et [Makefiles du noyau](https://docs.kernel.org/6.12/kbuild/makefiles.html), Linux 6.12 | `bool`, `tristate`, `depends on`, `obj-m` | 21 |

Toutes relèvent de ressources déjà prévues par `EDU-001-F03`. Les relevés, les options et les schémas sont originaux ;
aucun extrait de manuel n'est repris. **Encore à trouver :** une source précise pour les niveaux de droits du
processeur (leçon 15) et pour le mot « monolithique » (leçon 20).

## Traçabilité et preuves futures

`EDU-002-F01` → `EDU-002-US01`. Ces preuves sont proposées ; aucune n'est exécutée sur un cours, un terminal ou une
personne.

| Preuve | État initial → action → résultat attendu | Référence |
| --- | --- | --- |
| P01, périmètre | Sept plans → comparer types et chapitres à DEC-006 → cinq activités vérifiées et deux Lectures, mêmes chapitres N2 | TEST-EDU-001-07 |
| P02, objectifs | O1 et O2 de chaque plan → suivre l'exercice et le quiz → chaque objectif a au moins une question | TEST-EDU-002-06 |
| P03, exemples protégés | Exercices 15, 16, 19 et 20 → comparer aux figures → aucun exemple repris | TEST-LAB-002-34 |
| P04, critères | Corrigé puis chaque erreur prévue → rejouer → réussite, puis le message prévu | TEST-LAB-001-39, TEST-EDU-002-18 |
| P05, commandes | Leçon 21 → jouer le corrigé dans le terminal → aucune commande hors des dix prévues | TEST-LAB-001-15 |
| P06, limites | Relevés et quiz → chercher un diagnostic déduit d'un seul compteur ou fichier → aucun | TEST-LAB-002-32 |
| P07, accès | Clavier, lecteur d'écran, 360 px, texte agrandi → ordre, lignes et relevés utilisables, page non élargie | TEST-EDU-002-02 |

## Décisions, relectures et passation

**Déjà fixé :** sujets, types et critères des sept leçons (DEC-006) ; place des figures (`LAB-002-F03`).
**Hypothèses :** durées, exemples et ordre des explications, à ajuster après un essai.
**Reporté :** caches, signaux en détail, synchronisation, compilation et chargement du noyau.

**Relectures :** quatre lectures croisées du 31 décembre 2026, en lecture seule.

| Profil | Constats et traitement |
| --- | --- |
| `ela-noyau` | **Bloquant :** chronologie de la leçon 17 impossible, un processus se mettait en attente sans avoir tourné. Ligne ajoutée, avec huit précisions techniques. |
| `ela-pedagogie` | **Bloquant :** messages des leçons 15 et 20 qui désignaient la paire fausse. Remplacés. Mots expliqués avant leur emploi, consignes coupées en phrases courtes. |
| `ela-exercices` | Même bloquant. Relevé de la leçon 19 impossible à écrire dans le format : corrigé dans [Les contenus](../05_DATA_MODEL/contenus.md). Départ et consigne de la leçon 21 complétés. |
| `ela-quiz` | Même bloquant. Trois questions reprenaient l'exercice et une avait deux réponses défendables : remplacées. Erreurs prévues ajoutées, second objectif de la leçon 19 élargi. |

**Contre-relectures :** `ela-noyau`, `ela-pedagogie`, `ela-quiz` et `ela-exercices`. La première correction de la
leçon 15 aidait encore trop : le message est maintenant une question générale. Les mots « contrôleur », `lsmod`,
`bool` et `tristate` sont expliqués. Aucun point bloquant ne reste.

Ces avis ne valident ni les durées, ni les cours à écrire. Aucun ne vaut validation humaine.

**Suite documentaire :** [plans du module Démarrage](plans-demarrage.md), leçons 22 à 27.
