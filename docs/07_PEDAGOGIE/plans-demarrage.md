# EDU-002-F01 — Plans du module Démarrage

Phase documentaire 7 · **Plans proposés, pas six cours prêts à publier**.
[Référentiel](referentiel-mvp.md) · [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Couverture DEC-006](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-couverture-mvp.md) ·
[Figure du démarrage](../02_FUNCTIONAL_SPECIFICATIONS/LAB-002-demarrage.md) ·
[Format des contenus](../05_DATA_MODEL/contenus.md)

**À qui sert ce document ?** À l'auteur des leçons 22 à 27. Il dit quoi expliquer, quoi faire faire et quelles erreurs
prévoir. **Acteur final :** un débutant qui sait ce que sont un noyau, un pilote et un processus.
**But du module.** Savoir qui s'exécute à chaque moment du démarrage, et lire un journal sans conclure trop vite.
L'élève ne démarre aucune carte.
**Déclencheur.** Préparer les six leçons, sous `EDU-002-F01` / `EDU-002-US01`.

Les repères 22 à 27 et O1/O2 sont locaux à ce plan. Les questions de quiz sont des intentions : avant publication,
rédiger chaque énoncé, ses choix et une phrase par mauvais choix, puis les faire relire. Une question qui demande une
association a aussi au moins une erreur prévue (DEC-012) ; elle est notée « Erreur » dans les tableaux.
**Avant d'écrire ces cours :** faire essayer la leçon témoin par un débutant et la faire relire par une personne qui
connaît Linux.

## Cadre commun

| Repère | Type accepté | Chapitres du programme | Durée proposée |
| --- | --- | --- | --- |
| 22 | Exercice | N3.1, N3.2, N3.3 | 15 min |
| 23 | Lecture | N3.4, N3.5, N3.6 | 15 min |
| 24 | Exercice | N2.24, N3.7, N3.8 | 20 min |
| 25 | Exercice | N3.9, N3.10 | 15 min |
| 26 | Lecture | N3.11, N3.12, N3.13, N3.14 | 20 min |
| 27 | Exercice | N3.15 | 20 min |

Total proposé : **105 minutes**, dans la fourchette 90–120 du référentiel. Aucune durée n'est mesurée.

- **Ordre affiché :** cours, exercice, quiz, résumé, sources, suite (DEC-057).
- **Quiz :** trois questions, qui couvrent O1 et O2. Les trois réponses doivent être justes.
- **Leçons 23 et 26 :** l'élève compare lui-même sa réponse au corrigé. Seul le quiz termine la leçon.
- **Prérequis :** conseillés, jamais bloquants. Chaque leçon rappelle ce qui lui manque.
- **Une seule carte d'exemple,** celle de `LAB-002-F01` : processeur ARM 32 bits, SPL, U-Boot 2024.10, Linux 6.12. Dire
  dans chaque leçon : « D'autres cartes démarrent autrement. »
- **Exercices protégés :** la leçon 22 ne reprend pas les six titres de la figure ; l'extrait de la leçon 27 ne s'arrête
  pas à `Starting kernel ...` (`LAB-002-F01`).
- **Associations :** les choix ne s'affichent pas dans l'ordre des réponses.
- **Accès :** listes et boutons nommés, sans glisser-déposer obligatoire ; extraits longs dans un cadre qui défile ;
  page lisible à 360 px, avec un texte agrandi et au clavier.
- Panne, corrigé, rechargement et sauvegarde refusée suivent `EDU-002`. Une panne n'est jamais une mauvaise réponse.

**Le même fil que le module précédent :** le boîtier qui surveille la porte d'un local technique. Exemple inventé.

## 22 — De la mise sous tension au noyau

**O1.** Remettre dans l'ordre les événements du démarrage de la carte d'exemple.
**O2.** Distinguer un programme copié en mémoire d'un programme qui s'exécute.
**Conseillé avant :** leçons 1 et 3. Rappeler processeur, RAM, stockage et noyau.

**Déroulé à préparer.**
1. Partir d'une question : quand on met le boîtier sous tension, Linux est encore un fichier dans le stockage. Qui va le
   chercher ?
2. Définir **Boot ROM** : un petit programme gravé dans la puce par son fabricant. C'est le premier à s'exécuter.
3. Définir **bootloader** : un programme qui prépare la carte, copie le noyau en RAM et le lance. Ici, c'est U-Boot.
4. Dire que la **RAM externe**, la grande mémoire de la carte, n'est pas utilisable dès la mise sous tension. Le
   **SPL**, un petit programme lancé avant U-Boot complet, la prépare. La leçon 23 explique pourquoi.
5. Montrer la différence entre **charger**, copier en RAM, et **lancer**, faire exécuter par le processeur.
6. Figure de `LAB-002-F01`, avec ses six cartes et sa description complète.

**Exercice.** Départ : six événements, affichés dans l'ordre **4, 1, 6, 3, 2, 5** ; la page ne montre pas ces numéros.
Consigne : « La Boot ROM a déjà lancé le SPL. Que se passe-t-il ensuite sur cette carte ? Remettez les événements dans
l'ordre. »

| Ordre juste | Événement |
| --- | --- |
| 1 | La RAM externe devient utilisable. |
| 2 | U-Boot complet commence à s'exécuter dans la RAM externe. |
| 3 | L'image du noyau est en RAM, mais U-Boot s'exécute encore. |
| 4 | Le noyau commence à s'exécuter. |
| 5 | Le noyau peut lire les fichiers du système racine. |
| 6 | Le premier programme ordinaire démarre, avec le PID 1. |

Avant la liste, définir **système racine** : l'ensemble des fichiers dont le système a besoin, à partir de `/`. Dire
aussi : « Le PID est le numéro d'un processus. Sur cette carte, le noyau accède directement au système racine, sans
étape intermédiaire. » Un critère : l'ordre complet. Dans cet exemple, chaque événement a besoin du précédent.
**Erreurs prévues.** Événement 4 avant 3 : « Le processeur peut-il exécuter un noyau qui n'est pas encore en RAM ? »
Événement 2 avant 1 : « Où U-Boot complet va-t-il s'exécuter ? » Événement 6 avant 5 : « Où se trouve le fichier de
ce premier programme ? » **Indice :** « Pour chaque événement, demandez-vous ce qui doit déjà être prêt. »
**Corrigé :** raconter la suite avec le programme qui s'exécute à chaque moment. Dire que l'ordre vaut pour cette
carte, sans initramfs ; la leçon 26 montre l'autre cas.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Associer Boot ROM, bootloader et noyau à leur rôle | O1 | Premier programme, gravé dans la puce ; copie le noyau et le lance ; gère ensuite le matériel et les processus. Erreur : Boot ROM et bootloader inversés |
| Le SPL vient de copier U-Boot complet en RAM. Il ne lui a pas encore passé la main. Quel programme s'exécute ? | O2 | Le SPL ; U-Boot est copié, pas lancé |
| Sur cette carte, le SPL n'arrive pas à préparer la RAM externe. Parmi ces étapes, laquelle est bloquée en premier ? | O1 | U-Boot complet commence à s'exécuter ; les étapes suivantes ont besoin de lui. Ne proposer ni « La RAM externe devient utilisable », ni la copie d'U-Boot : les deux se défendent |

**Résumé/suite.** Une chaîne de programmes, chacun prépare le suivant ; chargé ne veut pas dire lancé ; 23 si publiée.

## 23 — Pourquoi un SPL avant U-Boot sur certaines cartes ?

**O1.** Expliquer pourquoi U-Boot complet attend que la RAM externe soit prête.
**O2.** Dire ce que fait le SPL, et pourquoi il n'est pas présent partout.
**Conseillé avant :** leçon 22. Rappeler Boot ROM, U-Boot et charger. Rappeler qu'un kio vaut 1 024 octets et un Mio,
1 024 kio.

**Déroulé à préparer.**
1. Situation : la carte a 512 Mio de RAM, mais au tout début, aucun programme ne peut s'en servir. Pourquoi ?
2. Distinguer la **mémoire interne**, petite, dans la puce et utilisable tout de suite, et la **RAM externe**, une autre
   puce qu'il faut d'abord régler.
3. Expliquer ce réglage simplement : un programme écrit dans le circuit qui commande la RAM les valeurs qui
   conviennent à cette carte. Avant ce réglage, la RAM externe ne garde pas les données de façon fiable.
4. Présenter le SPL : assez petit pour la mémoire interne, il règle la RAM externe, y copie U-Boot complet et le lance.
5. Dire la limite : si U-Boot complet tient dans la mémoire disponible, ou si un autre programme a déjà réglé la RAM, le
   SPL n'est pas nécessaire. Certaines cartes ont même un étage de plus.
6. Schéma : deux mémoires côte à côte, avant et après le SPL, avec le contenu de chacune et une description en mots.

**Lecture à commenter.** « Fiche inventée. Tailles choisies pour l'exemple. »

| Élément | Taille | État à la mise sous tension |
| --- | --- | --- |
| Mémoire interne | 128 kio | Utilisable |
| RAM externe | 512 Mio | Pas encore réglée |
| Fichier du SPL | 90 kio | Dans le stockage |
| Fichier d'U-Boot complet | 620 kio | Dans le stockage |

La fiche ajoute : « La Boot ROM de cette carte ne sait pas régler la RAM externe. » Consigne : « Pourquoi la Boot
ROM ne lance-t-elle pas U-Boot complet directement ? Que change le SPL ? Répondez avec les tailles et la colonne de
droite. » **Indice :** « Pour chaque mémoire, posez deux questions : est-elle assez grande ? Est-elle prête ? »
**Corrigé :** U-Boot complet, 620 kio, ne tient pas dans les 128 kio de mémoire interne. La RAM externe est assez
grande, mais elle n'est pas prête. Le SPL, 90 kio, tient en mémoire interne ; il règle la RAM externe, y copie
U-Boot, puis le lance. **À retrouver :** U-Boot trop grand pour la mémoire interne ; RAM externe pas prête ; le SPL
la règle avant de charger la suite. **Erreur probable :** répondre que la RAM externe est trop petite. Elle est bien
assez grande : elle n'est pas encore réglée.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| On copie U-Boot complet dans la RAM externe avant de l'avoir réglée. Pourquoi cela ne peut-il pas marcher ? | O1 | La RAM pas encore réglée ne garde pas les données de façon fiable, même si elle est assez grande |
| Choisir pourquoi le SPL doit rester petit | O2 | Il s'exécute dans la mémoire interne, avant que la RAM externe soit prête |
| Sur une autre carte, la mémoire interne fait 1 Mio et U-Boot complet 620 kio. La Boot ROM sait l'y copier. Le SPL est-il obligatoire ? | O2 | Non : U-Boot complet tient dans la mémoire interne |

**Résumé/suite.** Petite mémoire d'abord, grande mémoire ensuite ; un SPL seulement si la carte en a besoin ; 24 si
publiée.

## 24 — Charger le noyau et le Device Tree

**O1.** Dire à quoi sert chaque élément préparé pour le noyau.
**O2.** Repérer, dans un extrait, le moment où le noyau est lancé.
**Conseillé avant :** leçon 22. Rappeler charger, lancer et pilote. Dire que `0x…` désigne ici une place en mémoire, à
comparer sans calculer.

**Déroulé à préparer.**
1. Situation : la même image du noyau peut servir à plusieurs cartes. Comment sait-elle quel matériel elle trouve ici ?
2. Présenter quatre éléments, une phrase chacun : l'**image du noyau**, un programme ; le **Device Tree**, une
   description du matériel, dont le fichier compilé est un **DTB** ; la **ligne de commande**, un texte de
   réglages ; l'**initramfs**, une **archive**, c'est-à-dire un seul fichier qui en contient plusieurs. Elle est
   **facultative**. Annoncer les leçons 25, 26 et 28.
3. Séparer programme et données : seul le noyau est lancé. Le DTB est lu, jamais exécuté.
4. Présenter **variable** d'U-Boot : un nom et sa valeur. `bootargs` contient la ligne de commande.
5. Lire `load`, qui copie un fichier en RAM, et `bootz`, qui lance le noyau. `bootz` reçoit trois places : le noyau,
   l'initramfs, le DTB. Un tiret `-` à la deuxième place veut dire « pas d'archive ». D'autres cartes emploient une
   autre commande, comme `booti`, avec les mêmes trois places.
6. Schéma : la RAM avec ses blocs, et une flèche « U-Boot lance » vers le seul noyau, avec une description en mots.

**Exercice.** « Extrait inventé. Le site ne l'exécute pas. »

```text
setenv bootargs console=ttyS0,115200 root=/dev/mmcblk0p2 rootwait
load mmc 0:1 0x82000000 zImage
load mmc 0:1 0x88000000 boitier.dtb
bootz 0x82000000 - 0x88000000
```

Légende à afficher : « `setenv` donne une valeur à une variable. `mmc 0:1` désigne la première partition,
c'est-à-dire la première partie du stockage. `zImage` est l'image du noyau. Le détail de `bootargs` vient en leçon
25. » Consigne : « Lisez ces quatre lignes, puis répondez aux trois questions. » Trois critères :

| Question | Réponse | Erreur prévue |
| --- | --- | --- |
| Associez `zImage`, `boitier.dtb` et la valeur de `bootargs` à leur rôle. Choix : réglages en texte, archive de fichiers, programme à lancer, description du matériel. | Programme ; description ; réglages | `boitier.dtb` pris pour le programme : nombre de paires à revoir, puis « Un seul de ces éléments est exécuté. Les autres sont lus. » |
| Cochez la ligne qui lance le noyau. | La ligne `bootz` | La ligne `zImage` : « Cette ligne copie un fichier en RAM. Est-il déjà exécuté ? » |
| Cette commande `bootz` reçoit-elle un initramfs ? Choix : oui, non. | Non | Oui : « Relisez les trois places après `bootz`. » |

**Indice :** « Pour chaque ligne, dites si elle règle, copie ou lance. » **Corrigé :** lire les quatre lignes en
mots. Le tiret, à la deuxième place, dit qu'aucune archive n'est donnée. U-Boot écrit la valeur de `bootargs` dans
le DTB en RAM avant de lancer le noyau. Préciser qu'un initramfs peut aussi être intégré à l'image du noyau :
l'extrait dit seulement qu'aucun n'est fourni à part.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| On garde la même image du noyau sur une autre carte compatible. Quel élément lui décrit le nouveau matériel ? | O1 | Le DTB ; la ligne de commande ne donne que des réglages |
| Sur la carte d'exemple, les pilotes du stockage sont intégrés au noyau. Lequel n'est pas nécessaire : l'image du noyau, le DTB ou l'initramfs ? | O1 | L'initramfs. Ne pas proposer la ligne de commande : elle peut aussi manquer sur certaines cartes |
| Sur une autre carte, l'extrait contient deux lignes `load`, puis une ligne `booti`. Laquelle lance le noyau ? | O2 | La ligne `booti` ; les deux autres copient un fichier en RAM |

**Résumé/suite.** Un programme, une description, un texte de réglages, parfois une archive ; 25 si publiée.

## 25 — Lire la ligne de commande du noyau

**O1.** Repérer `console=` et `root=` et dire l'effet de chacun. **O2.** Prévoir ce qui change quand l'une de ces
valeurs est fausse. **Conseillé avant :** leçons 13 et 24. Rappeler `/dev`. Définir partition : une partie d'un
stockage. Définir port série : une liaison simple, souvent employée pour lire les messages d'une carte.

**Déroulé à préparer.**
1. Situation : le boîtier démarre, mais l'écran de l'ordinateur branché dessus reste vide. Est-il vraiment en panne ?
2. Définir la ligne de commande : un texte que le bootloader transmet au noyau, avec des réglages séparés par des
   espaces. Ce n'est pas une commande à taper dans un shell.
3. Lire `console=ttyS0,115200` : le noyau envoie ses messages sur le port série `ttyS0`, à la vitesse 115 200. Il peut y
   avoir plusieurs `console=`.
4. Lire `root=/dev/mmcblk0p2` : le système racine est sur la partition 2 du stockage `mmcblk0`. Rappeler que le
   **système racine** est l'ensemble des fichiers à partir de `/`.
5. Montrer sans les évaluer `rootwait`, qui fait attendre l'arrivée de ce stockage, et `init=`, qui choisit le premier
   programme quand il n'y a pas d'initramfs. Dire que les noms des ports et des stockages dépendent de la carte.
6. Comparer deux erreurs. `console=` faux : le noyau peut fonctionner sans message visible à l'endroit attendu. `root=`
   faux : le noyau démarre, mais ne trouve pas le système racine prévu.
7. Schéma : la ligne découpée en réglages, avec une étiquette sous chacun, et la même chose en mots.

**Exercice.** « Ligne inventée. » Consigne : « Lisez cette ligne de commande du noyau, puis répondez aux deux
questions. »

```text
console=ttyS1,115200 root=/dev/mmcblk1p3 rootwait
```

| Question | Réponse | Erreur prévue |
| --- | --- | --- |
| Associez `console=` et `root=` à leur effet. Choix : où se trouve le système racine ; quel programme lancer en premier ; où vont les messages du noyau. | Messages ; système racine | Les deux inversés : nombre de paires à revoir, puis « Relisez la valeur écrite après chaque signe `=`. De quel matériel s'agit-il ? » |
| Sur quelle partition se trouve le système racine ? Écrivez son nom comme dans la ligne. (texte) | `/dev/mmcblk1p3` ou `mmcblk1p3` | `ttyS1` ou `/dev/ttyS1` : « C'est un port série. Quel réglage désigne le système racine ? » `/dev/mmcblk1` ou `mmcblk1` : « C'est le stockage entier. Quelle partie de ce stockage ? » |

**Indice :** « Découpez la ligne aux espaces, puis chaque réglage au signe `=`. »
**Corrigé :** lire la ligne en mots. Dire que `115200` est la vitesse du port, pas une adresse.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Choisir, parmi trois lignes, celle qui envoie les messages sur `ttyS2` et prend la partition 1 de `mmcblk0` | O1 | Les deux valeurs doivent convenir |
| Le câble est sur `ttyS0`, mais la ligne contient seulement `console=ttyS1,115200`. Aucun message du noyau n'apparaît. Que conclure ? | O2 | Les messages partent peut-être ailleurs ; cela ne prouve pas que le noyau est arrêté. Ne pas proposer « le câble est en panne » : ce serait défendable |
| Le câble est sur le bon port et `console=` est juste. Seul `root=` est faux. Que voit-on sur le port série ? | O2 | Des messages du noyau : `root=` ne change pas l'endroit où ils sont envoyés. Ne proposer ni « ils s'arrêtent sur une erreur », ni « le noyau attend » : les deux arrivent, selon les réglages |

**Résumé/suite.** Un texte de réglages, transmis avant le lancement ; un écran vide n'est pas une preuve ; 26 si
publiée. Cette leçon est conseillée avant le projet Device Tree.

## 26 — Du noyau à la première application

**O1.** Distinguer initramfs, système racine et init.
**O2.** Expliquer ce que change la présence d'un initramfs.
**Conseillé avant :** leçons 11, 20, 24 et 25. Rappeler PID, module et système racine.

**Déroulé à préparer.**
1. Situation : le noyau s'exécute, mais l'application de la porte n'est pas encore lancée. Que manque-t-il ?
2. Définir **monter** : rendre les fichiers d'un stockage accessibles à partir d'un répertoire. Un système racine est
   monté, il n'est pas exécuté.
3. Définir **init** : le programme de PID 1 qui lance les services, qui lancent l'application. Sans initramfs, le
   noyau le lance directement. Avec un initramfs, `/init` passe d'abord, puis lui laisse la place. Plusieurs
   programmes peuvent jouer ce rôle : systemd ou l'init de BusyBox, par exemple.
4. Chemin simple : le noyau sait déjà lire le stockage, il monte le système racine et lance `/sbin/init`.
5. Autre chemin : le noyau trouve un initramfs et place ses fichiers en RAM. S'ils contiennent un programme `/init`
   utilisable, il le lance avec le PID 1. Ce programme prépare l'accès au stockage, par exemple en chargeant un
   module, puis passe au système racine. « `/init` et `/sbin/init` sont deux fichiers différents, malgré leurs noms
   proches. Le premier prépare, le second lance les services. »
6. Dire que `/init` est alors **remplacé** par `/sbin/init` dans le même processus : le PID reste 1.
7. Écarter un mot : l'**initrd** est un procédé plus ancien. Des outils emploient encore ce nom pour un initramfs.
8. Dire la limite : un système peut aussi rester sur ses fichiers en RAM, sans passer au stockage.

**Lecture à commenter.** « Deux démarrages inventés du même boîtier, après le lancement du noyau. Dans A, le pilote du
stockage est intégré au noyau. Dans B, c'est un module, rangé dans l'initramfs. »

| Moment | Démarrage A | Démarrage B |
| --- | --- | --- |
| 1 | Le noyau monte `/dev/mmcblk0p2`. | Le noyau place les fichiers de l'initramfs en RAM. |
| 2 | Le noyau lance `/sbin/init`, PID 1. | Le noyau lance `/init`, PID 1. |
| 3 | Init lance les services. | `/init` charge le module du stockage, puis monte `/dev/mmcblk0p2`. |
| 4 | L'application démarre. | `/init` est remplacé par `/sbin/init`, PID 1. |
| 5 | | Init lance les services, puis l'application démarre. |

Consigne : « Dans le démarrage B, d'où vient le programme `/init` ? Et d'où vient `/sbin/init` ? Pourquoi le
stockage n'est-il pas monté dès le moment 1 ? Combien de processus ont le PID 1 au moment 4 ? » **Indice :**
« Cherchez ce que `/init` charge avant de monter le stockage. » **Corrigé :** `/init` vient de l'initramfs, déjà en
RAM ; `/sbin/init` vient du système racine, monté au moment 3. Le module du stockage n'est pas encore chargé : le
noyau ne peut pas lire ce stockage. Comme l'initramfs contient `/init`, le noyau lance ce programme et lui laisse
préparer la suite. Un seul processus a le PID 1 : il change de programme, pas de numéro. **À retrouver :** l'origine
de chacun des deux programmes ; le module manquant ; un seul PID 1. **Erreur probable :** compter deux processus de
PID 1. Le tableau montre deux programmes l'un après l'autre, dans le même processus.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Associer initramfs, système racine et init à leur description | O1 | Archive de fichiers placée en RAM ; ensemble des fichiers à partir de `/` ; programme de PID 1 qui lance les services. Erreur : initramfs et init inversés |
| Dans le démarrage B, on intègre au noyau tout ce qu'il faut pour lire le stockage. L'initramfs est-il encore nécessaire pour cela ? | O2 | Non : le noyau peut lire ce stockage lui-même, comme dans le démarrage A |
| Un système n'a pas systemd. Peut-il quand même avoir un init ? | O1 | Oui : init est un rôle, tenu par plusieurs programmes |

**Résumé/suite.** Des fichiers à monter, un programme à lancer, parfois une archive pour préparer le passage ; 27 si
publiée.

## 27 — Le système ne démarre plus

**O1.** Nommer la dernière étape prouvée par un journal.
**O2.** Choisir la vérification suivante sans deviner la cause.
**Conseillé avant :** leçons 14, 25 et 26. Rappeler journal, `root=` et init.

**Déroulé à préparer.**
1. Situation : le boîtier ne répond plus. Le technicien lit les messages du port série avant de toucher au matériel.
2. Donner la méthode : lire dans l'ordre ; noter le dernier message ; dire quel programme l'a écrit ; dire ce qu'il
   prouve ; choisir **une** vérification.
3. Reconnaître l'auteur : dans ce cours, les lignes du noyau commencent par un temps entre crochets. Ajouter :
   « En leçon 14, le nombre entre crochets était un PID. Ici, c'est un temps en secondes, compté par le noyau. »
4. Exemple commenté : `Run /sbin/init as init process` vient du noyau, juste avant qu'il essaie de lancer ce
   programme. Ce message seul ne prouve ni qu'init a démarré, ni que l'application fonctionne.
5. Dire les limites : un message peut partir vers une autre console ; un silence n'indique pas sa cause ; la
   dernière ligne affichée n'est pas toujours la dernière action. Si rien ne s'affiche, pas même U-Boot, commencer
   par ce qui vient avant tout message : l'alimentation, le câble et le réglage du port série.
6. Schéma : cinq étapes en ligne, avec un message d'exemple sous chacune et une description en mots.

**Exercice.** « Journal inventé et raccourci. »

```text
U-Boot 2024.10
Starting kernel ...

[    0.000000] Linux version 6.12.0
[    0.000000] Kernel command line: console=ttyS0,115200 root=/dev/mmcblk0p3 rootwait
[    1.204000] mmcblk0: mmc0:0001 DEMO01 3.64 GiB
[    1.209000]  mmcblk0: p1 p2
[    1.215000] Waiting for root device /dev/mmcblk0p3...
```

Légende à afficher : « Aucune ligne n'est venue ensuite. `p1 p2` est la liste des partitions vues sur le stockage.
`3.64 GiB` est sa taille ; elle ne sert pas ici. La dernière ligne signifie : en attente du périphérique du système
racine. » Consigne : « Lisez ce journal dans l'ordre. Dites ce qu'il prouve, puis choisissez une seule
vérification. » Deux critères :

| Question | Réponse | Erreur prévue |
| --- | --- | --- |
| Quelle est la dernière étape prouvée ? | Le noyau a vu le stockage et attend la partition du système racine | « U-Boot a chargé le noyau » : « Qui a écrit les lignes avec un temps entre crochets ? » « Le système racine est monté » : « Relisez la dernière ligne : attendre, est-ce avoir trouvé ? » « Init s'exécute » : « Aucune ligne ne parle encore du lancement d'init. » |
| Que vérifier ensuite ? | Comparer la valeur de `root=` avec les partitions vues | « Le réglage `console=` » : « Les messages du noyau arrivent déjà ici. » « L'application de la porte » : « Le journal s'arrête bien avant elle. » |

**Indice :** « Quel fichier de `/dev` le noyau attend-il ? Cherchez-le ailleurs dans le journal. » **Corrigé :** le
noyau attend la partition 3, mais il n'a vu que les partitions 1 et 2. Au moins deux causes sont possibles : `root=`
est faux, ou la partition 3 manque sur ce stockage. Le journal seul ne permet pas de choisir.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Le dernier message est `Kernel command line: …`. Que prouve-t-il ? | O1 | Le noyau s'exécute ; rien ne prouve encore qu'il a vu le stockage |
| Le boîtier emploie un initramfs. Le dernier message est `Run /init as init process`. Que prouve-t-il ? | O1 | Le noyau allait lancer le programme de l'initramfs ; rien ne prouve que le système racine du stockage est monté |
| Les messages d'U-Boot s'affichent, puis plus rien après `Starting kernel ...`. Que vérifier d'abord : l'alimentation, l'application de la porte, ou le port indiqué par `console=` ? | O2 | Le port : U-Boot s'affiche, donc la carte est alimentée et la liaison fonctionne. Ce silence ne prouve pas la cause. Ne proposer ni l'image du noyau, ni le DTB : les deux se défendent |

**Résumé/suite.** Dernier message, auteur, preuve, une vérification ; 28 si publiée.

## Sources

Pages et code ouverts par un outil le **31 décembre 2026**, puis comparés aux affirmations de ces plans. Une
personne doit encore les ouvrir avant publication.

| Source | Ce qu'elle appuie | Leçon |
| --- | --- | --- |
| [Démarrage par TPL/SPL, U-Boot 2024.10](https://docs.u-boot-project.org/en/v2024.10/usage/spl_boot.html) | Rôle et place du SPL ; étages facultatifs | 22, 23 |
| [Démarrer ARM Linux, Linux 6.12](https://docs.kernel.org/6.12/arch/arm/booting.html) | RAM réglée par le chargeur ; DTB et initramfs placés en RAM ; lancement du noyau | 22, 24 |
| [`bootz`, code d'U-Boot 2024.10](https://github.com/u-boot/u-boot/blob/v2024.10/cmd/bootz.c) | Trois places, et `-` sans archive | 24 |
| [Variables d'U-Boot 2024.10](https://docs.u-boot-project.org/en/v2024.10/usage/environment.html), [`env`](https://docs.u-boot-project.org/en/v2024.10/usage/cmd/env.html) et [`load`](https://docs.u-boot-project.org/en/v2024.10/usage/cmd/load.html) | `bootargs`, `setenv`, copie d'un fichier en RAM | 24 |
| [Écriture de `bootargs` dans le DTB](https://github.com/u-boot/u-boot/blob/v2024.10/boot/fdt_support.c) et [lancement du noyau](https://github.com/u-boot/u-boot/blob/v2024.10/arch/arm/lib/bootm.c), code d'U-Boot 2024.10 | Nœud `/chosen` ; `Starting kernel ...` | 24, 27 |
| [Paramètres du noyau, Linux 6.12](https://docs.kernel.org/6.12/admin-guide/kernel-parameters.html) | `console=`, `root=`, `rootwait`, `init=` | 25 |
| [ramfs, rootfs et initramfs, Linux 6.12](https://docs.kernel.org/6.12/filesystems/ramfs-rootfs-initramfs.html) | Extraction, `/init`, PID 1 et passage à une autre racine | 26 |
| [Lancement d'init](https://github.com/torvalds/linux/blob/v6.12/init/main.c) et [montage de la racine](https://github.com/torvalds/linux/blob/v6.12/init/do_mounts.c), code de Linux 6.12 | `Kernel command line:`, `Run … as init process`, `Waiting for root device …` | 27 |

Les extraits, la fiche et les schémas sont originaux ; seuls de courts messages d'U-Boot et de Linux sont cités.
**Encore à trouver :** une source pour les programmes d'init nommés en leçon 26.

## Traçabilité et preuves futures

`EDU-002-F01` → `EDU-002-US01`. Ces preuves sont proposées ; aucune n'est exécutée sur un cours, une carte ou une
personne.

| Preuve | État initial → action → résultat attendu | Référence |
| --- | --- | --- |
| P01, périmètre | Six plans → comparer types et chapitres à DEC-006 → quatre activités vérifiées et deux Lectures, mêmes chapitres | TEST-EDU-001-07 |
| P02, objectifs | O1 et O2 de chaque plan → suivre l'exercice et le quiz → chaque objectif a au moins une question | TEST-EDU-002-06 |
| P03, exercices protégés | Leçons 22 et 27 → comparer à la figure → six titres non repris, journal poursuivi après `Starting kernel ...` | TEST-LAB-002-11 |
| P04, critères | Corrigé puis chaque erreur prévue → rejouer → réussite, puis le message prévu | TEST-EDU-002-18 |
| P05, deux chemins | Leçons 22 et 26 → chercher deux PID 1 ou un initramfs obligatoire → aucun | TEST-LAB-002-04 |
| P06, limites | Journal de la leçon 27 et quiz → chercher une cause affirmée sans preuve → aucune | TEST-LAB-002-05 |
| P07, accès | Clavier, lecteur d'écran, 360 px, texte agrandi → ordre, lignes et extraits utilisables, page non élargie | TEST-EDU-002-02 |

## Décisions, relectures et passation

**Déjà fixé :** sujets, types et critères des six leçons (DEC-006) ; carte d'exemple et figure (DEC-038).
**Hypothèses :** durées, tailles, exemples et ordre des explications, à ajuster après un essai.
**Reporté :** démarrage sécurisé, mise à jour du bootloader, commandes d'U-Boot à taper.
**Pas de badge** pour ce module : le cahier n'en prévoit pas (`GAME-001-F03`).

**Relectures :** quatre lectures croisées du 31 décembre 2026, en lecture seule. Aucun point bloquant.

| Profil | Constats et traitement |
| --- | --- |
| `ela-demarrage` | Définition d'init trop étroite avec un initramfs, hypothèse du pilote manquante, portée exacte de `Run … as init process`, causes trop vite limitées à deux. Corrigé. |
| `ela-pedagogie` | RAM externe, PID et archive employés sans explication ; effet d'une valeur fausse évalué sans être enseigné ; leçon 24 allégée. Corrigé. |
| `ela-exercices` | Consignes manquantes en 24, 25 et 27 ; origine du système racine absente de l'exercice 26 ; question de la leçon 25 ambiguë. Corrigé. |
| `ela-quiz` | Quatre questions déjà répondues ailleurs, trois avec plusieurs réponses défendables, un objectif mal évalué. Remplacées. |

**Contre-relectures :** `ela-demarrage` et `ela-quiz`, favorables. Quatre questions encore ajustées avec leurs textes.
Aucun point bloquant ne reste.

Ces avis ne valident ni les durées, ni les cours à écrire. Aucun ne vaut validation humaine.

**Suite documentaire :** [plans du module Device Tree](plans-device-tree.md), leçons 28 à 32.
