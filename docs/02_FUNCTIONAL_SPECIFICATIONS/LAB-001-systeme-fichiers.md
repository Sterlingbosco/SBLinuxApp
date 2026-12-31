# LAB-001-F01 — Se repérer dans les fichiers d'un exercice

**Règles acceptées, non développées · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §7.1](../Cahier_de_charge.md) · [Exercice et indices](EDU-002-exercice.md).

**LAB-001-US02.** En tant que débutant, je veux savoir où je travaille et
retrouver ce que j'ai créé, sans modifier mon ordinateur ni un autre exercice.
Ce lot décrit l'état que les futures commandes pourront lire ou changer,
pas leur syntaxe, un interpréteur Linux ou une interface à développer.

## Leçon 8 : où est mon fichier ?

L'apprenant ouvre « Créer une arborescence ». La mention **Terminal simulé**
précède la manipulation. Le répertoire courant est `/projet`, vide. « Courant »
signifie que c'est le point de départ d'un chemin qui ne commence pas par `/`.
La racine `/` et `/projet` sont deux répertoires distincts de cet exercice.

| Chemin initial | Type | Propriétaire : groupe | Droits |
| --- | --- | --- | --- |
| `/` | Répertoire | `root:root` | `755` |
| `/projet` | Répertoire | `eleve:eleve` | `755` |

L'utilisateur simulé `eleve`, du groupe `eleve`, peut créer dans `/projet`,
pas dans `/`. S'il crée `logs` et `config` puis le fichier vide
`config/reseau.conf`, ce fichier est accessible sous
`/projet/config/reseau.conf`. S'il entre dans `config`, le même fichier
s'appelle simplement `reseau.conf`. Changer de répertoire ne déplace rien.
Le vérificateur jugera les deux éléments demandés, pas la façon d'y arriver.

## Contrat de l'arborescence

- **Départ.** L'auteur fournit la racine, le répertoire courant, les entrées
  (répertoires ou fichiers de texte, vides compris), propriétaires, groupes
  et droits. L'utilisateur et ses groupes sont précisés si les droits comptent ; son groupe
  principal est écrit dans le départ (DEC-061).
  Un nom est unique dans son parent ; `logs` et `Logs` sont distincts.
- **Limites (DEC-061).** Au plus : 1 024 entrées, racine comprise ; 32 niveaux sous
  `/` ; 4 096 caractères par chemin absolu ; 65 536 caractères par fichier ;
  1 048 576 octets pour le fichier JSON de l'activité. Un caractère est ici un point de
  code Unicode, pas un octet. Au-delà, le scénario ou la création est refusé, avec
  sa raison ; rien n'est coupé ni supprimé. Dans une commande à plusieurs cibles,
  les autres sont quand même traitées. Détail dans le
  [contrat du terminal](../06_LABS/terminal-simule.md). Ce ne sont pas des limites de Linux.
- **Chemin.** `/` désigne toujours la racine virtuelle de l'exercice. Parcourir
  les composants dans l'ordre : `.` désigne le répertoire atteint, `..` son
  parent. À la racine, `..` reste à la racine. Un composant intermédiaire
  absent, un fichier pris pour un répertoire ou un répertoire non traversable
  arrête la recherche, même si le composant suivant est `..`. Un `/` final
  exige un répertoire pour une consultation. Aucune recherche sur l'hôte.
- **Erreur compréhensible.** Pour une opération sur un seul chemin, nommer
  le chemin et la cause (absent, existe déjà, mauvais type ou droits insuffisants).
  Le répertoire courant, le contenu et les droits ne changent pas. Ainsi un
  fichier `logs` n'est pas remplacé si l'élève essaie d'en faire un répertoire.
- **Essai privé.** Chaque exercice et chaque onglet travaille sur sa propre
  copie. Vérifier un résultat ou lire un indice ne réinitialise rien.
  Recommencer ou recharger restaure le départ de l'exercice ; les réussites
  déjà enregistrées ne sont pas des fichiers du terminal et restent acquises.
- **Mode dégradé.** Hors ligne, un scénario entièrement en cache reste
  utilisable en mémoire, même sans sauvegarde. Sans scénario en cache,
  expliquer qu'une connexion est nécessaire. Un scénario incohérent (deux
  entrées au même chemin, parent absent, départ dans un fichier) ne s'ouvre
  pas : identifier l'exercice, placer le focus sur l'explication, proposer
  le retour à la leçon au clavier et ne pas
  remplacer ce scénario par un faux répertoire vide.
- **Lecture sur petit écran.** À 360 px comme au clavier, le chemin courant
  et l'erreur restent lisibles en texte. Après l'envoi d'une commande, annoncer le nouveau
  chemin ou l'erreur une seule fois, sans déplacer le focus (DEC-013).
  Tab et Maj+Tab permettent de quitter le terminal. « Recommencer » annonce
  le retour au départ et replace le focus sur la consigne, comme dans F03
  du lot EDU-002. La présentation du prompt relève de LAB-001-F03.

**Décidé pour le MVP (DEC-016) :** fichiers de texte et répertoires ordinaires
suffisent. Les extraits de `/sys` et `/proc` de la leçon 13 sont des données
illustratives fournies par l'auteur, jamais les périphériques ou processus de
l'appareil. Ni liens symboliques, ni montages, ni noyau réel ne sont simulés
par F01. Les effets précis des commandes et des droits relèvent de F02.

## Recette future

Ces cas documentaires portent sur `LAB-001` → `LAB-001-F01` →
`LAB-001-US02`. Aucun n'est un test applicatif exécuté.

| Tâche | Test | État initial → action → résultat observable |
| --- | --- | --- |
| LAB-001-T06 : ouvrir un scénario | TEST-LAB-001-02 | Leçon 8 ouverte → observer le départ → `/projet` est courant et vide ; la racine contient `projet`. Scénario avec un parent absent → pas de terminal utilisable, focus sur l'explication qui nomme l'exercice ; Tab jusqu'au retour à la leçon, puis Entrée → leçon affichée. |
| LAB-001-T07 : résoudre un chemin | TEST-LAB-001-03 | Arborescence de l'exemple créée ; `config` appartient à `eleve:eleve` avec les droits `755` et `reseau.conf` avec `644`. Depuis `/projet/config` → consulter `./reseau.conf` et `../config/reseau.conf` → même fichier vide. Depuis `/`, remonter d'un niveau → toujours `/`. |
| LAB-001-T07 | TEST-LAB-001-04 | Depuis `/projet/config`, tenter d'entrer dans `reseau.conf/..`, puis dans `absent/..` → mauvais type puis chemin absent ; le répertoire courant reste `/projet/config`. |
| LAB-001-T08 : préserver l'état | TEST-LAB-001-05 | Un fichier `logs` existe → essayer de créer le répertoire homonyme, puis un répertoire sous `/` avec `eleve` → collision puis refus de droits, sans remplacement ni création. |
| LAB-001-T08 | TEST-LAB-001-06 | Exercices A et B ouverts chacun dans un onglet, A aussi dans un troisième → créer `logs` dans les deux premiers, puis recommencer A dans le premier → seul cet essai revient à son départ. B conserve `logs` ; le troisième onglet ne l'a jamais reçu. |
| LAB-001-T06 | TEST-LAB-001-07 | Scénario en cache, hors ligne et stockage refusé → manipuler puis recharger → départ retrouvé sans sauvegarde promise. Même essai sans scénario en cache → besoin de connexion expliqué. |
| LAB-001-T07 | TEST-LAB-001-08 | À 360 px, clavier et lecteur d'écran → changer de répertoire puis demander un chemin absent → un retour annoncé par action, focus dans la saisie. Tab et Maj+Tab permettent d'en sortir dans les deux sens. Recommencer → retour au départ annoncé, focus sur la consigne. |
| LAB-001-T08 | TEST-LAB-001-54 | 1 023 entrées, racine comprise → créer deux répertoires en une commande → le premier existe, le second est refusé avec la raison « limite de cette simulation », rien n'est supprimé. Autre départ, répertoire courant au niveau 32 → `mkdir trop /projet/ok` → `trop` refusé, car au 33e niveau, `/projet/ok` créé. Scénario de 1 024 entrées, de 32 niveaux ou avec un fichier de 65 536 caractères → accepté ; 1 025, 33 ou 65 537 → refusé avant publication et au chargement (DEC-061). |

**Revue de fin de lot :** `ela-terminal-simule` a vérifié l'isolation et la
cohérence avec la leçon 8 ; `ela-linux-utilisateur`, la résolution des chemins
et les droits ; `ela-accessibilite`, le focus et les annonces. Le cas de
collision, les droits de l'exemple et la navigation clavier ont été précisés.

**Passation :** `LAB-001-F02` précisera les commandes autorisées, les options,
les droits à la création et le cas d'une commande à plusieurs noms. F04
comparera l'état obtenu aux critères ; F05 détaillera la réinitialisation.
