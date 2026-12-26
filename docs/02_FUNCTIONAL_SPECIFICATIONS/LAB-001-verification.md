# LAB-001-F04 — Vérifier le résultat, pas la façon d'y arriver

**Règles acceptées, non développées · MVP · Must.** [Cahier §7.1](../Cahier_de_charge.md) ·
[Règles de l'exercice](EDU-002-exercice.md) · [Corrections](EDU-002-correction.md) ·
[Fichiers](LAB-001-systeme-fichiers.md) · [Commandes](LAB-001-commandes.md) ·
[Saisie et historique](LAB-001-aide-historique.md).

**LAB-001-US04.** En tant que débutant, je veux savoir si ce que j'ai construit
répond à la consigne et, sinon, ce qui diffère, sans que l'on m'impose une suite de
commandes. L'auteur doit pouvoir s'assurer que son exercice est réalisable avant
de le publier.

**Périmètre.** EDU-002 fixe déjà quand vérifier, combien de fois et ce qui fait une
réussite. Ce lot dit **ce que le site regarde dans le terminal**, comment il reconnaît
une erreur prévue et ce que l'auteur doit fournir.

## Exemple : la leçon 8

Consigne : créer un répertoire `logs` et, dans un répertoire `config`, un fichier
vide `reseau.conf`. Le départ est `/projet`, vide. Deux critères :

1. `/projet/logs` est un répertoire ;
2. `/projet/config/reseau.conf` est un fichier vide.

| Commandes envoyées, puis « Vérifier l'exercice » | Ce que le site constate | Bilan |
| --- | --- | --- |
| `mkdir logs config`, `touch config/reseau.conf` | Les deux éléments existent. | 2 sur 2, **réussi** |
| Les mêmes éléments, créés un par un, en terminant dans `config` | Le même état. Le répertoire courant n'est pas demandé, donc pas jugé. | 2 sur 2, **réussi** |
| `mkdir logs config`, `touch reseau.conf` | Le fichier existe, mais dans `/projet`. | 1 sur 2, message sur l'emplacement |
| `touch config reseau.conf`, `mkdir logs` | `config` est un fichier : rien ne peut y être créé. | 1 sur 2, message proposant « Recommencer » |

## Ce que le site peut vérifier

Un **critère** porte sur un seul élément. Les chemins des critères sont absolus.

| Critère | Atteint quand | Leçons |
| --- | --- | --- |
| Élément présent | Le chemin exact existe avec le type demandé : répertoire, fichier ou fichier vide. | 8 |
| Droits | Les neuf droits (`rwx` pour propriétaire, groupe et autres) sont exactement ceux demandés. | 10 |
| Répertoire courant | Le terminal se trouve dans le répertoire demandé. | 7 |
| Réponse saisie | Un champ placé après le terminal (texte, valeur ou choix) contient une [réponse acceptée](EDU-002-exercice.md). Un critère par champ, autant de champs que d'étapes. | 9, 10, 11, 13, 14, 21 |

`cat`, `grep`, `find`, `ls` et `ps` ne changent rien : l'exercice demande donc ce qui
a été trouvé. Le site juge la réponse, sans prétendre savoir comment elle l'a été.
Aucune des huit leçons n'interdit de créer un élément. EDU-002-F03 permet une telle
consigne, mais le terminal du MVP ne saura pas la vérifier.

## Règles

### Regarder sans toucher

- **État complet.** L'état comprend les fichiers, leurs droits et le répertoire
  courant. Le site le lit directement, sans passer par les droits de `eleve`.
- **Élément devenu inaccessible.** Si `eleve` ne peut plus accéder à un élément vérifié
  (répertoire parent non traversable, fichier non lisible, répertoire qu'il ne peut ni
  lister ni traverser), le résultat ne change pas. Le bilan ajoute, sous ce critère :
  « `/projet/config/reseau.conf` existe, mais vos droits actuels ne vous permettent plus
  d'y accéder. La consigne ne portait pas sur les droits. » Sinon, « 2 sur 2 » laisserait croire que les droits sont sans
  effet. Cette note ne s'affiche pas quand l'exercice a un critère de droits.
- **Aucun effet.** Vérifier ne change ni l'état, ni la ligne en cours, ni
  l'historique. Deux vérifications de suite donnent le même bilan.
- **Jamais jugés :** les commandes, leur ordre, leur nombre, les erreurs corrigées et
  l'aide consultée. Un élément en plus est accepté.
- **Tout au même moment.** Chaque vérification regarde de nouveau tous les critères.
  Un critère atteint peut ne plus l'être si l'élève a changé son travail depuis ; une
  réussite enregistrée, elle, reste acquise.
- **Champ à compléter.** Un champ vide, ou un texte là où un nombre est attendu, est
  signalé et rien n'est vérifié, pas même les fichiers (règle de EDU-002-F03).
- **Ligne non envoyée.** Elle n'est pas exécutée. Si l'essai n'est pas réussi, le bilan
  le rappelle après le total : « Au moment de la vérification, la ligne
  `touch config/reseau.conf` n'était pas envoyée. » Rien pour une ligne blanche, ni
  pour une ligne rappelée de l'historique sans modification.

### Reconnaître une erreur prévue

Quand un critère n'est pas atteint, le site compare l'état à des **constats** simples.
L'auteur choisit ceux qu'il commente et écrit leur message.

| Constat | Ce que le site regarde | Exemple de message |
| --- | --- | --- |
| **Chemin bloqué** | Un fichier occupe la place d'un répertoire, demandé ou situé sur le chemin ; ou un répertoire occupe celle du fichier demandé. Le site nomme le premier élément bloquant depuis `/`. | « `config` existe, mais c'est un fichier. Il faut un répertoire à cet endroit. Dans ce terminal, recommencez l'exercice pour le remplacer. » |
| **Majuscules** | Un élément du bon type existe à un chemin qui ne diffère que par la casse, répertoires parents compris. Le site nomme la première différence. | « `Logs` et `logs` sont ici deux noms différents, comme presque toujours sous Linux. Comparez avec la consigne. » |
| **Mauvais emplacement** | Un élément de même nom et du bon type se trouve ailleurs. Ne comptent ni un élément déjà là au départ, ni celui que demande un autre critère. | « `reseau.conf` existe, mais dans `/projet`. La consigne le demande dans `config`. » |
| **Droit en trop ou manquant** | Pour une classe donnée, un droit accordé n'est pas demandé, ou l'inverse. | « Le groupe peut encore modifier ce fichier. La consigne lui permet seulement de le lire. » |
| **Mauvais répertoire courant** | Le terminal est ailleurs. | « Vous êtes dans `/projet`. Quel répertoire la consigne demande-t-elle d'atteindre ? » |
| **Réponse prévue** | Le champ contient une erreur que l'auteur a listée. | Leçon 14 : « Dans cet extrait, `systemd` signale l'échec ; ce n'est pas lui qui a échoué. Quel service nomme-t-il ? » |

- **Un seul message par critère**, dans l'ordre fixé par l'auteur (DEC-012), avec deux
  exceptions. « Chemin bloqué » est toujours testé en premier, car aucun autre conseil
  ne peut être suivi tant qu'il subsiste ; il a deux textes communs, un par cas, que
  l'auteur peut remplacer. « Majuscules » passe toujours avant « Mauvais emplacement »,
  car il décrit l'écart plus précisément.
- **Des textes écrits à l'avance.** Le message peut contenir un emplacement réservé que
  le site remplit avec un nom ou un chemin lu dans l'état, et rien d'autre. Si
  plusieurs éléments correspondent, il nomme le premier chemin complet, comparé
  caractère par caractère selon leur code Unicode.
- **Aucun constat reconnu :** rappel du critère et lien vers le passage à relire.
- Le message ne donne ni commande à taper, ni valeur de `chmod`.

### Exemple : les droits de la leçon 10

`/projet/mesures.txt` appartient à `eleve:capteurs`, droits `666`. Son propriétaire,
`eleve`, peut donc changer ces droits. Consigne : « Vous pouvez lire et modifier ce
fichier ; le groupe peut seulement le lire ; les autres n'ont aucun droit. Personne ne
peut l'exécuter. » Le critère demande `rw-r-----`, soit `640`.

L'auteur range ses constats ainsi : droits en trop des autres, du groupe, puis du
propriétaire ; ensuite, droits manquants.

| Commande | Droits obtenus | Bilan |
| --- | --- | --- |
| `chmod 640 mesures.txt` | `rw-r-----` | Atteint |
| `chmod 660 mesures.txt` | `rw-rw----` | Pas encore atteint : « Le groupe peut encore modifier ce fichier. La consigne lui permet seulement de le lire. » |
| `chmod 600 mesures.txt` | `rw-------` | Pas encore atteint : « Le groupe ne peut plus lire ce fichier. La consigne le lui permet. » |
| `chmod 777 mesures.txt` | `rwxrwxrwx` | Pas encore atteint : « Les autres utilisateurs ont encore des droits sur ce fichier. La consigne ne leur en donne aucun. » |

Dans `ls -l`, le `-` placé devant ces neuf droits indique un fichier ordinaire.

### Afficher le bilan

- **Contenu.** Le total, la ligne non envoyée s'il y a lieu, puis la liste des critères
  dans l'ordre de la consigne : « Atteint » ou « Pas encore atteint » en toutes lettres,
  suivi du message.
- **Focus.** Il va sur le total, lu une seule fois, sans annonce séparée. En cas de
  réussite, le total et le message de [EDU-002-F05](EDU-002-reussite.md) sont lus
  ensemble.
- **Revenir au travail.** « Revenir à la commande » ramène à la saisie, dont la ligne
  est intacte ; près d'une réponse à revoir, « Revenir à la réponse » mène à son champ.
  Après la réussite, ces boutons disparaissent et le terminal suit
  [la fin d'essai de F03](LAB-001-aide-historique.md).
- **Bilan dépassé.** Au premier changement de l'état ou d'un champ de réponse, le texte
  « Votre travail a changé depuis cette vérification » se place juste avant le total et
  y reste jusqu'à la vérification suivante. Il n'est pas annoncé, pour ne pas couvrir
  le bilan de la commande.
- **Champ à compléter.** Le focus va au premier champ concerné, lu avec son message. Un
  bilan précédent reste affiché.
- À 360 px, un chemin long passe à la ligne sans élargir la page.

### Contrôler l'exercice avant de le publier

L'auteur fournit, en plus de l'état de départ et des critères, des essais que le site
rejoue dans le terminal simulé. Chacun part d'une copie neuve de l'état de départ et
contient les commandes utiles **et** une réponse pour chaque champ.

| Essai | Résultat exigé |
| --- | --- |
| **Corrigé**, avec les commandes que lira l'élève | Tous les critères atteints, aucune commande refusée. |
| **Autre démarche juste**, s'il en existe une | Tous les critères atteints. |
| **Erreur prévue**, pour un critère nommé ; une commande peut y être refusée | Son message s'affiche sur ce critère et l'essai n'est pas réussi. |
| **Départ sans rien faire**, ajouté par le site ; les champs vides y comptent comme non atteints | L'essai n'est pas réussi. |

En cas d'échec, la publication est refusée en nommant l'exercice, le critère et l'essai
en cause. Ce contrôle ne sait pas si une réponse saisie correspond à l'extrait fourni :
un relecteur la retrouve à partir des seules sorties du corrigé.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Hors connexion, exercice en cache | La vérification fonctionne sans réseau. |
| Sauvegarde refusée | Bilan normal ; une réussite porte « Non enregistré sur cet appareil ». |
| Vérification impossible (défaut du contenu ou du site) | « La vérification n'a pas pu se faire. Votre travail est intact. » Ni « Pas encore atteint », ni réussite, rien n'est transmis. Ce message remplace le bilan et reçoit le focus ; « Vérifier l'exercice » reste disponible. |
| Même exercice dans deux onglets | Chaque onglet vérifie son propre état. |
| Lecteur qui ouvre les outils du navigateur | Il peut lire les critères : ils sont dans la page. Accepté au MVP, où une réussite aide à apprendre et ne certifie rien. |

## Recette future

`LAB-001` → `LAB-001-F04` → `LAB-001-US04`. Critère de la WBS : vérifier le résultat
d'une manipulation plutôt que le seul texte tapé. Aucun de ces cas n'est encore
développé ni exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| LAB-001-T15 : comparer l'état aux critères | TEST-LAB-001-29 | Leçon 8 → jouer les deux premières lignes de l'exemple dans deux essais, avec un fichier `notes.txt` en plus dans le second → 2 sur 2 dans les deux cas. |
| LAB-001-T15 | TEST-LAB-001-30 | Leçon 8, `mkdir logs config` envoyé, `touch config/reseau.conf` tapé sans être envoyé → vérifier deux fois → deux fois 1 sur 2 et le rappel de la ligne non envoyée ; état, ligne et historique inchangés. Effacer la ligne, rappeler `mkdir logs config` sans la modifier, vérifier → 1 sur 2, sans ce rappel. |
| LAB-001-T15 | TEST-LAB-001-31 | Leçon 8, `logs` et `config/reseau.conf` créés, sans vérifier → `chmod 000 config`, puis vérifier → 2 sur 2, avec la note sur l'accès. |
| LAB-001-T15 | TEST-LAB-001-32 | Leçon 7, départ dans `/`, critère « se trouver dans `/projet/config` », qui existe → `cd /projet/config`, ou `cd projet` puis `cd config` dans un autre essai → atteint. Dans un troisième, y aller, revenir dans `/projet`, vérifier → pas encore atteint, `/projet` nommé. |
| LAB-001-T15 | TEST-LAB-001-33 | Critères : `/projet/logs` présent et une réponse saisie → créer `logs`, laisser le champ vide, vérifier → focus sur le champ, message lu, aucun critère affiché. Le remplir correctement sans utiliser `grep`, vérifier → 2 sur 2. |
| LAB-001-T15 | TEST-LAB-001-40 | Critères : se trouver dans `/projet/config` et une réponse saisie → aller dans `config`, donner une réponse fausse, vérifier → 1 sur 2. Revenir dans `/projet`, corriger la réponse, vérifier → 1 sur 2 : la réponse est atteinte, le répertoire courant ne l'est plus. |
| LAB-001-T16 : expliquer l'écart | TEST-LAB-001-34 | Leçon 8 → jouer les deux dernières lignes de l'exemple dans deux essais → message sur l'emplacement avec `/projet`, puis un seul message, sur `config`, qui propose « Recommencer ». Troisième essai : `mkdir logs config config/reseau.conf` → 1 sur 2, `reseau.conf` signalé comme répertoire. Aucun ne donne de commande. |
| LAB-001-T16 | TEST-LAB-001-35 | Leçon 8, erreur de majuscules prévue pour les deux critères → `mkdir Logs config`, `touch config/reseau.conf`, vérifier → 1 sur 2, message sur `Logs`. Créer `logs`, vérifier → 2 sur 2, `Logs` accepté en plus. Autre essai : `mkdir logs Config`, `touch Config/reseau.conf` → 1 sur 2, message sur `Config`, pas sur l'emplacement. |
| LAB-001-T16 | TEST-LAB-001-36 | Leçon 10 → jouer les quatre lignes de l'exemple dans quatre essais → atteint, puis les trois messages du tableau, sans la valeur `640`. |
| LAB-001-T16 | TEST-LAB-001-41 | Leçon 14, `systemd` prévu comme erreur → le saisir, vérifier → son message, sans le nom du service attendu. Leçon 8 : `mkdir logs config`, `touch reseau.conf logs/reseau.conf`, vérifier → un seul message d'emplacement, qui nomme `/projet/logs`, premier dans l'ordre de tri. |
| LAB-001-T17 : présenter le bilan | TEST-LAB-001-37 | Clavier et lecteur d'écran à 360 px ; critères : `/projet/logs` présent, atteint, et un champ rempli par une réponse fausse ; une ligne en cours → vérifier → 1 sur 2, focus sur le total, lu une fois ; états lus en toutes lettres. « Revenir à la commande » → ligne intacte. La remplacer par `ls`, envoyer → pas de mention. Envoyer `mkdir a` → mention placée avant le total, seul le bilan de la commande est annoncé. Envoyer `ls` → mention toujours là. Vérifier → mention retirée. « Revenir à la réponse » → focus dans son champ. La corriger → mention de retour. Vérifier → réussite, boutons de retour absents. |
| LAB-001-T17 | TEST-LAB-001-38 | Exercice en cache, réseau coupé, stockage refusé → réussir → bilan normal et « Non enregistré sur cet appareil », lus une fois. Autre essai avec un critère illisible → focus sur « La vérification n'a pas pu se faire », travail intact, rien n'est transmis. |
| LAB-001-T18 : contrôler un exercice | TEST-LAB-001-39 | Tour à tour : corrigé contenant `rm`, corrigé incomplet, autre démarche juste refusée, départ déjà réussi, erreur prévue qui affiche un autre message, qui réussit ou qui laisse un champ vide → demander la publication → refus nommant l'exercice, l'essai et, s'il y en a un, le critère. Les corriger → publication possible. |

## Décisions et hypothèses

**Déjà fixé** par les règles acceptées de [EDU-002-F03](EDU-002-exercice.md) et DEC-011 :
juger l'état et non les commandes, droits comparés en entier, éléments en plus acceptés,
tous les critères requis. Par DEC-012 : textes relus, un seul message par critère. F01
et F02, dont ce lot dépend, sont acceptées (DEC-016).

**Décidé ensuite (DEC-014) :** huit choix, à revoir si l'essai avec des débutants montre
un besoin.

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Quatre sortes de critères et six constats, pas plus | Ils couvrent les huit leçons Terminal ; l'auteur choisit au lieu de programmer. | Des critères écrits en code pour chaque exercice. |
| « Chemin bloqué » toujours testé en premier, avec un texte commun, et « Majuscules » avant « Mauvais emplacement » | L'élève n'est jamais envoyé vers une correction impossible ou trompeuse. Ce sont deux exceptions à l'ordre de l'auteur (DEC-012). | Refuser la publication si l'auteur ne respecte pas cet ordre. |
| Compléter un message avec un nom ou un chemin lu dans l'état | « Dans `/projet` » aide plus que « ailleurs », et le texte reste relu. | Des messages entièrement fixes. |
| Vérifier sans tenir compte des droits de `eleve`, avec une note | Le résultat dépend de la consigne ; la note évite un malentendu sur les droits. | Refuser un élément devenu inaccessible. |
| Signaler la ligne non envoyée | Oubli supposé fréquent chez un débutant ; à confirmer à l'essai. | Ne rien dire. |
| Mention « Votre travail a changé » affichée sans être annoncée | Une seule annonce par commande. À confirmer avec un lecteur d'écran. | L'annoncer une fois, après le bilan de la commande. |
| Rejouer le corrigé et les erreurs avant publication | Un exercice impossible est repéré avant l'élève. En contrepartie, l'auteur écrit ces essais. | Une relecture humaine seule. |
| Critères lisibles dans la page | Fonctionne hors ligne, sans serveur ; aucune certification au MVP. | Vérifier sur un serveur, hors périmètre du MVP. |

**Revue spécialisée.** `ela-terminal-simule` a levé les ambiguïtés entre constats et
corrigé deux tests ; `ela-exercices`, complété le contrôle avant publication ;
`ela-linux-utilisateur`, fait expliquer `777`, la casse et l'accès perdu ;
`ela-accessibilite`, précisé le focus ; `ela-exigences`, fait retirer un critère inutile
et couvrir les règles sans test. Ces avis ne valent pas validation humaine.

**Passation.** Les auteurs des leçons à champ écrivent les réponses acceptées ; mesurer
le temps passé sur la 14 ou la 21 avant d'en écrire plusieurs. La leçon 8 dira qu'un vrai
Linux permet de supprimer ou de renommer un fichier mal créé. La leçon 10 évalue la
lecture des droits par un champ ou dans son quiz.

**À sourcer :** effets des droits sur un répertoire et sensibilité à la casse selon le
système de fichiers. Rien n'a été exécuté sur un vrai Linux.

**Suite :** [LAB-001-F05](LAB-001-reinitialisation.md), réinitialisation de l'exercice.
