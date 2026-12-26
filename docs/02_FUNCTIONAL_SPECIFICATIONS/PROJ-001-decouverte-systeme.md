# PROJ-001-F01 — Projet 1 : découvrir un système Linux embarqué

**Proposition à relire · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§3.4 et 8](../Cahier_de_charge.md) · [Exercices](EDU-002-exercice.md) ·
[Corrections](EDU-002-correction.md) · [Terminal simulé](LAB-001-commandes.md) ·
[Leçons du lancement](EDU-001-couverture-mvp.md).

**PROJ-001-US01.** En tant que débutant qui a terminé le module Commandes Linux, je veux
explorer seul un petit système et en dresser la fiche, pour relier ce que j'ai appris leçon
par leçon.

**Périmètre.** Ce lot fixe le contenu du projet : système fourni, étapes, réponses attendues et
corrigé. `PROJ-001-F03` fixera les règles communes aux deux projets : grille d'évaluation,
enregistrement des étapes, fin du projet, points et place sur l'accueil.

## Le projet en bref

| Rubrique du cahier (§3.4) | Contenu |
| --- | --- |
| Objectif | Comprendre comment un système Linux est organisé, des fichiers au matériel. |
| Contexte industriel | Un boîtier surveille la température d'une armoire électrique. La personne qui l'a installé est partie sans laisser de documentation. Vous devez dresser sa fiche. |
| Architecture | Un capteur de température, une carte Linux, une application de surveillance. L'élève construit le schéma à l'étape 4. |
| Connaissances nécessaires | Leçons 1, 3, 4, 7, 9, 11, 13 et 14, conseillées et jamais bloquantes (DEC-007). |
| Tâches et exercices | Quatre étapes, chacune vérifiée par le site. |
| Ressources | Rappel des commandes du terminal, liens vers les leçons conseillées et [sources](#sources). |
| Validation finale | Les quatre étapes réussies. L'étape 4 sert de synthèse : son schéma relie le matériel, le noyau et les programmes découverts. |

Durée : une heure au plus, à vérifier avec un débutant.

**Ce qui est simulé.** Le boîtier, ses fichiers, ses processus et ses relevés sont inventés pour
l'exercice. La page porte la mention « Système fictif, terminal simulé » : rien n'est lu sur
l'appareil de l'élève ni sur une vraie carte.

## Les quatre étapes

Elles correspondent aux quatre livrables du cahier. L'ordre est conseillé, pas
imposé : une étape ouverte trop tôt peut révéler une réponse d'une autre.

| Étape | Livrable du cahier | Ce que l'élève fait | Forme |
| --- | --- | --- | --- |
| 1. Où sont les fichiers ? | Analyse de l'arborescence | Retrouve les réglages et le journal, relie trois répertoires à leur rôle. | Terminal et champs |
| 2. Qu'est-ce qui tourne ? | Identification des processus | Nomme le premier processus, trouve celui de l'application et l'heure de sa relance. | Terminal et champs |
| 3. Quel matériel ? | Analyse des périphériques | Identifie le stockage et le capteur, convertit une mesure et la compare au seuil. | Terminal et champs |
| 4. Qui fait quoi ? | Schéma d'architecture | Place six éléments et suit la mesure jusqu'au journal. | Association et ordre |

- **Une page par étape.** Une page du projet présente le contexte, les quatre étapes et la fiche.
  Chaque étape est un exercice distinct. Les étapes 1 à 3 partent chacune d'une copie neuve du
  même système ; rien ne passe de l'une à l'autre.
- **La production.** La « Fiche du système » a quatre rubriques : Fichiers, Processus,
  Périphériques et Architecture. Chacune se remplit quand son étape est réussie et indique « À
  compléter » avant. L'élève peut la relire sur la page du projet. L'étape 4 montre aussi les
  rubriques déjà remplies, car quitter une étape en cours efface son travail.

## Le système fourni

Le terminal s'ouvre dans le répertoire `/`, avec l'utilisateur `eleve`, membre du seul groupe
`eleve`. Seules les [dix commandes](LAB-001-commandes.md) du terminal simulé sont disponibles.

```text
/
├── etc/
│   ├── hostname
│   └── surveillance.conf
├── extraits/
│   ├── dev.txt
│   └── sys.txt
├── usr/
│   └── bin/
│       └── surveillance
└── var/
    └── log/
        └── surveillance.log
```

**En mots :** la racine contient quatre répertoires. `etc` contient les fichiers `hostname` et
`surveillance.conf` ; `extraits`, les relevés `dev.txt` et `sys.txt` ; `usr/bin`, le programme
`surveillance` ; `var/log`, le journal `surveillance.log`. Cette arborescence sert à l'auteur :
l'élève la découvre avec le terminal.

**Droits.** Tout appartient à `root:root` : `755` pour les répertoires, racine comprise, et pour
le programme ; `644` pour les autres fichiers. `eleve` peut donc tout lire, sans rien créer ni
modifier.

**Ce que la page dit à l'élève, aux étapes 1 à 3 :**

> Ce système est réduit à ce qui sert au projet ; une vraie carte contient d'autres répertoires.
> Ce terminal ne contient ni `/dev`, ni `/proc`, ni `/sys`. Des extraits de `/dev` et de `/sys`
> ont été copiés dans `/extraits`, un répertoire propre à cet exercice. Pour voir le contenu d'un
> répertoire, entrez-y avec `cd`, puis utilisez `ls`.

### Contenu des fichiers

**`/etc/hostname`** contient `boitier-07`. **`/usr/bin/surveillance`** contient la phrase
« Programme compilé : son contenu n'est pas simulé. »

**`/etc/surveillance.conf`**

```text
capteur=/sys/class/hwmon/hwmon0/temp1_input
seuil_alerte_c=45
journal=/var/log/surveillance.log
```

**`/var/log/surveillance.log`**

```text
10:02 surveillance[97]: demarrage, seuil 45 C
10:14 surveillance[97]: ALERTE temperature 46.5 C
10:15 surveillance[97]: arret demande
10:16 surveillance[112]: demarrage, seuil 45 C
10:17 surveillance[112]: temperature 40.5 C
```

À l'étape 2, la page rappelle que le nombre entre crochets est le PID du processus qui a écrit
la ligne.

**Liste affichée par `ps`**, partielle : les processus du noyau n'y figurent pas, et la page le
dit.

```text
PID  COMMAND
  1  init
 84  syslogd
112  surveillance
```

**`/extraits/dev.txt`**

```text
Extrait de /dev.
Premiere lettre : b = peripherique bloc, comme un stockage ;
                  c = peripherique caractere, comme un port serie.
Ensuite : droits, proprietaire, groupe, numeros majeur et mineur, nom.
Les numeros ne servent pas dans ce projet.

crw-rw----  root dialout  204,  64  ttyAMA0
brw-rw----  root disk     179,   0  mmcblk0
crw-------  root root      10, 130  watchdog
```

**`/extraits/sys.txt`**

```text
Extrait de /sys/class/hwmon/hwmon0, pris a 10:20.
A gauche, le nom du fichier ; a droite, la valeur lue.
Ces valeurs sont fournies par le pilote du capteur, dans le noyau.
name : nom du composant. temp1_input : milliemes de degre Celsius.

name         lm75
temp1_input  41500
```

## Ce que le site vérifie

Chaque étape reprend les règles des [exercices vérifiés](EDU-002-exercice.md) : vérification sans
limite, indices libres, tous les critères à atteindre, corrigé consulté avant la réussite qui
termine l'essai. Chaque question du tableau est un critère.

| Étape | Question | Réponse acceptée | Erreur prévue et message |
| --- | --- | --- | --- |
| 1 | Quel est le nom de ce boîtier ? | `boitier-07` | `hostname` : « C'est le nom du fichier. Que contient-il ? » |
| 1 | Chemin complet du fichier de réglages de l'application | `/etc/surveillance.conf` | `surveillance.conf` : « C'est le bon nom. Il manque le chemin depuis la racine `/`. » `./etc/surveillance.conf` ou `etc/surveillance.conf` : « Ce chemin part du répertoire courant. Écrivez-le depuis la racine : il commence par `/`. » |
| 1 | Seuil d'alerte, en degrés | 45 | 46,5 : « C'est une température mesurée. Le seuil est un réglage : où l'application lit-elle les siens ? » |
| 1 | Chemin complet du journal | `/var/log/surveillance.log` | `/var/log` : « C'est le répertoire. Quel fichier contient-il ? » `./var/log/surveillance.log` ou `var/log/surveillance.log` : « Ce chemin part du répertoire courant. Écrivez-le depuis la racine : il commence par `/`. » |
| 1 | Choisir le rôle de trois répertoires | `/etc` : réglages ; `/usr/bin` : programmes ; `/var/log` : journaux | Règle commune : nombre de paires à revoir. |
| 2 | Nom du processus de PID 1 | `init` | `syslogd` : « Ce processus existe, mais son PID est 84. Le PID est le nombre placé avant le nom. » |
| 2 | PID actuel de l'application | 112 | 97 : « C'est l'ancien PID : le journal montre une demande d'arrêt, puis un nouveau démarrage. Que montre `ps` maintenant ? » |
| 2 | Heure du dernier démarrage de l'application, écrite comme dans le journal | `10:16` ou `10h16` | `10:02` : « C'est un démarrage plus ancien. Quel PID porte cette ligne ? » |
| 3 | Nom du périphérique de stockage | `mmcblk0` ou `/dev/mmcblk0` | `ttyAMA0` ou `watchdog` : « Relisez la légende : que signifie la première lettre de cette ligne ? » |
| 3 | Nom du capteur | `lm75` ou `LM75` | `hwmon0` : « C'est le nom du répertoire dans `/sys`. Quelle ligne de l'extrait nomme le composant ? » |
| 3 | Température indiquée par `sys.txt`, en degrés | 41,5 | 41500 : « C'est la valeur brute. Quelle est son unité ? » 46,5 ou 40,5 : « Cette mesure vient du journal. Que dit l'extrait de `/sys` ? » |
| 3 | Cette température dépasse-t-elle le seuil d'alerte ? | Non | Oui : « Comparez-la au réglage de `/etc/surveillance.conf`. » |
| 4 | Placer six éléments dans le matériel, le noyau ou l'espace utilisateur | Voir le corrigé | Règle commune : nombre d'éléments à revoir. |
| 4 | Ordonner le trajet de la mesure | Capteur, pilote, application, journal | Application avant pilote : « L'application lit une valeur sous `/sys`. Qui la rend lisible ? » |

**Erreur non prévue.** Le site rappelle la question, sans la solution, et renvoie à une leçon :
7, 9 ou 14 pour l'étape 1 ; 11 ou 14 pour la 2 ; 4 ou 13 pour la 3 ; 3 ou 4 pour la 4.

**Départ de l'étape 4.** Chaque élément a sa liste de choix, sans choix fait : Matériel, Noyau,
Espace utilisateur. Le trajet s'affiche dans l'ordre journal, pilote, capteur, application.
Aucun schéma complet ni description n'est montré avant la réussite ou le corrigé.

**Indices.** Le premier oriente, le second donne la méthode :

| Étape | Premier indice | Second indice |
| --- | --- | --- |
| 1 | « Les réglages d'un système Linux sont en général réunis dans un même répertoire. » | « `cat` affiche un fichier. Celui des réglages indique aussi où l'application écrit. » |
| 2 | « Le journal raconte le passé ; `ps` montre le présent. » | « La première colonne de `ps` donne le PID. Cherchez ce nombre dans le journal. » |
| 3 | « Lisez d'abord la légende de chaque extrait. » | « Pour la température, cherchez l'unité, puis combien il en faut pour faire 1 °C. » |
| 4 | « Demandez-vous d'abord ce que l'on peut toucher. » | « Reprenez le schéma de la leçon 4. Qui dialogue avec le capteur ? Qui lit ensuite la valeur ? Les programmes affichés par `ps` sont-ils dans le noyau ou en dehors ? » |

## Corrigé

Le corrigé se consulte étape par étape et ne porte que sur les questions de l'étape en cours. Aux
étapes 2 et 3, il cite les fichiers et le seuil utiles à la démarche, qui sont aussi des réponses
de l'étape 1.

| Étape | Une démarche possible | Pourquoi |
| --- | --- | --- |
| 1 | `cat /etc/hostname`, `find / -name surveillance`, `find / -name surveillance.conf`, puis `cat /etc/surveillance.conf` | `/etc` réunit les réglages, `/usr/bin` des programmes, `/var/log` les journaux. Le fichier de réglages donne le seuil et le chemin du journal. |
| 2 | `ps`, puis `cat /var/log/surveillance.log` | `init` porte le PID 1. Le PID 97 est dans le passé du journal ; `ps` montre le PID actuel, 112, qui apparaît dans le journal à 10:16. |
| 3 | `cat /extraits/dev.txt`, `cat /extraits/sys.txt`, puis `cat /etc/surveillance.conf` | `b` désigne un périphérique bloc : `mmcblk0`. 41 500 ÷ 1 000 = 41,5 °C, sous le seuil de 45 °C. |
| 4 | Placer d'abord le matériel, puis suivre la mesure | Trajet : capteur, pilote, application, journal. Le pilote fait partie du noyau ; les programmes affichés par `ps` tournent en espace utilisateur. Le schéma et sa description, ci-dessous, complètent ce corrigé. |

Toute autre démarche qui mène aux mêmes réponses convient.

### La fiche du système, une fois remplie

| Rubrique | Contenu |
| --- | --- |
| Fichiers | Boîtier `boitier-07`. Réglages dans `/etc`, programmes dans `/usr/bin`, journaux dans `/var/log`. Application : `/etc/surveillance.conf`, seuil de 45 °C ; journal `/var/log/surveillance.log`. |
| Processus | `init`, PID 1. `surveillance`, PID 112, relancée à 10:16. **À savoir :** un PID peut changer à chaque relance ; pour retrouver l'application, cherchez son nom. `syslogd` recueille des messages du système. |
| Périphériques | Stockage `mmcblk0`, périphérique bloc. Capteur LM75 : 41,5 °C, sous le seuil. |
| Architecture | Le schéma ci-dessous et sa description. |

```text
Matériel : capteur LM75, stockage (mmcblk0)
    ↓ mesure
Noyau Linux : pilote lm75
    ↓ valeur lisible : 41500
Espace utilisateur :
init, syslogd, surveillance
    → journal
```

**Le schéma en mots :** le capteur LM75 et le stockage, visible sous le nom `mmcblk0`, sont du
matériel. Le pilote `lm75` fait partie du noyau : il lit le capteur et rend la valeur, 41500,
accessible sous `/sys`. `init`, `syslogd` et `surveillance` tournent en espace utilisateur ;
`surveillance` lit la valeur, la convertit et l'écrit dans son journal.

Les six éléments à placer sont donc : capteur LM75 et stockage (matériel) ; pilote `lm75`
(noyau) ; `init`, `syslogd` et `surveillance` (espace utilisateur).

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Étape 4 ouverte en premier | Autorisée. La page conseille les étapes 1 à 3 et prévient que les éléments à placer révèlent le nom du capteur. |
| Création de fichier ou changement de droits tenté | Refus expliqué par le terminal, sans effet sur les réponses. |
| « Recommencer » | Cette étape seule revient au départ : répertoire `/`, historique, champs et bilan vides. |
| Page rechargée ou quittée pendant une étape | L'étape reprend au départ. Les étapes réussies et enregistrées le restent (`PROJ-001-F03`). |
| Hors connexion, projet en cache | Terminal, indices et vérification fonctionnent. |
| Projet absent du cache | « Une connexion est nécessaire pour ouvrir ce projet. », avec un retour au parcours ; jamais de terminal vide. |

### Clavier, lecteur d'écran et petit écran

- **Arrivée.** À l'ouverture d'une étape, le focus va au titre de la page, repris dans l'onglet
  du navigateur.
- **Titres.** La page a pour titre « Étape 1 : Où sont les fichiers ? », suivi de « réussie »
  s'il y a lieu. Consigne, indices, bilan et corrigé ont chacun un titre de niveau 2.
- **Après une réussite.** Le focus va au bilan, lu une fois : « Étape 1 réussie. La rubrique
  Fichiers de votre fiche est remplie. » Suivent « Étape suivante » et « Voir la fiche », qui
  place le focus sur le titre de la fiche.
- **Extraits et liste de `ps`.** Leurs lignes ne passent pas à la ligne, pour garder les
  colonnes : elles défilent dans la zone du terminal, au doigt comme au clavier. À l'étape 3, les
  deux légendes sont aussi écrites dans la page, après le terminal, en texte qui passe à la
  ligne.
- **Schéma.** Trois niveaux nommés, dont le texte passe à la ligne à 360 px. Le lecteur d'écran
  ignore le dessin et lit la description, visible par tous.
- Terminal, champs, associations et ordre suivent `LAB-001` et `EDU-002-F03`.

## Recette future

`PROJ-001` → `PROJ-001-F01` → `PROJ-001-US01`. Critère de la WBS : production observable et
corrigé. Aucun de ces cas n'est encore développé ni exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| PROJ-001-T01 : fournir le système | TEST-PROJ-001-01 | Étape 1 → `find / -name surveillance.conf` → `/etc/surveillance.conf` seulement. Les six fichiers de l'arborescence sont lisibles, avec le contenu de cette page. `cat /sys/class/hwmon/hwmon0/temp1_input` → chemin absent ; la page indique `/extraits`. |
| PROJ-001-T01 | TEST-PROJ-001-02 | Étapes 1 et 2 dans deux onglets ; dans chacune, `cd /etc` et un champ rempli. Étape 1 → `touch essai`, puis `chmod 600 hostname` → deux refus de droits, `ls -l` inchangé. « Recommencer » et confirmer → répertoire `/`, historique, champs et bilan vides. Étape 2 → toujours dans `/etc`, champ intact. |
| PROJ-001-T02 : vérifier les étapes | TEST-PROJ-001-03 | Chaque étape → réponses du corrigé → réussie. Pour chaque erreur prévue, dans un nouvel essai : autres champs justes, saisir l'erreur → seul ce critère n'est pas atteint, avec son message. Erreur non prévue → question rappelée et leçon proposée, sans la solution. Corrigé de l'étape 1 demandé avant la réussite → essai terminé, réponses des autres étapes absentes. |
| PROJ-001-T02 | TEST-PROJ-001-04 | Étape 2 → `grep -F ALERTE /var/log/surveillance.log` → la seule ligne de 10:14. Répondre `init`, 97 et `10:16` → 2 sur 3, message sur l'ancien PID. Remplacer 97 par 112 → 3 sur 3, étape réussie. |
| PROJ-001-T02 | TEST-PROJ-001-05 | Étape 4 ouverte en premier → accessible, étapes 1 à 3 conseillées, aucun schéma. Ordre juste, pilote en espace utilisateur → 1 sur 2, un élément à revoir, non nommé. Nouvel essai, placement juste, application avant pilote → 1 sur 2, message sur `/sys`. |
| PROJ-001-T03 : dresser la fiche | TEST-PROJ-001-06 | Étapes 1 et 3 réussies → ouvrir la fiche → rubriques Fichiers et Périphériques remplies, les deux autres « À compléter ». Réussir les étapes 2 et 4 → fiche identique à celle de cette page. |
| PROJ-001-T03 | TEST-PROJ-001-07 | Clavier, lecteur d'écran, 360 px, « Normale » puis « Très grande ». Étape 3 : légendes lisibles dans la page sans défilement de côté ; `cat /extraits/dev.txt` → lignes lisibles, défilement au clavier, retour à la saisie. Étape 1 réussie → focus sur le bilan, réussite et rubrique lues une fois ; « Voir la fiche » → focus sur son titre. Étape 4 : listes lues avec leur élément ; « Monter » → nouvelle position annoncée ; réussir → description lue, dessin ignoré. Page jamais élargie, aucun glisser-déposer. |
| PROJ-001-T01 | TEST-PROJ-001-08 | Projet en cache, réseau coupé → réussir l'étape 1. Étape 2 commencée, recharger → étape au départ. Projet absent du cache → besoin de connexion expliqué, focus sur l'explication, retour proposé. |

## Décisions et hypothèses

**Déjà fixé :** deux projets au lancement, dont la découverte d'un système, évaluée sur un schéma
(DEC-002) ; système fictif et place du projet après la leçon 14 (DEC-006) ; prérequis conseillés
(DEC-007) ; 150 points par projet (DEC-021).

**À arbitrer :**

| Choix proposé | Pourquoi | Autre possibilité |
| --- | --- | --- |
| Fiche remplie par le site avec les réponses trouvées | Production lisible, sans rien enregistrer de ce que l'élève écrit. Limite : elle est la même pour tous. | Fiche rédigée par l'élève et gardée sur l'appareil. |
| Schéma construit par association et ordre | Vérifiable par le site et utilisable au clavier. | Dessin libre, comparé au corrigé par l'élève. |
| Reprendre le boîtier de la leçon 4 | L'élève connaît déjà le contexte. | Un autre appareil fictif. |
| Quatre étapes, une par livrable, le schéma en dernier | Le schéma réunit les autres découvertes. | Commencer par le schéma, comme dans le cahier. |
| Étapes accessibles dans n'importe quel ordre | Même esprit que DEC-007. | Ouvrir chaque étape après la précédente. |
| Pas d'épreuve finale distincte | L'étape 4 sert déjà de synthèse. | Un quiz final. |
| Appliquer aux étapes les règles des exercices, **ce qui étend DEC-011, DEC-012 et DEC-014** | Une seule règle à retenir. | Des règles propres aux projets. |
| Employer le terminal simulé dans un projet, **ce qui étend DEC-016, prévue pour huit leçons** | Mêmes commandes, aucun nouvel outil. | Fournir seulement des extraits à lire. |
| Système en lecture seule | Le projet consiste à observer. | Ajouter un répertoire où créer des fichiers. |

**Revue spécialisée.** `ela-terminal-simule` a relevé un point bloquant : les droits des fichiers
manquaient, ce qui rendait un test ambigu. Ils sont fixés. `ela-linux-utilisateur`,
`ela-pedagogie`, `ela-projets-guides`, `ela-exigences` et `ela-accessibilite` n'ont rien relevé
de bloquant ; ils ont fait retirer des réponses données trop tôt et compléter les légendes, le
corrigé, la fiche et la lecture à l'écran. Ces avis ne valent pas validation humaine.

**Passation.**

- **`PROJ-001-F03` :** fixer la grille commune ; donner au projet et à chaque étape un identifiant
  stable et une version ; enregistrer les étapes réussies ; dire ce que devient la fiche quand
  l'enregistrement est refusé ; attribuer une seule fois les 150 points ; trancher si une étape
  rapporte des points (proposition : non) ; afficher les projets sur l'accueil ; prévoir le
  retour à l'étape après une leçon conseillée, et le cas où cette leçon n'est pas disponible
  hors connexion.
- **`EDU-001` :** placer le projet dans le plan du parcours Commandes Linux, après la leçon 14,
  sans le compter parmi les leçons ni les exercices.
- **Leçons 7, 11, 13 et 14 :** enseigner le rôle de `/etc`, `/usr/bin` et `/var/log`, le PID 1,
  les périphériques bloc et caractère, et la notation `surveillance[97]`.
- **Avant publication :** relecture du système fourni par un référent Linux humain et essai par
  un débutant, en chronométrant chaque étape.

## Sources

Documentation officielle Linux 6.12, consultée le 26 décembre 2026 :
[numéros de périphériques](https://docs.kernel.org/6.12/admin-guide/devices.html)
(`mmcblk0` et `watchdog`),
[interface hwmon](https://docs.kernel.org/6.12/hwmon/sysfs-interface.html) et
[pilote lm75](https://docs.kernel.org/6.12/hwmon/lm75.html). Le numéro de
`ttyAMA0` vient du code du
[pilote PL011](https://github.com/torvalds/linux/blob/v6.12/drivers/tty/serial/amba-pl011.c),
même version. Ces sources justifient l'unité, le nom du composant et les numéros ; les droits, les
groupes et les valeurs relevées sont illustratifs.

**Suite :** [PROJ-001-F02](PROJ-001-device-tree.md), lire et configurer un Device Tree.
