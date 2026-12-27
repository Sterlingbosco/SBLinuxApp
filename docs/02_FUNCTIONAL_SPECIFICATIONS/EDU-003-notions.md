# EDU-003-F02 — Les 59 notions du lancement

**Définitions à relire par une personne qui connaît Linux · MVP · Must.**
[Règles du glossaire](EDU-003-glossaire.md) · [Leçons du lancement](EDU-001-couverture-mvp.md) ·
[Recherche](EDU-003-recherche.md).

Les numéros sont ceux des [32 leçons prévues](EDU-001-couverture-mvp.md) ; celui **en gras** est la
leçon qui explique la notion. Ils servent à discuter du tableau, pas d'identifiants. Les autres noms
servent aussi à la recherche : un élève qui tape « dossier » trouve « Répertoire ».

| Notion | Autres noms | Définition | Exemple | Leçons et projets |
| --- | --- | --- | --- | --- |
| Appel système | Syscall, System call | Demande qu'un programme fait au noyau, par exemple pour lire un fichier. | La commande `cat` peut appeler `read()` pour obtenir le contenu d'un fichier. | **16**, 15 |
| Arborescence | — | Organisation des répertoires et des fichiers à partir de la racine, `/`. | — | **7**, 8 · projet 1 |
| Architecture de processeur | — | Famille de processeurs qui comprennent les mêmes instructions, comme ARM 64 bits ou x86-64. | — | **6** |
| Bash | — | Interpréteur de commandes (shell) présent sur beaucoup de distributions Linux. Un script écrit pour lui peut échouer avec un shell plus simple. | — | **12** |
| Bibliothèque C | Libc | Fonctions de base employées par la plupart des programmes. Certaines, comme `read()`, font un appel système à la place du programme. | — | **3** |
| Binding | Device Tree binding, Devicetree binding | Document qui dit comment décrire un type de matériel dans un Device Tree : les informations obligatoires, celles qui sont facultatives et leur sens. | — | **30**, 31, 32 · projet 2 |
| Boot ROM | ROM de démarrage | Premier programme exécuté par la puce à la mise sous tension. Placé par le fabricant, il cherche la suite du démarrage et la lance. | — | **22**, 23 |
| Bootloader | Chargeur de démarrage, Chargeur d'amorçage, Boot loader | Programme qui prépare la carte, charge le noyau en mémoire et le lance. | U-Boot charge le noyau et le Device Tree, puis passe la main au noyau. | **22**, 23, 24 |
| Bus | — | Liaison partagée par laquelle un processeur ou un contrôleur échange avec plusieurs composants. | — | **4**, 32 · projet 2 |
| Chaîne de compilation | Toolchain | Ensemble d'outils, dont le compilateur, qui transforme le code source en programme exécutable. | — | **6** |
| Compilateur croisé | Cross-compiler | Compilateur qui s'exécute sur un ordinateur et produit un programme pour un autre type de processeur. | Sur un PC x86-64, `aarch64-linux-gnu-gcc` produit un programme pour une carte ARM 64 bits. | **6** |
| Compilation croisée | Cross-compilation | Fabriquer, sur un ordinateur, un programme destiné à un autre type de processeur. | — | **6** |
| Console | — | Endroit où le système affiche ses messages et peut recevoir des commandes, par exemple un port série. | — | **25**, 32 · projet 2 |
| Démarrage | Boot, Amorçage | Suite d'étapes entre la mise sous tension et la première application. | — | **22**, 26, 27 |
| Device Tree | Devicetree, Arbre des périphériques | Description du matériel d'une carte, chargée en mémoire avant le lancement du noyau et transmise à celui-ci. | Il indique qu'un capteur se trouve à l'adresse `0x48` d'un bus I²C. | **28**, 24, 29, 30, 31, 32 · projet 2 |
| Distribution | Distribution Linux, Distro | Système prêt à installer, qui réunit le noyau, des bibliothèques et des programmes. | — | **3**, 5 |
| DMA | Accès direct à la mémoire, Direct Memory Access | Transfert entre un périphérique et la mémoire sans que le processeur copie lui-même chaque donnée. | Un contrôleur réseau dépose un message reçu en mémoire, puis prévient le processeur. | Aucune |
| Droits | Permissions | Règles qui disent qui peut lire, modifier ou exécuter un fichier. | — | **10** |
| DTB | Device Tree Blob | Forme binaire d'un Device Tree, obtenue en compilant un DTS. C'est elle que le noyau reçoit. | — | **28**, 24 · projet 2 |
| DTS | Device Tree Source | Fichier texte dans lequel on écrit un Device Tree. Une fois compilé, il donne un DTB, la forme que reçoit le noyau. | — | **28**, 29, 30, 31, 32 · projet 2 |
| Espace noyau | Kernel space | Partie du système où s'exécutent le noyau et ses modules, avec un accès direct au matériel et à toute la mémoire. | — | **15**, 4, 16 |
| Espace utilisateur | Userspace, User space | Partie du système où s'exécutent les programmes ordinaires, à l'écart du noyau. Pour accéder au matériel, ils passent en général par le noyau. | — | **4**, 15, 16 · projet 1 |
| GPIO | General Purpose Input/Output, Entrée-sortie à usage général | Broche que le logiciel peut lire ou commander, par exemple pour allumer un voyant. | — | **31** · projet 2 |
| I²C | Inter-Integrated Circuit | Bus à deux fils qui relie un contrôleur à plusieurs composants. Chacun répond à son adresse. | — | **32**, 4 · projet 2 |
| Init | Processus init | Premier programme lancé par le noyau en espace utilisateur. Il porte le PID 1 et démarre les autres. | — | **14**, 26 · projet 1 |
| Initramfs | — | Archive de fichiers intégrée à l'image du noyau ou fournie au démarrage, puis extraite en mémoire. Ses programmes peuvent préparer l'accès au stockage qui contient le reste du système. | Elle peut contenir un pilote nécessaire à l'accès au système racine. | **26**, 24 |
| Initrd | Initial RAM disk | Ancêtre de l'initramfs : image de disque chargée en mémoire et montée comme premier système racine. Des outils appellent encore « initrd » un initramfs. | — | **26** |
| Interruption | IRQ, Interrupt, Demande d'interruption | Demande d'attention envoyée au processeur par un matériel. Le processeur n'a donc pas à l'interroger sans cesse. | Un port série signale qu'un octet est arrivé. | **19**, 31 |
| Journal système | Logs système | Messages que le noyau et les services enregistrent, souvent avec la date ou l'heure. On les lit pour comprendre une panne. | — | **14**, 27 · projet 1 |
| Kbuild | — | Ensemble de règles qui compile le noyau et ses modules selon les options choisies. | `obj-m += voyant.o` demande de compiler `voyant.c` en module. | **21** |
| Kconfig | — | Langage qui décrit les options du noyau et les conditions entre elles. Les choix faits sont enregistrés dans le fichier `.config`. | `CONFIG_GPIOLIB=y` dans `.config` : la gestion des GPIO est intégrée au noyau. | **21** |
| Ligne de commande du noyau | Kernel command line, Boot arguments, Bootargs | Texte transmis au noyau à son démarrage pour le régler, par exemple `console=` ou `root=`. | — | **25**, 24 |
| Mémoire virtuelle | Virtual memory | Mécanisme qui donne à chaque processus ses propres adresses. Une même adresse peut donc désigner deux contenus dans deux processus. | — | **18** |
| Microcontrôleur | MCU | Puce qui réunit processeur, mémoire et périphériques, souvent pour une tâche précise. | — | **2**, 1 |
| Microprocesseur | MPU | Processeur qui s'appuie en général sur une RAM et un stockage externes. La plupart des cartes sous Linux en utilisent un. | — | **2**, 1 |
| MMU | Unité de gestion de la mémoire, Memory Management Unit | Circuit qui traduit les adresses employées par les programmes en adresses réelles de la mémoire, et refuse les accès interdits. | Un programme vise une adresse qui ne lui est pas attribuée : l'accès est refusé. | **18** |
| Module du noyau | Kernel module | Code que l'on peut ajouter au noyau pendant qu'il fonctionne, sans redémarrer. Selon la configuration du noyau, un pilote peut être un module ou y être intégré. | — | **20**, 21 |
| Nœud | Node | Élément d'un Device Tree qui décrit le plus souvent un matériel ou un groupe. Il contient des propriétés et parfois d'autres nœuds. | — | **29**, 30, 31, 32 · projet 2 |
| Noyau | Kernel | Partie du système qui gère le matériel et partage le processeur et la mémoire entre les programmes. | Deux programmes lisent chacun un fichier ; c'est lui qui accède au stockage pour eux. | **3**, 4, 13, 15, 16, 20, 21, 24 · projet 1 |
| Ordonnanceur | Scheduler | Partie du noyau qui choisit quel thread, c'est-à-dire quelle suite d'instructions d'un processus, s'exécute sur chaque processeur, et à quel moment. | Deux programmes calculent sur un seul cœur : ils avancent à tour de rôle. | **17** |
| Périphérique | Device | Matériel que le processeur utilise, comme un capteur, un stockage ou un port série. | — | **13**, 1 · projet 1 |
| PID | Identifiant de processus, Process ID | Numéro qui identifie un programme en cours d'exécution, appelé processus. Il peut changer à chaque lancement du programme. | — | **11** · projet 1 |
| Pilote | Driver, Pilote de périphérique, Device driver | Code qui sait dialoguer avec un matériel donné. Sous Linux, il fait le plus souvent partie du noyau. | — | **4**, 20, 30 · projet 1 |
| Platform Driver | Pilote de plateforme | Pilote Linux d'un matériel relié directement au processeur et que le système ne peut pas découvrir seul, comme un contrôleur intégré à la puce. Le pilote d'un capteur I²C n'en est pas un. | Le pilote du contrôleur série intégré à la puce. | Aucune |
| Processus | Process | Programme en cours d'exécution. Il a sa propre mémoire et un numéro, le PID. | — | **11**, 17, 18 · projet 1 |
| Propriété | Property | Dans un Device Tree, nom souvent suivi d'une valeur, qui décrit le plus souvent une caractéristique d'un matériel, comme `status = "okay"`. | — | **29**, 30, 31, 32 · projet 2 |
| Répertoire | Dossier, Directory | Élément qui contient des fichiers et d'autres répertoires. | — | **7**, 8 · projet 1 |
| Service | Daemon | Programme qui tourne en arrière-plan pour remplir une fonction, comme enregistrer des messages. | — | **14** |
| Shell | Interpréteur de commandes | Programme qui lit les commandes tapées et les exécute. | — | **3**, 7, 12 |
| Signal | — | Message très court envoyé à un programme en cours d'exécution (processus), par exemple pour lui demander de s'arrêter. | — | **11** |
| SPL | Secondary Program Loader | Sur certaines cartes, petit programme lancé avant le bootloader complet. Il tient dans la mémoire interne de la puce, initialise la RAM externe, puis charge la suite. | — | **23**, 22 |
| Sysroot | — | Copie des bibliothèques et des fichiers de déclarations du système cible, utilisée pour compiler un programme qui lui est destiné. | Le compilateur du PC y trouve la bibliothèque C de la carte. | Aucune |
| Système de fichiers | File system, Filesystem | Organisation qui permet de ranger et de retrouver des fichiers, sur un stockage ou en mémoire. | — | **7**, 26 |
| Système embarqué | Embedded system | Ordinateur intégré à un appareil pour y remplir une fonction précise, comme surveiller une température. | — | **1**, 5 · projet 1 |
| Système racine | RootFS, Root filesystem, Système de fichiers racine | Système de fichiers placé à `/`. Il contient les programmes, les bibliothèques et la configuration. | On y trouve `/etc` pour la configuration et `/bin` pour des commandes. | **26**, 25 |
| Terminal | — | Fenêtre ou écran où l'on tape des commandes et où leur résultat s'affiche. Le shell est le programme qui les exécute. | — | **7** |
| Thread | Fil d'exécution | Suite d'instructions exécutée dans un processus. Les threads d'un même processus partagent sa mémoire. | — | **18**, 17 |
| U-Boot | Uboot, Das U-Boot | Programme de démarrage libre (bootloader), très utilisé sur les cartes embarquées. Il prépare la carte, charge le noyau en mémoire et le lance. | — | **23**, 24 |
| UART | Universal Asynchronous Receiver-Transmitter | Circuit qui envoie et reçoit des données bit par bit sur une ligne série. Il sert souvent de console sur une carte. | — | **32** · projet 2 |

## Les quinze mots du cahier (§9.2)

| Mot du cahier | Notion | Mot du cahier | Notion |
| --- | --- | --- | --- |
| Kernel | Noyau | Scheduler | Ordonnanceur |
| RootFS | Système racine | Cross-compiler | Compilateur croisé |
| Bootloader | Bootloader | Sysroot | Sysroot |
| Device Tree | Device Tree | Kconfig | Kconfig |
| Syscall | Appel système | Kbuild | Kbuild |
| IRQ | Interruption | Initramfs | Initramfs |
| DMA | DMA | Platform Driver | Platform Driver |
| MMU | MMU | | |

## Pour la relecture

- **MPU** désigne aussi, dans d'autres documents, une *Memory Protection Unit*. Ici, c'est
  uniquement un microprocesseur.
- **Sysroot** et **système racine** sont deux notions : le premier sert à compiler sur le PC, le
  second est celui que la carte utilise.
- **DTS** : la spécification développe le sigle en « Devicetree syntax » ; l'usage courant est
  « Device Tree Source ».
- **Rootfs** nomme aussi, dans la documentation du noyau, un système de fichiers interne en mémoire.
  Ici, c'est le système racine de la carte.
- **Bootargs** est, au sens strict, le nom de la variable U-Boot et de la propriété du nœud `/chosen`
  qui contiennent la ligne de commande du noyau. Il est gardé pour la recherche.
- **Commandes et réglages cités en exemple** : non exécutés, à vérifier pendant la relecture.

## Sources

Consultées le 27 décembre 2026 pour rédiger ou vérifier ces définitions. Les textes sont originaux.
La version des pages de manuel n'a pas été relevée ; elle reste à noter.

| Source | Notions |
| --- | --- |
| Linux 6.12, [Usage model](https://github.com/torvalds/linux/blob/v6.12/Documentation/devicetree/usage-model.rst) et [Booting arm64](https://github.com/torvalds/linux/blob/v6.12/Documentation/arch/arm64/booting.rst) | Device Tree, Bootloader |
| Devicetree Specification 0.4, [introduction](https://github.com/devicetree-org/devicetree-specification/blob/v0.4/source/chapter1-introduction.rst) et [chapitre 2](https://github.com/devicetree-org/devicetree-specification/blob/v0.4/source/chapter2-devicetree-basics.rst) | DTS, DTB, Nœud, Propriété |
| Linux 6.12, [Writing schema](https://github.com/torvalds/linux/blob/v6.12/Documentation/devicetree/bindings/writing-schema.rst) | Binding |
| Linux 6.12, [Platform Devices and Drivers](https://github.com/torvalds/linux/blob/v6.12/Documentation/driver-api/driver-model/platform.rst) et [Device Drivers](https://github.com/torvalds/linux/blob/v6.12/Documentation/driver-api/driver-model/driver.rst) | Platform Driver, Pilote |
| Linux 6.12, [Building External Modules](https://github.com/torvalds/linux/blob/v6.12/Documentation/kbuild/modules.rst) | Module du noyau |
| Linux 6.12, [Kconfig Language](https://github.com/torvalds/linux/blob/v6.12/Documentation/kbuild/kconfig-language.rst) et [Kernel Makefiles](https://github.com/torvalds/linux/blob/v6.12/Documentation/kbuild/makefiles.rst) | Kconfig, Kbuild |
| Linux 6.12, [ramfs, rootfs and initramfs](https://github.com/torvalds/linux/blob/v6.12/Documentation/filesystems/ramfs-rootfs-initramfs.rst) et [initrd](https://github.com/torvalds/linux/blob/v6.12/Documentation/admin-guide/initrd.rst) | Initramfs, Initrd, Init |
| Linux 6.12, [kernel parameters](https://github.com/torvalds/linux/blob/v6.12/Documentation/admin-guide/kernel-parameters.rst) et [serial console](https://github.com/torvalds/linux/blob/v6.12/Documentation/admin-guide/serial-console.rst) | Ligne de commande du noyau, Console |
| Linux 6.12, [IRQ concepts](https://github.com/torvalds/linux/blob/v6.12/Documentation/core-api/irq/concepts.rst) | Interruption |
| Linux 6.12, [EEVDF Scheduler](https://github.com/torvalds/linux/blob/v6.12/Documentation/scheduler/sched-eevdf.rst) ; page de manuel [sched(7)](https://man7.org/linux/man-pages/man7/sched.7.html) | Ordonnanceur |
| Linux 6.12, [memory concepts](https://github.com/torvalds/linux/blob/v6.12/Documentation/admin-guide/mm/concepts.rst) | MMU, Mémoire virtuelle |
| Linux 6.12, [DMA API HOWTO](https://github.com/torvalds/linux/blob/v6.12/Documentation/core-api/dma-api-howto.rst) | DMA |
| Linux 6.12, [I2C](https://github.com/torvalds/linux/blob/v6.12/Documentation/i2c/summary.rst), [GPIO](https://github.com/torvalds/linux/blob/v6.12/Documentation/driver-api/gpio/intro.rst) et [Low Level Serial API](https://github.com/torvalds/linux/blob/v6.12/Documentation/driver-api/serial/driver.rst) | I²C, GPIO, UART |
| U-Boot 2024.10, [README](https://github.com/u-boot/u-boot/blob/v2024.10/README) et [SPL](https://github.com/u-boot/u-boot/blob/v2024.10/doc/develop/spl.rst) | U-Boot, SPL |
| Pages de manuel Linux : [syscalls(2)](https://man7.org/linux/man-pages/man2/syscalls.2.html), [libc(7)](https://man7.org/linux/man-pages/man7/libc.7.html), [credentials(7)](https://man7.org/linux/man-pages/man7/credentials.7.html), [pthreads(7)](https://man7.org/linux/man-pages/man7/pthreads.7.html), [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html) | Appel système, Bibliothèque C, PID, Thread, Signal |
| Pages de manuel Linux : [hier(7)](https://man7.org/linux/man-pages/man7/hier.7.html) et [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html) | Arborescence, Système racine, Droits |
| Bash 5.3, [bash(1)](https://man7.org/linux/man-pages/man1/bash.1.html) | Bash, Shell |
| GCC 14.2.0, [Directory Options](https://gcc.gnu.org/onlinedocs/gcc-14.2.0/gcc/Directory-Options.html) | Sysroot |

**Sans source à ce jour (21) :** Architecture de processeur, Boot ROM, Bus, Chaîne de compilation,
Compilateur croisé, Compilation croisée, Démarrage, Distribution, Espace noyau, Espace utilisateur,
Journal système, Microcontrôleur, Microprocesseur, Noyau, Périphérique, Processus, Répertoire,
Service, Système de fichiers, Système embarqué, Terminal.

Chacune doit avoir la sienne avant publication, en commençant par **Noyau** et **Compilateur
croisé**, qui sont des mots du cahier. Toutes passent ensuite la relecture humaine demandée par les
[règles du glossaire](EDU-003-glossaire.md).
