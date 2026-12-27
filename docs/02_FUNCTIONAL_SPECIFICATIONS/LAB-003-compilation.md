# LAB-003-F05 — Compiler pour de vrai, d'abord chez soi

**Règles acceptées (DEC-052), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§7.7 et 10.6](../Cahier_de_charge.md) · [Où pratiquer ?](LAB-003-comparaison.md) ·
[Barème](GAME-001-bareme.md).

**LAB-003-US05.** En tant qu'apprenant, je veux compiler un Device Tree, une application ARM ou un module et
constater le résultat, pour passer de la simulation à la vraie pratique.

**Prérequis.** Un ordinateur avec Linux, ou une machine virtuelle Linux ; les leçons du sujet. Chaque TP annonce,
d'après l'essai, le téléchargement, la place disque, la mémoire, la durée et les systèmes essayés.
**Déclencheur.** Un travail pratique (TP) ouvert depuis une leçon ou un projet.
**Données.** Fichiers de départ, versions testées, questions de vérification.

**Périmètre.** Deux étapes séparées. **Étape A :** des guides suivis sur l'ordinateur de l'élève. **Étape B :** un
service distant, **fermé tant que toutes ses conditions ne sont pas remplies**. Le site ne reçoit ni n'exécute
aucun code dans l'étape A.

## Étape A : un exemple de TP

> **TP — Compiler un Device Tree** · Sur votre ordinateur, sans carte
> **Testé avec :** *versions, système et date à relever lors de l'essai*
>
> 1. Téléchargez `carte.dts` et ouvrez un terminal dans son dossier.
> 2. `dtc -I dts -O dtb -o carte.dtb carte.dts`
> 3. `fdtget -t x carte.dtb /soc/i2c@10030000 clock-frequency`
>
> **Question.** Quelle valeur la dernière commande affiche-t-elle ? [ … ]
> **Si une erreur apparaît :** lisez le premier message. Pour une erreur dans le DTS, il donne en général le
> fichier et la ligne. `command not found` : l'outil n'est pas installé.

Ce fichier d'exercice est à part : il n'emploie pas `#include`, que `dtc` seul ne traite pas, et décrit un autre
matériel que le projet 2. Il contient `clock-frequency = <(400 * 1000)>;` : la commande devrait afficher `61a80`,
la valeur calculée par `dtc`, en hexadécimal. L'essai réel doit le confirmer.

Sara saisit la valeur obtenue. Le site la compare et indique : « Bonne réponse. Le TP est réussi. Le site a vérifié
votre réponse, pas votre ordinateur. »

## Les TP proposés pour commencer

| TP | Ce qu'on compile | Où l'essayer | Risque et précaution |
| --- | --- | --- | --- |
| 1 | Un Device Tree, avec `dtc` | Terminal Linux | Aucun droit d'administrateur |
| 2 | Une application C pour ARM, avec un compilateur croisé | Machine ARM émulée par QEMU | Faible avec les fichiers du TP. QEMU émulé n'est pas une protection : n'y lancer que son code et l'image fournie, sans `sudo`, sans dossier partagé ni port ouvert |
| 3 | Un module « bonjour » | **Seulement dans la machine QEMU** | Un module fautif peut bloquer le noyau : jamais sur l'ordinateur de travail. Vérifier le nom de la machine dans le terminal avant de charger |

Chaque TP fournit la commande QEMU complète et le moyen de copier un fichier dans la machine : une petite image
disque préparée sans `sudo`, puis ajoutée à la commande QEMU en lecture seule. Ni dossier partagé, ni port ouvert.
La méthode exacte est fixée par l'essai.

**TP 2.** Le programme est d'abord lié en statique (`-static`) : il n'a pas besoin des bibliothèques de la machine
émulée. En liaison dynamique, celle-ci doit fournir le chargeur et les bibliothèques attendus, avec la même ABI
(`gnueabihf`) et une version de la glibc assez récente. Avant d'accuser la compilation, lire `readelf -h`
(processeur), `readelf -l` (chargeur) et `readelf -d` (bibliothèques).

**TP 3.** `KDIR` désigne le dossier de construction, fourni et préparé, du noyau **exact** de la machine émulée :
mêmes sources, même `.config`, `Module.symvers` présent, outils exécutables sur l'ordinateur de l'élève. Ce n'est
jamais `/lib/modules/$(uname -r)/build`, qui vise le noyau de l'ordinateur. Un `Makefile` contenant `obj-m +=
bonjour.o` est fourni. Commande : `make -C "$KDIR" M="$PWD" ARCH=arm CROSS_COMPILE=arm-linux-gnueabihf- modules`.
La page explique chaque partie avant de la donner.

Un noyau complet, Buildroot et Yocto demandent beaucoup de place et de temps ; ils viendront avec les niveaux 8 à 10.

## Règles des TP

- **Testé avant publication.** Chaque TP cite système et processeur de l'ordinateur, outils, versions et date de
  l'essai ; pour les TP 2 et 3, aussi compilateur, bibliothèque C, QEMU, noyau et somme de contrôle de son
  `.config`. Sans essai réel, il n'est pas publié.
- **Commandes sûres.** Pas de `curl … | sh`, pas de commande d'administrateur sans explication, pas de chemin de
  disque physique. Une installation de paquet est donnée à part.
- **Outils et noyau** viennent d'abord de la distribution ou de l'éditeur, avec leur signature.
- **Fichiers fournis** avec leur licence et une somme SHA-256, vérifiée par une commande du guide. Elle détecte un
  fichier abîmé, pas un site piraté. Le poids et le lieu de téléchargement sont décidés avant publication : une
  image hébergée sur GitHub Pages compte dans ses limites. Aucun binaire sans son code source ni la façon de le
  refaire.
- **La réponse attendue** n'est écrite telle quelle ni dans la page ni dans les fichiers fournis ; un lecteur
  averti peut la déduire. Elle ne dépend ni de la date, ni de l'ordinateur, ni d'un chemin. TP 2 et 3 : valeur
  calculée puis affichée par le programme ou le module dans QEMU. Elle se vérifie sans limite, comme un exercice
  (DEC-011). Pour une valeur hexadécimale, le préfixe `0x` et les majuscules sont acceptés. Si plusieurs versions
  donnent des réponses justes, elles sont toutes acceptées.
- **Rien à envoyer :** ni fichier, ni capture, ni journal. La page conseille de ne coller dans une issue ni nom de
  machine, nom d'utilisateur, chemin personnel, adresse réseau, clé ou jeton, même dans une capture.
- **40 points** à la première réussite, comme prévu pour un TP (DEC-021). La réussite reste déclarée : on peut
  recopier la réponse d'un autre. Le site ne le cache pas.
- **Un TP ne bloque rien.** Une leçon se termine sans lui, car tout le monde n'a pas d'ordinateur Linux.

| Situation | Comportement attendu |
| --- | --- |
| Téléphone ou ordinateur sans Linux | « Ce TP demande Linux. », avec la simulation la plus proche et un moyen d'installer une machine virtuelle. |
| Outil d'une autre version | Différences connues citées ; sinon « Non essayé avec cette version ». |
| Commande en échec | Tableau « Quand quelque chose bloque », avec le message exact et la solution. |
| Programme compilé, mais qui ne démarre pas | `Exec format error` : souvent un mauvais processeur. `not found` alors que le fichier existe : souvent le chargeur manque. `error while loading shared libraries` : une bibliothèque manque. `GLIBC_… not found` : glibc de la cible trop ancienne. |
| Hors connexion | Le guide se lit s'il est gardé ; un fichier absent dit « Connexion nécessaire ». |
| Réponse fausse | Indice sur l'étape à relire, jamais « votre ordinateur est mal réglé ». |
| Version testée devenue trop ancienne | Mention datée ; TP retiré s'il ne marche plus. Les points restent. |

**Clavier, lecteur d'écran et petit écran.** Chaque commande a un bouton « Copier » qui la nomme. La sortie
attendue est du texte. Le guide se lit à 360 px, même si le travail se fait sur ordinateur.

## Étape B : ce qu'il faut avant un service distant

Tout doit être vrai et vérifié. **Une seule case vide suffit à refuser l'ouverture.**

| Condition | Preuve demandée |
| --- | --- |
| Décision du mainteneur, responsable nommé et budget mensuel plafonné | Décision écrite ; arrêt automatique au plafond |
| Une machine virtuelle neuve par essai, avec virtualisation matérielle, détruite ensuite. Ni conteneur seul, ni QEMU sans cette virtualisation ; l'émulation ARM éventuelle tourne à l'intérieur | Un fichier laissé par un essai est introuvable au suivant ; accès au serveur et aux autres machines refusé ; configuration relue |
| Logiciels d'isolation et images à jour | Versions, date et délai de correction écrits |
| Droits minimaux du service qui crée les machines | Accès aux autres serveurs refusé |
| Essais séparés entre élèves, données limitées et base légale vérifiée | Résultat d'un autre refusé ; liste des données, mineurs compris |
| Surveillance, et nouvelle vérification après chaque changement important | Alerte essayée ; date du dernier contrôle |
| Aucun réseau depuis cette machine, aucun secret à l'intérieur | Connexion sortante et adresses internes refusées |
| Limites de processeur, mémoire, disque, processus et durée ; session inactive fermée | Boucle sans fin, disque rempli et création massive de processus arrêtés |
| Serveurs séparés du site et des comptes | Panne du laboratoire sans effet sur les cours |
| Limites d'usage par personne et contre l'abus | Envois répétés refusés avec un message clair |
| Résultats traités comme dangereux | Journal affiché comme texte ; fichier produit jamais ouvert par le site |
| Durée de conservation courte et annoncée | Fichiers et journaux effacés à la date dite |
| Revue de sécurité par une personne extérieure au développement | Rapport, corrections, nouvel essai |
| Moyen de fermer tout de suite | Arrêt essayé, message prêt pour l'élève |

Limites chiffrées, fournisseur et technologie restent à décider : les choisir aujourd'hui serait inventer.
L'exploitation est décrite dans `OPS-001-F04` ; un compte éventuel, dans `USER-003`.

Si le service ouvre un jour : l'élève voit « Exécution isolée » avant d'envoyer, ce qui sera envoyé et combien de
temps c'est gardé. En cas de panne, le guide local reste proposé.

## Traçabilité et recette future

`LAB-003` → `LAB-003-F05` → `LAB-003-US05` (T12 à T14). Cahier §§7.7 et 10.6. **Aucun de ces essais n'est encore
exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| LAB-003-T12 : écrire et essayer les TP | TEST-LAB-003-23 | Machine Linux neuve aux versions citées → suivre chaque TP mot à mot → sorties et réponse annoncées. Résultat, versions et date notés. |
| LAB-003-T12 | TEST-LAB-003-24 | TP 3 → charger dans QEMU, puis relire le journal → message présent ; module dont `modinfo -F vermagic` diffère de celui attendu → chargement refusé, les deux valeurs lues dans le journal. |
| LAB-003-T12 | TEST-LAB-003-25 | TP sans version, date d'essai, licence ou somme de contrôle → contrôle du contenu refusé. |
| LAB-003-T13 : guider et vérifier | TEST-LAB-003-26 | Bonne réponse → 40 points, une fois, mention « réponse vérifiée ». Mauvaise → indice, rien de perdu. Réponse d'une autre version admise → réussie. Exporter, importer → TP toujours réussi. TP retiré → points gardés. Outil d'une autre version → « Non essayé avec cette version ». Aucun envoi réseau. |
| LAB-003-T13 | TEST-LAB-003-27 | Téléphone, clavier, lecteur d'écran, 360 px → comprendre qu'il faut Linux, trouver la simulation, copier une commande → sans blocage. Leçon terminable sans le TP. |
| LAB-003-T14 : refuser une ouverture trop tôt | TEST-LAB-003-28 | Liste de l'étape B avec une preuve manquante → demande d'ouverture → refusée. |
| LAB-003-T14 | TEST-LAB-003-29 | Service d'essai non public → réseau, secret, persistance, boucle, disque plein, processus en masse, résultat d'un autre élève → chaque attaque arrêtée et notée. Plafond de budget, envois répétés, journal contenant du HTML, durée de garde dépassée, arrêt d'urgence, panne → arrêt, refus, texte simple, effacement, message, cours intacts. Service de création des machines → accès aux autres serveurs refusé. Session inactive → fermée. Incident simulé → alerte reçue. |

## Décisions et hypothèses

**Déjà fixé :** aucun code arbitraire sur l'hébergement (cahier §10.6) ; exécution réelle refusée sans isolation
validée (WBS) ; 40 points pour un TP (DEC-021).

**Hypothèse :** une machine QEMU `virt` ARM 32 bits et une petite image suffisent aux TP 2 et 3 : noyau avec
`CONFIG_MODULES=y`, `insmod` présent, copie de fichier possible. À confirmer par l'essai.

**Accepté ensuite (DEC-052) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Règle de la WBS sur l'isolation appliquée au service distant ; guides locaux permis, **ce qui précise la WBS** | Le projet n'exécute rien : l'élève lance des fichiers relus, sur sa machine. | Attendre la revue de sécurité pour l'étape A aussi. |
| « TP réussi », nouvelle réussite enregistrée et exportée, **ce qui complète DEC-015, DEC-018 et DEC-019** | Ne donner les points qu'une fois. | Aucun enregistrement ni point. |
| Aucun binaire sans son code source ; image GPL sur accord du mainteneur (DEC-042) | Respecter les licences et pouvoir refaire le fichier. | Lien vers une image extérieure. |
| TP 2 lié en statique d'abord | Moins de pannes pour débuter. | Liaison dynamique avec sysroot. |
| Guides chez l'élève d'abord | Vraie pratique, sans serveur ni compte. | Service distant tout de suite. |
| 40 points pour une réponse juste, sans preuve d'exécution, **ce qui précise DEC-021** et étend le barème à un TP sans machine virtuelle ni carte | Le site ne peut pas voir l'ordinateur. | 20 points, ou aucun. |
| TP jamais obligatoire pour finir une leçon, **ce qui complète DEC-009** | Certains n'ont qu'un téléphone. | TP exigé au niveau avancé. |
| Module chargé seulement dans QEMU | Protège l'ordinateur de l'élève. | Permis avec un avertissement. |
| Quatorze conditions, toutes exigées, pour l'étape B | Du code inconnu est toujours risqué. | Ouverture partielle à quelques élèves. |

## Passation

- **Étape A :** choisir et essayer une distribution, QEMU, compilateur et image.
- **`EDU-002-F05` et `USER-001-F02` :** « TP réussi », nouvelle nature de réussite.
- **`GAME-001-F01`, `USER-001-F03`, `CORE-001-F03` et `OPS-001-F03` :** ligne « TP réussi », export, fichiers hors
  connexion et contrôle des TP.
- **`GAME-002-F02` :** un défi de programmation peut suivre les règles de l'étape A.
- **Projet 5 :** il s'appuiera sur le TP 3.

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-exigences`, `ela-environnements-labs` | **Bloquants :** le TP 1 donnait une réponse du projet 2 ; exception à la WBS non signalée. | Autre fichier, valeur calculée ; choix soumis à accord. |
| `ela-securite-plateforme` | Barrière et quatre conditions absentes de l'étape B. | Ajoutées : quatorze conditions. |
| `ela-toolchains`, `ela-noyau` | Liaison, bibliothèques et `KDIR` trop vagues pour réussir les TP 2 et 3 à coup sûr. | Précisés, avec les pannes courantes. |

Contre-relecture favorable des profils cités. Dernières retouches reprises de leurs textes, sans nouvelle
relecture.

**Suite :** `USER-003-F01`, compte.

## Sources

Lues le 27 décembre 2026 : [modules externes, Linux 6.12](https://www.kernel.org/doc/html/v6.12/kbuild/modules.html) ;
[machine `virt` de QEMU](https://www.qemu.org/docs/master/system/arm/virt.html) ; [sécurité de
QEMU](https://www.qemu.org/docs/master/system/security.html). Outils à vérifier lors de l'essai : paquet Debian
[`device-tree-compiler`](https://tracker.debian.org/pkg/device-tree-compiler), qui fournit `dtc` et `fdtget`.
