# LAB-001-F02 — Que puis-je taper dans ce terminal ?

**Règles acceptées, non développées · MVP · Must.** [Cahier §7.1](../Cahier_de_charge.md) ·
[Fichiers virtuels](LAB-001-systeme-fichiers.md) · [Leçons du lancement](EDU-001-couverture-mvp.md).

**LAB-001-US01.** En tant qu'apprenant, je veux repérer les fichiers de
l'exercice, lire leur contenu ou les modifier et comprendre pourquoi une
commande n'a pas eu l'effet attendu. Prérequis : le scénario de F01 est
chargé. L'utilisateur, les fichiers, les groupes et les éventuels processus
sont ceux de la fiche de l'exercice, jamais ceux de l'appareil.

## Un exemple avant les règles

Leçon 8, dans `/projet`, initialement vide : saisir `mkdir logs config`, puis
`touch config/reseau.conf`. Ces commandes réussies n'impriment rien. `ls`
permet de voir `config` et `logs` ; après `cd config`, `pwd` affiche
`/projet/config` et `ls` affiche `reseau.conf`. Rien n'est encore noté :
seul **Vérifier l'exercice** compare le travail à la consigne.

Si l'apprenant a créé un **fichier** `logs`, `mkdir logs` indique :
« `logs` existe déjà : c'est un fichier. » La première création n'est pas
annulée. Pour refaire cette manipulation, il peut choisir « Recommencer » ;
cela ne change pas ses autres exercices.

## Les dix commandes proposées

Chaque forme ci-dessous est complète pour le MVP. Les majuscules désignent
des arguments à remplacer, pas du texte à recopier. Un chemin peut être
absolu ou relatif ; les règles de `/`, `.` et `..` sont celles de F01.

| Commande et forme acceptée | Ce que l'apprenant peut observer | Leçons |
| --- | --- | --- |
| `pwd` | Affiche le chemin absolu du répertoire courant. | 7, 8 |
| `ls` ou `ls -l` | Liste uniquement les enfants directs non cachés du répertoire courant, sans descendre dans les sous-répertoires. La forme longue montre au minimum type, droits `rwx`, propriétaire, groupe et nom ; pas de dates inventées. | 7, 8, 10, 13 |
| `cd RÉPERTOIRE` | Change le répertoire courant si le chemin est traversable. Un refus laisse au même endroit. Pas de répertoire personnel implicite. | 7, 8, 13 |
| `mkdir CHEMIN…` | Crée un ou plusieurs répertoires. Le parent doit exister ; un nom déjà pris n'est pas remplacé. | 8 |
| `touch CHEMIN…` | Crée des fichiers vides. Sur un fichier existant, réussit si l'élève en est propriétaire **ou** a le droit d'y écrire ; le contenu reste intact. Sinon, refus de droits. Sur un répertoire : « Ici, `touch` sert aux fichiers ordinaires. » Le simulateur ne modélise pas les horodatages de Linux. | 8 |
| `cat FICHIER` | Affiche le texte du fichier sans le modifier. Un fichier vide est une lecture réussie, pas une erreur. | 9, 13, 21 |
| `grep -F MOT FICHIER` | Affiche les lignes qui contiennent le texte littéral, en respectant la casse et l'ordre du fichier. Sans correspondance : sortie vide et indication pédagogique « Aucune ligne correspondante », distincte de « Fichier introuvable ». | 9, 14, 21 |
| `find RÉPERTOIRE -name NOM` | Cherche à partir de ce répertoire, point de départ inclus, par nom exact et sensible à la casse. Les résultats gardent le préfixe saisi (`./` pour les enfants de `.`) ; leur ordre n'est pas noté. Pas de motifs génériques au MVP. | 9 |
| `chmod MODE CHEMIN` | Le propriétaire peut changer les neuf bits de droits. `MODE` a exactement trois chiffres de `0` à `7`. Propriétaire, groupe et contenu ne changent pas. `ls -l` permet de relire le résultat. | 10 |
| `ps` | Affiche une liste fictive fournie par le scénario, identifiée comme telle : `PID` (identifiant) et `COMMAND` (commande). Ces deux colonnes sont un choix pédagogique, pas le format garanti de `ps` sur une carte. Aucun signal n'est envoyé. | 11 |

Pour la leçon 13, les fiches sont des **relevés texte** (par exemple
`/extraits/dev.txt` consultable avec `cat`), pas des fichiers de périphériques.
Les noms de `/dev`, `/proc` et `/sys` dans ces relevés désignent la carte
illustrée. Le type affiché par `ls -l` pour la fiche est celui d'un fichier
texte, pas celui du périphérique qui y est décrit.
Pour la leçon 21, la consigne donne le nom `.config` : `ls` le
masque mais `grep -F CONFIG_I2C .config` peut le lire. On cherche une
chaîne de caractères ; une ligne commentée ou une option plus longue peut
aussi la contenir. C'est à l'apprenant d'interpréter la ligne entière.

## Exécution, erreurs et droits

- Le terminal accepte une commande par envoi. Des espaces ou tabulations
  séparent les mots. Une saisie vide ne produit aucun effet. Les noms du
  scénario et les arguments des exercices sont des mots simples, sans
  espaces. Pas de guillemets, de script, de redirection, de tube ou
  d'expansion de shell. La ligne entière est validée **avant** toute action :
  commande, nombre d'arguments, positions des options et syntaxe. Un
  chemin ou nom contenant `*`, `?` ou `[` est refusé avec l'indication
  « Donnez un nom exact » ; ces caractères ne sont pas des motifs pris en
  charge. Un argument commençant par `-` n'est pas un nom de fichier nu ; `./-notes`
  peut désigner le fichier. Jamais de repli vers un interpréteur réel.
- Une forme inconnue ne change rien. Nommer ce qui a été refusé et donner un
  exemple accepté : « Ici, utilisez `ls` ou `ls -l` pour lister le répertoire
  courant. » Cela ne signifie pas que l'autre forme est invalide sous Linux.
  Une erreur de frappe, une sortie vide ou une lecture réussie n'est ni un
  échec d'exercice ni une réussite enregistrée.
- Pour une ligne valide à plusieurs chemins (`mkdir`, `touch`), traiter les
  cibles de gauche à droite. Une erreur sur une cible est nommée ; les
  suivantes sont quand même traitées et les créations réussies restent.
  À distinguer d'une option non reconnue : dans ce cas rien n'est créé,
  même si l'option suit un premier chemin valide.
- Pour les droits, choisir **une** classe : propriétaire si c'est son
  fichier, sinon groupe s'il en est membre, sinon autres. Il faut `x` pour
  traverser un répertoire, `r` pour en lister les noms, `r` sur le fichier
  pour le lire, `w` et `x` sur le parent pour créer. La lecture des détails
  de `ls -l` et la descente de `find` nécessitent aussi la traversée.
  Signaler un sous-répertoire inaccessible sans en révéler les descendants ;
  poursuivre sur les branches accessibles. L'exercice n'utilise pas de
  privilèges administrateur. Dans **tout** scénario, les créations
  appartiennent à l'utilisateur simulé et à son groupe principal, écrit dans le départ (DEC-061 ; ici
  `eleve:eleve`), droits `755` pour un répertoire, `644` pour un fichier.
  Ce sont des conventions de simulation, pas des valeurs universelles de Linux.
- **Sortie trop longue (DEC-061).** Une sortie compte au plus 65 536 caractères
  (points de code Unicode). Au-delà, rien n'est affiché en partie : le bilan dit
  qu'elle est trop longue pour être affichée ici, sans la confondre avec une absence
  de résultat. L'état ne change pas. Les fins de ligne comptent, chacune pour un
  caractère (DEC-062). Une liste ou un résultat de recherche termine chaque ligne, la
  dernière comprise ; `cat` rend le texte du fichier tel quel.
- À 360 px et au clavier, la commande saisie, la sortie et l'explication
  portent des libellés distincts. Un bilan pédagogique, séparé de la sortie,
  est visible et annoncé une fois **par envoi non vide**, même répété :
  « Répertoire créé », nouveau chemin après `cd`, « Fichier vide »,
  « Aucune correspondance » ou cause du refus. Pour plusieurs cibles,
  résumer les créations et nommer celles refusées. Pour une longue sortie,
  annoncer sa disponibilité, pas toutes ses lignes. Après Entrée, le focus reste dans
  la saisie (bouton « Envoyer » : DEC-013) ; la sortie se consulte au clavier sans perdre le texte en cours.
  Les lignes longues défilent dans leur zone ou passent à la ligne, sans
  tronquer le chemin ni élargir la page. Si le scénario est en cache,
  les commandes fonctionnent hors ligne et sans sauvegarde. Sans le scénario,
  ne pas simuler une liste vide ; proposer le retour à la leçon (F01).

## Recette future

Traçabilité : `LAB-001` → `LAB-001-F02` → `LAB-001-US01`. Le premier cas
reprend l'ID déjà inscrit dans la WBS. Ces essais restent à exécuter dans
le futur simulateur, pas dans un terminal de développement.

| Tâche | Test | État initial → action → résultat observable |
| --- | --- | --- |
| LAB-001-T01 : spécifier `ls` | TEST-LAB-001-01 | Dans `/projet` contenant `.config`, `notes` et `logs/jour` → `ls` → `notes` et `logs`, ni `.config` ni `jour`. Essayer `ls -R` → formes acceptées indiquées, état inchangé. |
| LAB-001-T09 : manipuler les fichiers | TEST-LAB-001-09 | Départ leçon 8 → effectuer les quatre premières commandes de l'exemple jusqu'à `cd config`, puis `pwd`, `ls` et `cat reseau.conf` → chemin et nom attendus, lecture vide sans erreur ni validation automatique. |
| LAB-001-T09 | TEST-LAB-001-10 | `logs` existe comme fichier → `mkdir a logs b` → `a` et `b` créés, erreur sur `logs` resté fichier. Puis `mkdir c -p d` → option refusée ; ni `c` ni `d` créés. |
| LAB-001-T09 | TEST-LAB-001-11 | Dans `/projet` inscriptible, `notes` appartient à `eleve` en `444` et contient `bonjour` → `touch notes copie` puis `cat notes` → `notes` garde son texte et ses droits ; `copie` est vide, `eleve:eleve`, en `644`. Sur le fichier d'un autre propriétaire : refus en `444`, succès en `666`. Sur un répertoire : limite du simulateur expliquée. `cd notes` → refus, `pwd` inchangé. |
| LAB-001-T10 : exploiter les lectures | TEST-LAB-001-12 | Journal lisible avec deux lignes `ERREUR` séparées par une ligne `INFO` → `grep -F ERREUR journal` → les deux lignes, dans l'ordre. Chercher `ABSENT`, puis lire un fichier manquant → aucune correspondance puis erreur distincte. |
| LAB-001-T10 | TEST-LAB-001-13 | Depuis `/projet`, `a/reglage` et `b/reglage` accessibles, `b/Reglage` aussi → `find . -name reglage` → `./a/reglage` et `./b/reglage` uniquement. `find . -name *.conf` → indication de donner un nom exact, état intact. |
| LAB-001-T09 | TEST-LAB-001-14 | `notes` appartient à `eleve:eleve`, droits `644` → `chmod 640 notes` puis `ls -l` → `-rw-r-----`, mêmes propriétaire et groupe. `chmod 648 notes` ou changement d'un fichier appartenant à un autre utilisateur → refus, droits inchangés. |
| LAB-001-T10 | TEST-LAB-001-15 | Scénario en cache hors ligne, processus fictif `42 capteur` fourni → `ps` → la ligne figure dans la liste dont le libellé « fictive » est visible et lu. `ip` ou `rm notes` → commande non simulée, état intact ; aucun accès réseau ou hôte. |
| LAB-001-T11 : rendre le retour lisible | TEST-LAB-001-16 | Au clavier à 360 px avec lecteur d'écran → créer un répertoire, lire un fichier vide, chercher sans correspondance, saisir deux fois une forme refusée → bilans distincts de la sortie, chacun annoncé une fois, y compris le refus répété. Lire un fichier long → focus dans la saisie ; parcourir la sortie puis revenir à la saisie au clavier, sans élargir la page ni perdre le brouillon. Recharger → départ de F01, aucune commande rejouée. |
| LAB-001-T10 | TEST-LAB-001-53 | Utilisateur `eleve`, groupes `capteurs` puis `eleve`, groupe principal `eleve`, répertoire courant `eleve:capteurs` en `755` → `mkdir logs`, `touch notes`, puis `ls -l` → les deux en `eleve eleve`, ni premier groupe de la liste ni groupe du parent. Fichier de 65 536 caractères sans fin de ligne → `cat` → texte entier. Répertoire de 1 000 fichiers aux noms de 100 caractères → `ls` → bilan « trop longue pour être affichée », aucune sortie partielle, état inchangé (DEC-061). |
| LAB-001-T10 | TEST-LAB-001-57 | 500 fichiers `note`, chacun dans un répertoire au nom long, et `find . -name note`. Chemins affichés : 65 036 caractères, plus 500 fins de ligne, soit 65 536 → tout est affiché. Chemins : 65 037 caractères, soit 65 537 avec les fins de ligne → « trop longue pour être affichée », aucune sortie partielle, état inchangé (DEC-062). |
| LAB-001-T10 | TEST-LAB-001-17 | Dans `/extraits`, le relevé `dev.txt` décrit un périphérique de la carte fictive → `cat dev.txt` puis `ls -l` → le premier affiche le relevé fourni ; le second identifie `dev.txt` comme fichier ordinaire (`-`), pas comme périphérique. |

**Acquis du cadrage :** arborescence virtuelle par exercice, vérification de
l'état plutôt que du texte tapé et terminal utilisable hors ligne si chargé.
**Décidé (DEC-016) :** garder ces dix commandes et ces seules formes pour les huit
leçons. `ip` est reportée avec le réseau ; `rm` reste exclue afin que le
conseil « Recommencer » de la leçon 8 reste exact. Un besoin de réparer un
fichier sans recommencer justifierait de rouvrir ce choix.

**Suite :** `LAB-001-F03` pour le prompt, l'historique et l'aide ; `F04` pour
les critères de réussite. Les sorties ci-dessus sont illustratives ; pour
comparer avec des outils réels : [GNU Coreutils](https://www.gnu.org/software/coreutils/manual/coreutils.html),
[GNU Grep](https://www.gnu.org/software/grep/manual/grep.html) et
[GNU Findutils](https://www.gnu.org/software/findutils/manual/html_mono/find.html).

**Revue spécialisée.** `ela-terminal-simule` et `ela-linux-utilisateur` ont
fait préciser les droits des créations, `touch` sur un fichier en lecture
seule, les chemins affichés par `find` et les relevés texte de la leçon 13.
`ela-accessibilite` a demandé de distinguer l'absence de sortie d'une erreur,
y compris sans la vue. Ces points ont été revérifiés sur la spécification ;
l'essai au clavier et au lecteur d'écran reste à faire sur le futur produit.
