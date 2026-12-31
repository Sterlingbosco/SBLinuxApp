# EDU-002-F01 — Plans du module Commandes Linux

Phase documentaire 7 · **Plans proposés, pas huit cours prêts à publier**.
[Référentiel](referentiel-mvp.md) · [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Couverture DEC-006](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-couverture-mvp.md) ·
[Format de leçon](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md) ·
[Commandes du terminal simulé](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-commandes.md).

**Public.** Débutant Linux, niveau 1 ; ni compte, carte ni installation requis. Savoir lire un chemin
s'apprend ici.
**Acteur.** L'auteur prépare le scénario fictif, les critères et les corrections ; le lecteur travaille dans
le terminal simulé ou sur des documents.
**Déclencheur.** Préparer les huit leçons, sous `EDU-002-F01` / `EDU-002-US01`.
**Données.** Arborescences, listes de processus et journaux fictifs à écrire, relevés texte, questions.
**But.** Se repérer, lire et modifier un petit système fictif, puis y repérer un processus, un périphérique
et une panne. Aucune commande n'est exécutée sur l'appareil du lecteur ni sur une carte.

Les repères 07 à 14 et O1/O2 sont locaux à ce plan. Les intentions de quiz ne sont pas des énoncés rédigés :
avant publication, écrire chaque énoncé, ses choix et une phrase par mauvais choix, puis les faire relire. Une question
qui demande une valeur ou une association a aussi au moins une erreur prévue (DEC-012).
L'essai débutant et la relecture humaine Linux du témoin restent à réaliser avant la production en série.

## Cadre commun

| Repère | Type accepté | Chapitres du programme | Durée proposée |
| --- | --- | --- | --- |
| 07 | Terminal | N1.2, N1.3, N1.4 | 15 min |
| 08 | Terminal | N1.5 | 15 min |
| 09 | Terminal | N1.3, N1.5 | 20 min |
| 10 | Terminal | N1.6, N1.7 | 20 min |
| 11 | Terminal | N1.8, N1.17 | 15 min |
| 12 | Exercice | N1.10, N1.11, N1.12 | 15 min |
| 13 | Terminal | N1.13, N1.14, N1.15 | 20 min |
| 14 | Terminal | N1.16, N1.18 | 15 min |

Total proposé : **135 minutes**, dans la fourchette 120–160 du référentiel ; aucune durée n'est mesurée.
Sept leçons utilisent le terminal simulé ; la leçon 12 porte sur un script fourni, sans terminal.
L'ordre affiché reste cours → exercice → quiz → résumé → sources → suite (DEC-057).
Chaque quiz a trois intentions couvrant O1 et O2 ; au seuil commun, les trois réponses doivent être justes.
Les dix commandes et leurs seules formes sont celles de LAB-001-F02 (DEC-016) : `pwd`, `ls`, `ls -l`, `cd`,
`mkdir`, `touch`, `cat`, `grep -F`, `find … -name`, `chmod`, `ps`. Aucune autre commande n'est enseignée
comme disponible. `rm` et `kill` en sont absentes : une réparation impossible justifie « Recommencer ».

Règles reprises sans changement :
- Le critère porte sur l'état final ou sur un champ placé après le terminal, jamais sur les commandes tapées
  ([LAB-001-F04](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-verification.md)). `cat`, `grep`, `find`, `ls` et `ps`
  ne laissent pas de trace : la réponse se saisit dans un champ.
- Les créations appartiennent à l'utilisateur simulé et à son groupe principal, `755` pour un répertoire,
  `644` pour un fichier. Ce sont des conventions de simulation, pas des valeurs universelles.
- La liste de `ps` est fictive et porte cette mention. Les relevés de `/dev`, `/proc` et `/sys` sont des
  fichiers texte, pas des périphériques. `ls -l` les affiche comme fichiers ordinaires.
- La page d'une leçon de type Terminal porte « Terminal simulé ». Le mot « fictif » est visible et lu.
- Recommencer, recharger ou consulter le corrigé suivent
  [EDU-002-F03](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-exercice.md) et
  [LAB-001-F05](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-reinitialisation.md). Une réussite enregistrée n'est jamais
  retirée.
- Réussite, consultation du corrigé et panne technique suivent EDU-002-F02, F03 et F05. Ces plans ne les
  redéfinissent pas : une commande refusée n'est ni une erreur prévue d'exercice ni une réponse fausse.

Les scénarios de ces leçons sont distincts du système du
[projet 1](../02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-decouverte-systeme.md), qui réutilise ces méthodes
sur un autre jeu de fichiers. Les noms déjà utilisés par ce projet ne sont donc pas recopiés ici.
Tout dessin à produire est original et fixe, avec sa description textuelle. Les commandes se saisissent au
clavier ; aucune action ne dépend du survol, de la couleur ou d'un glisser-déposer.

## 07 — Se repérer dans l'arborescence

**O1.** Se placer dans un répertoire demandé d'une arborescence fictive.
**O2.** Dire ce que désigne un chemin relatif ou absolu par rapport au répertoire courant.
**Prérequis conseillés :** aucun. Le cours définit terminal, invite, répertoire courant et chemin.

**Situation et déroulé à préparer.**
1. Partir du boîtier de surveillance : il faut retrouver le répertoire qui contient les réglages de son application.
2. Présenter le terminal simulé, l'invite, l'envoi d'une ligne et la différence entre sortie et bilan.
   Renvoyer à l'aide du terminal, qui n'est pas une onzième commande.
3. Définir la racine `/`, le répertoire courant, `.` et `..`, un chemin absolu et un chemin relatif.
4. Introduire `pwd`, `ls` et `cd`. Préciser que `ls` ne montre que les enfants directs et masque les noms
   qui commencent par `.` ; que `cd` sans succès laisse au même endroit ; que l'invite montre le chemin atteint.
5. Schéma à produire : un petit arbre avec `/var/log/archives` et `/usr/bin`, repris au quiz, le répertoire courant
   signalé et deux chemins vers le même répertoire.
   Description : un chemin part de `/` ou du répertoire courant ; `..` remonte d'un niveau ; à la racine,
   `..` reste à la racine.

**Manipulation/exercice.** Départ : `/`, avec `projet/config/` et `projet/logs/`, comme le prévoit déjà
TEST-LAB-001-32. Consigne : « Placez-vous dans le répertoire `config` du projet. » Un critère : le répertoire
courant est `/projet/config`. Erreur prévue : rester dans `/projet`, que le message nomme sans donner la suite.
Indice : « Un chemin relatif part du répertoire courant. Où êtes-vous, et que montre `ls` ? » Corrigé à rédiger :
`cd projet`, puis `cd config`, puis `pwd` pour confirmer ; `cd /projet/config` donne le même résultat.
Recommander `pwd` pour vérifier sans compter sur l'invite.
Le chemin absolu du répertoire des programmes, `/usr/bin`, est évalué au quiz et non dans un champ :
le contrat de vérification ne prévoit de champ que pour les leçons 9, 10, 11, 13, 14 et 21. Ajouter la leçon 7
à cette liste serait un arbitrage du mainteneur, non une décision de ce plan.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Associer `pwd`, `ls` et `cd` à leur effet | O1 | Afficher le chemin courant, lister les enfants directs, changer de répertoire |
| Depuis `/var/log/archives`, dire ce que désigne `..` | O2 | `/var/log` : le parent du répertoire courant |
| Choisir le chemin absolu du répertoire des programmes parmi `usr/bin`, `./usr/bin` et `/usr/bin` | O2 | `/usr/bin` : il part de la racine ; les deux autres partent du répertoire courant |

**Résumé/suite.** Chemin, courant, `.` et `..` ; 08 si publiée.

## 08 — Créer une arborescence

**O1.** Créer un répertoire et un fichier vide aux endroits demandés.
**O2.** Expliquer pourquoi une création ratée impose parfois de recommencer.
**Prérequis conseillés :** 07. Définir fichier vide et parent avant l'exercice.

Le contenu de cette leçon est déjà fixé par les fiches acceptées ; le plan le reprend sans le modifier :
- Départ `/projet`, vide. Consigne : créer un répertoire `logs` et, dans un répertoire `config`, un fichier
  vide `reseau.conf`. Critères : `/projet/logs` est un répertoire ; `/projet/config/reseau.conf` est un
  fichier vide.
- Déroulé à préparer : ce que font `mkdir` et `touch` ; une commande réussie peut ne rien afficher ;
  un parent doit exister avant ce qu'il contient ; une ligne à plusieurs cibles traite celles-ci de gauche
  à droite. Mentionner que `touch` ne modèle ici aucune date.
- Erreurs prévues : un fichier à la place d'un répertoire, `logs` ou `config` ; des majuscules, `Logs` ou `Config` ;
  `reseau.conf` créé dans `/projet`. Pour la première, le message propose « Recommencer », faute de commande pour
  supprimer. Le cours ajoute qu'un vrai Linux permet de supprimer ou de renommer un fichier. Une erreur non prévue,
  par exemple un fichier `log` seul, renvoie au passage à relire.
- Deux indices déjà décrits : l'un oriente, l'autre donne le rôle de chaque commande.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Associer `mkdir` et `touch` à leur effet | O1 | Créer un répertoire, créer un fichier vide |
| Choisir ce qui se passe si `config` n'existe pas encore | O1 | Le fichier ne peut pas être créé : son parent manque ; créer `config` d'abord |
| Choisir la suite après un fichier `logs` mal créé | O2 | Recommencer l'exercice : aucune commande disponible ne supprime, et l'état de départ ne contient pas ce fichier |

**Résumé/suite.** Deux commandes de création et rôle du parent ; 09 si publiée.

## 09 — Lire et rechercher

**O1.** Retrouver un fichier par son nom et lire son contenu.
**O2.** Extraire la valeur d'un réglage en distinguant les lignes qui la mentionnent.
**Prérequis conseillés :** 07, 08. Définir ligne, réglage et ligne de commentaire.

**Situation et déroulé à préparer.**
1. Reprendre le boîtier : un réglage doit être vérifié avant une intervention.
2. `cat` affiche le texte d'un fichier ; un fichier vide se lit sans erreur. `grep -F MOT FICHIER` affiche
   les lignes qui contiennent le texte, en respectant la casse et l'ordre. Sans correspondance, l'indication
   « Aucune ligne correspondante » n'est pas une erreur de fichier. Dans ce fichier de réglages, une ligne
   qui commence par `#` est un commentaire : ce n'est pas un réglage en vigueur.
3. `find RÉPERTOIRE -name NOM` cherche un nom exact à partir d'un répertoire. Les résultats gardent le
   préfixe saisi ; l'ordre des résultats n'est pas noté ; les motifs génériques ne sont pas acceptés.
4. Montrer qu'une commande de lecture ne change rien : la réponse se saisit dans un champ après le terminal.
5. Schéma à produire : les trois commandes et ce qu'elles affichent, sans arborescence décorative.

**Manipulation/exercice.** Départ : `/projet`, avec `a/reseau.conf` et `b/reseau.conf`.
Le premier contient `intervalle=30` et une ligne commentée `# ancien intervalle=10` ; le second, `intervalle=60`.
Consigne : « Trouvez le fichier `reseau.conf` qui se trouve dans `a`, puis donnez l'intervalle en vigueur. »
Un critère : le champ, de type valeur, contient `30`. Erreurs prévues : `10`, pris sur la ligne commentée ;
`60`, lu dans le fichier de `b`.
Indice : « Une ligne qui commence par `#` n'est pas un réglage actif. »
Corrigé à rédiger : `find . -name reseau.conf`, puis `cat a/reseau.conf`, en expliquant la lecture de la ligne.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Associer `cat`, `grep -F` et `find` à ce qu'ils affichent | O1 | Contenu d'un fichier, lignes contenant un texte, chemins d'un nom exact |
| Choisir ce que signifie « Aucune ligne correspondante » | O1 | Le texte n'est dans aucune ligne du fichier lu ; ce n'est pas un fichier introuvable |
| Choisir ce que produit `find . -name *.conf` dans ce terminal | O2 | Le simulateur demande un nom exact ; les motifs génériques ne sont pas pris en charge ici |

**Résumé/suite.** Lire, filtrer, localiser, puis répondre dans un champ ; 10 si publiée.
Cette leçon est conseillée avant la 21.

## 10 — Qui peut lire ce fichier ?

**O1.** Lire les droits d'un fichier et dire qui peut le lire, le modifier ou le parcourir.
**O2.** Fixer les neuf droits demandés avec `chmod` et relire le résultat.
**Prérequis conseillés :** 09. Définir propriétaire, groupe, autres et droit avant `ls -l`.

**Situation et déroulé à préparer.**
1. Sur le boîtier, un fichier de mesures est ouvert à tous. Le groupe `capteurs` doit seulement le lire, et les
   autres n'ont pas à y accéder.
2. Présenter les trois classes de droits et les trois droits `r`, `w`, `x`. L'ordre des classes est celui
   de `ls -l` : propriétaire, groupe, autres. Les droits d'un répertoire ne se confondent pas avec ceux
   de son contenu.
3. Expliquer la lecture d'une ligne de `ls -l` : type, droits, propriétaire, groupe, nom.
4. `chmod MODE CHEMIN` fixe neuf droits avec trois chiffres de `0` à `7`. Seuls le propriétaire et
   l'administrateur peuvent changer les droits ; l'exercice n'utilise aucun privilège administrateur. Le
   propriétaire et le groupe ne changent pas. Le terminal refuse un mode qui n'a pas exactement trois chiffres.
   Représenter chaque chiffre par ses trois droits dans un tableau.
5. Rappeler qu'une classe s'applique une seule fois : la sienne si l'on est propriétaire, sinon celle du groupe,
   sinon celle des autres.

**Manipulation/exercice.** L'exercice est déjà fixé par
[LAB-001-F04](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-verification.md) ; le plan le reprend sans le modifier.
Départ : utilisateur `eleve`, dans `/projet`, membre des groupes `eleve` et `capteurs`, ce que la page indique ;
`mesures.txt`, à `eleve:capteurs`, droits `666`. Consigne : « Vous pouvez lire et modifier ce fichier ; le groupe
peut seulement le lire ; les autres n'ont aucun droit. Personne ne peut l'exécuter. » Un critère : les neuf droits
sont exactement `640`. Erreurs prévues, dans cet ordre : droits en trop des autres, du groupe, puis du
propriétaire ; ensuite, droits manquants. Par exemple, `777`, `660` et `600` ont chacun leur message. Indice :
« Lisez `ls -l` après votre changement : la ligne montre les droits obtenus. » Corrigé à rédiger : `chmod 640
mesures.txt`, puis `ls -l`, avec la lecture des neuf caractères.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Lire une ligne de `ls -l` et dire qui peut lire le fichier | O1 | Propriétaire, groupe ou autres selon les trois blocs ; `r` suffit pour lire |
| Choisir les droits d'un fichier dont le groupe peut lire sans écrire | O2 | `r` sans `w` pour le groupe ; les autres classes suivent la consigne |
| Choisir ce que change `chmod 777` sur un fichier demandé en `640` | O2 | Les droits sont comparés en entier : la demande n'est pas satisfaite, même si le groupe peut lire |

**Résumé/suite.** Trois classes, trois droits, relire après modification ; 11 si publiée.

## 11 — Processus et signaux

**O1.** Retrouver un processus dans une liste fictive à partir de son PID ou de son nom.
**O2.** Expliquer le rôle du premier processus et ce qu'est un signal, sans en envoyer.
**Prérequis conseillés :** 07. Définir programme, processus et identifiant avant la liste.

**Situation et déroulé à préparer.**
1. Le boîtier relance son application : il faut savoir laquelle tourne maintenant.
2. Un processus est un programme en cours d'exécution ; un même programme peut être lancé plusieurs fois.
   Le PID est un nombre attribué par le système, qui peut changer à chaque lancement.
3. `ps` affiche ici une liste fictive à deux colonnes, `PID` et `COMMAND`. Cette présentation est un choix
   pédagogique, pas le format garanti sur une carte. Les processus du noyau n'y figurent pas.
4. Le processus de PID 1 est le premier lancé par le noyau ; son nom dépend du système. Il prend en charge la
   suite du démarrage. Ne pas demander de retenir un nom.
5. Un signal est une notification envoyée à un processus, par exemple pour lui demander de s'arrêter.
   L'envoi d'un signal n'est pas simulé dans ce terminal ; l'expliquer sans le montrer.

**Manipulation/exercice.** Départ : `/`, liste fictive écrite pour cette leçon : un processus de PID 1
sous un nom propre à cette leçon, différent de celui du projet 1, un service de journal et une application
nommée autrement que dans le projet, à un PID supérieur. Consigne : « Donnez le nom du processus de PID 1, puis le PID
actuel de l'application. » Deux critères, un par champ : le nom est un texte court, le PID une valeur. Erreurs
prévues : donner le PID d'un autre processus de la liste ; écrire un nombre dans le champ du nom. Indice :
« La première colonne est le nombre, la seconde le nom. »
Corrigé à rédiger : `ps`, puis la lecture des deux colonnes.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Associer `PID` et `COMMAND` à leur contenu | O1 | Un nombre qui identifie le processus ; le nom du programme lancé |
| Choisir ce qu'on peut conclure d'un PID relevé la veille | O2 | Rien de certain sur maintenant : le processus a pu être relancé avec un autre PID |
| Choisir ce que fait le processus de PID 1 | O2 | Il est lancé en premier par le noyau et prend en charge la suite du démarrage ; envoyer un signal n'est pas montré ici |

**Résumé/suite.** Processus, PID, premier processus, signal décrit ; 12 si publiée.

## 12 — Lire un premier script

**O1.** Dire quel programme lit un script d'après sa première ligne.
**O2.** Prédire ce qu'affiche un court script fourni, ligne par ligne.
**Prérequis conseillés :** aucun terminal requis ; 07 à 09 conseillées. Définir script, interpréteur,
variable et commentaire.

**Situation et déroulé à préparer.**
1. Sur le boîtier, un petit script salue l'opérateur au lancement ; on veut prévoir son affichage avant de
   le lancer. Aucun script n'est exécuté par le site.
2. Un script est un fichier de commandes ; sa première ligne commençant par `#!` indique le programme qui
   le lit. Une ligne commençant par `#` est un commentaire et ne s'affiche pas.
3. Une variable garde une valeur ; `$` permet de lire sa valeur dans une ligne. Une variable exportée devient
   une variable d'environnement, transmise aux programmes lancés depuis le shell.
4. Présenter un script original de quatre lignes, écrit pour le cours, et dérouler son effet ligne par ligne.
5. Schéma à produire : le script à gauche, l'affichage attendu à droite. Description : chaque ligne utile
   produit une ligne d'affichage ; les commentaires et les lignes vides n'en produisent pas.

**Manipulation/exercice.** Départ : un script affiché, interpréteur indiqué, sans terminal.
Consigne : « Choisissez l'affichage exact de ce script, puis donnez la valeur de la variable après sa
dernière affectation. » Deux critères : le choix de l'affichage ; la valeur, saisie dans un champ de
forme texte pour que le nom de la variable y soit une réponse fausse, pas une saisie refusée. Erreurs prévues : choisir
un affichage qui inclut le commentaire ; donner le nom de la variable au lieu de sa valeur. Indice :
« Seules les commandes produisent un affichage. » Corrigé à rédiger : le déroulé ligne à ligne et l'affichage.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Associer `#!`, `#` et `$` à leur rôle | O1 | Indiquer l'interpréteur, marquer un commentaire, lire une variable |
| Choisir l'affichage d'un script de trois lignes | O2 | Les seules lignes de commande, avec la commande d'affichage définie dans le cours ; ni le commentaire ni le texte des guillemets ne s'affichent, et les variables montrent leur valeur |
| Choisir ce qu'apporte l'exportation d'une variable | O2 | Elle est transmise aux programmes lancés depuis le shell ; elle ne modifie pas le script lui-même |

**Résumé/suite.** Lire un script avant de le lancer ; l'écriture de scripts reste reportée ; 13 si publiée.

## 13 — Ce que le noyau laisse voir

**O1.** Distinguer un périphérique bloc d'un périphérique caractère dans un relevé.
**O2.** Dire où le noyau expose une information et l'utiliser sans toucher au matériel.
**Prérequis conseillés :** 09, et la leçon 4 pour `hwmon`. Définir périphérique, pilote et relevé.

**Situation et déroulé à préparer.**
1. Une maintenance demande d'identifier le stockage, la mémoire et la température du boîtier, sans ouvrir le boîtier.
2. `/dev` contient des entrées qui désignent des périphériques ; la première lettre de la ligne de `ls -l`
   distingue bloc (`b`) et caractère (`c`). `/proc` expose des informations sur les processus et le noyau ;
   `/sys` expose des réglages et des valeurs fournis par les pilotes.
3. Dans ce terminal, ces répertoires n'existent pas : des relevés texte en sont copiés sous `/extraits`.
   `ls -l` les montre comme fichiers ordinaires, car ce sont des fichiers texte.
4. Relier à la leçon 4 : la valeur de température est lue sous `/sys`, fournie par le pilote dans le noyau.
5. Schéma à produire : matériel à gauche, noyau au centre avec le pilote, programmes à droite, et les trois
   répertoires nommés à leur place. Description : le programme lit une valeur que le noyau expose ; il ne
   dialogue pas directement avec le composant.

**Manipulation/exercice.** Départ : `/`, avec `/extraits/peripheriques.txt`, `/extraits/proc.txt` et
`/extraits/capteur.txt`, copies inventées de `/dev`, `/proc` et `/sys`, écrites pour cette leçon. Consigne :
« Nommez le périphérique de stockage. Donnez la mémoire totale en kio, puis la valeur du capteur en degrés
Celsius. » L'extrait de `/proc` donne la mémoire totale et la mémoire disponible ; sa légende explique l'unité : 1
kio vaut 1 024 octets, et `/proc` l'écrit `kB`. Trois critères, un par champ. Erreurs prévues : choisir un
périphérique caractère ; donner la mémoire disponible ; donner la valeur brute en millièmes. Indice : « Lisez la
légende du relevé avant ses lignes. » Corrigé à rédiger : `cat` sur chacun des trois relevés, puis la lecture de la
première lettre et de l'unité.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Associer `/dev`, `/proc` et `/sys` à leur rôle | O2 | Entrées de périphériques, informations sur processus et noyau, valeurs et réglages exposés par les pilotes |
| Choisir le type d'un périphérique noté `b` dans un relevé | O1 | Un périphérique bloc, comme un stockage ; un caractère se note `c` |
| Choisir ce que lit un programme qui ouvre un fichier sous `/sys` | O2 | Une valeur exposée par le noyau, pas un composant accessible directement |

**Résumé/suite.** Trois répertoires, deux types de périphériques ; 14 si publiée.

## 14 — Retrouver une panne dans un journal

**O1.** Filtrer un journal exporté et nommer le service en échec.
**O2.** Lire une ligne de journal et dire qui a écrit le message.
**Prérequis conseillés :** 09, 11. Définir journal, service et système d'init.

**Situation et déroulé à préparer.**
1. Le boîtier a redémarré après une alerte : le journal doit dire quel service a échoué.
2. Un journal enregistre des événements, chaque ligne avec une origine. Dans ce cours, une ligne d'application
   s'écrit `nom[PID]: message`, où le nombre entre crochets est le PID du processus qui a écrit la ligne.
3. `grep -F MOT FICHIER` isole les lignes utiles. Une ligne où le système d'init signale l'échec d'un service
   nomme ce service ; le système d'init n'est pas lui-même le programme en panne.
4. Rappeler les niveaux de gravité employés par le journal fourni, sans généraliser leur orthographe.
5. Schéma à produire : le journal, la commande de filtre et la ligne retenue. Description : le filtre
   réduit les lignes ; la lecture de la ligne donne le service, pas la commande.

**Manipulation/exercice.** Départ : `/`, avec `/var/log/systeme.txt`, écrit pour cette leçon et différent de
celui du projet. Le système d'init y est nommé `systemd`, avec le PID 1.
L'alerte est une ligne écrite par une autre application. Consigne : « Nommez le service en échec, puis le PID du
processus qui a écrit la ligne marquée ALERTE. »
Deux critères, un par champ. Réponses acceptées pour le service : `sshd` et `sshd.service`. Erreurs prévues :
donner `systemd` ; donner `1`, le PID de `systemd`, au lieu de celui de l'alerte.
Indice : « Le système d'init parle du service ; il n'est pas le service. » Corrigé à rédiger : `grep -F` sur le
mot utile, puis la lecture des lignes, avec la différence entre ligne sans correspondance et fichier introuvable.

| Quiz à préparer | Cible | Réponse et raisonnement à développer |
| --- | --- | --- |
| Associer une ligne de journal à son auteur | O2 | Le nom avant les crochets ; le nombre entre crochets est son PID |
| Choisir ce qu'indique une ligne où le système d'init signale l'échec d'un service | O1 | Le service nommé a échoué ; le système d'init rapporte l'échec |
| Choisir la différence entre « Aucune ligne correspondante » et « Fichier introuvable » | O1 | Le texte cherché n'est pas dans le fichier lu ; le fichier n'a pas pu être ouvert |

**Résumé/suite.** Filtrer, puis lire l'origine et le sens d'une ligne ; projet 1 conseillé s'il est publié.

## Sources et vérifications à compléter

Les pages relèvent des ressources prévues par [EDU-001-F03](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md),
sauf mention contraire. Aucune fiche de ressource n'est créée ni approuvée dans ce lot.

| Source primaire proposée | Apport aux plans | État de préparation |
| --- | --- | --- |
| [GNU Coreutils](https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html) | Droits et `chmod` en 10 | Délai de lecture automatique dépassé ; aucune ouverture humaine constatée |
| [Manuel Bash](https://www.gnu.org/software/bash/manual/bash.html) | `cd`, scripts, variables en 07 et 12 | Délai dépassé ; à ouvrir |
| [GNU Findutils](https://www.gnu.org/software/findutils/manual/html_mono/find.html) et [GNU Grep](https://www.gnu.org/software/grep/manual/grep.html) | `find -name`, `grep -F` en 09 et 14 | Délai dépassé pour les deux ; à ouvrir |
| [Pages de manuel : `ps`](https://man7.org/linux/man-pages/man1/ps.1.html), [signaux](https://man7.org/linux/man-pages/man7/signal.7.html), [`/proc`](https://man7.org/linux/man-pages/man5/proc.5.html) | Processus, signaux, `/proc` en 11 et 13 | Réponse automatique HTTP 200 ; contenu à relire par une personne |
| [Manuel `systemd`](https://www.freedesktop.org/software/systemd/man/263/systemd.html) | En 14 : `systemd` comme système d'init, avec le PID 1 | Lu par un outil le 31 décembre 2026, systemd 263 ; ressource ajoutée par DEC-062, à ouvrir par une personne |

Constats automatiques du **28 décembre 2026**, sauf systemd (31 décembre), pas contrôles humains. Les pages de manuel ne sont pas figées
par version : noter la date de consultation avant publication. Ne pas présenter ces lectures comme une
vérification des quatorze ressources. Les textes des leçons seront originaux ; aucun extrait de manuel,
de journal réel ou de visuel tiers n'est repris.

## Traçabilité et preuves futures

`EDU-002-F01` → `EDU-002-US01`, avec `LAB-001-F02` et `F04` pour les commandes et les critères.
Les tâches sont locales et proposées ; P01 à P08 décrivent la relecture et la recette à poursuivre.
Dans ce lot, seuls les décomptes, rattachements et cohérences documentaires sont contrôlés ; aucun scénario
n'est exécuté sur un cours publié, un terminal simulé ou avec un participant.

| Tâche proposée | Preuve : état initial → action → résultat attendu | Référence |
| --- | --- | --- |
| Conserver le périmètre | P01 : huit plans → comparer repères, types et chapitres → sept Terminal et un Exercice, mêmes chapitres N1 que DEC-006, aucun cours publié ajouté | EDU-001-F04 ; TEST-EDU-001-07 |
| Garder les commandes admises | P02 : chaque plan → chercher une commande ou une forme hors LAB-001-F02 → rien, hors mention explicite qu'elle est absente | LAB-001-F02 ; TEST-LAB-001-15 |
| Aligner les objectifs | P03 : O1/O2 de chaque plan → suivre la manipulation puis les trois intentions de quiz → objectifs couverts, réponse saisie pour toute lecture | EDU-002-F01/F02 ; TEST-EDU-002-06 |
| Vérifier les critères | P04 : erreur prévue de chaque exercice → la reproduire dans le futur terminal → critère non atteint avec son message ; démarche du corrigé et état de départ cohérents | LAB-001-F04 ; TEST-EDU-002-18 |
| Garder le projet transférable | P05 : scénarios des leçons 7, 9, 11, 13 et 14 → comparer au système du projet 1 → noms et valeurs distincts, méthodes enseignées, aucune réponse du projet recopiée | PROJ-001-F01 ; TEST-PROJ-001-01 |
| Relire l'accès | P06 : futur site au clavier et lecteur d'écran, 360 px puis 320 CSS px et zoom → bilans distincts de la sortie, sortie longue lisible, page non élargie | LAB-001-F02 ; TEST-LAB-001-16 |
| Traiter les limites | P07 : leçon en cache, réseau coupé et sauvegarde refusée → commande, indice et vérification disponibles ; mention « Non enregistré sur cet appareil » après une réussite | EDU-002-F03 ; TEST-EDU-002-29 |
| Préparer la publication | P08 : source non ouverte, ressource manquante ou correction absente → revue de préparation → défaut nommé et traité avant la leçon concernée | EDU-001-F03 ; TEST-EDU-002-01 |

## Relectures, arbitrages et passation

Scénarios, objectifs et durées sont proposés. Aucun identifiant, format de données ou barème n'est accepté ici. Le
contenu de la leçon 8 reprend les fiches acceptées sans changement. La ressource systemd est ajoutée (DEC-062). Un champ
de réponse en leçon 7 supposerait d'ajouter cette leçon au contrat de vérification ; ce choix n'est pas fait ici.
**Relectures :** six lectures croisées, puis quatre contre-relectures ciblées ; aucun blocage documentaire restant.

| Profil ou mandats consultés | Constats et traitement |
| --- | --- |
| `ela-terminal-simule` | Leçon 7 : un champ n'était pas prévu par le contrat de vérification ; le plan garde un seul critère, de type répertoire courant. Contre-relecture favorable, fiche acceptée non modifiée. |
| `ela-linux-utilisateur` | `chmod` présenté comme réservé au propriétaire, ce qui oubliait l'administrateur ; corrigé. Ligne de commentaire définie dans le déroulé avant l'exercice 9. Contre-relecture favorable. |
| `ela-pedagogie` | Définitions placées avant les activités, durée déclarée hypothétique, leçon 12 sans exécution ; avis favorable. Commande d'affichage du script à fixer à la rédaction. |
| `ela-projets-guides` | Noms et valeurs recopiés du projet 1 en 9, 11 et 13 ; remplacés par des valeurs propres à chaque leçon. Contre-relecture favorable : méthodes enseignées conservées. |
| `ela-quiz` | Erreurs prévues non déclenchables en 9 et 11, et commande refusée confondue avec une erreur en 10 ; corrigées. Contre-relecture favorable pour les huit plans. |
| `ela-ressources`, `ela-accessibilite`, `ela-recette`, `ela-licences` | Lectures automatiques datées et séparées des contrôles humains, ressource systemd laissée à arbitrer, huit scénarios et références existantes ; avis favorable. |

**Correction du 31 décembre 2026,** après comparaison avec `LAB-001-F04` et DEC-006 : départ et critère des leçons 7
et 10, erreurs prévues de la leçon 8, valeurs différentes en leçon 9, forme du champ en leçon 12, extrait de `/proc`
en leçon 13, alerte distincte de `systemd` en leçon 14. Écarts trouvés par `ela-exercices` ; règle des erreurs prévues
au quiz rappelée par `ela-quiz`. Contre-relecture d'`ela-exercices` favorable.

Ces avis ne valident ni les durées, ni les scénarios définitifs, ni les cours à écrire. **Base :** `f0e3fee`, plans
Introduction locaux non publiés ; conserver le découpage des lots dans une future PR. **Suite documentaire :**
[plans du module Architecture Kernel](plans-kernel.md), sept leçons ; l'essai débutant et la relecture humaine du
témoin restent requis avant les cours en série.
