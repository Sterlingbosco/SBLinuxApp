# LAB-001-F03 — Saisir une commande et retrouver son chemin

**Règles acceptées, non développées · MVP · Must.** [Cahier §7.1](../Cahier_de_charge.md) ·
[Fichiers de l'exercice](LAB-001-systeme-fichiers.md) ·
[Commandes simulées](LAB-001-commandes.md).

**LAB-001-US03.** En tant que débutant, je veux reconnaître ce que je dois
taper, retrouver une commande et corriger une faute sans perdre mon travail.

## Exemple : relire une configuration

La leçon 21 affiche **Terminal simulé** et l'invite `/projet $` : le répertoire
courant, puis `$`, signe habituel d'un utilisateur ordinaire (ici `eleve`).
L'invite n'est ni à recopier ni à modifier. La zone nommée « Commande » est vide.

L'élève tape `gr`, choisit **Compléter**, puis `grep`. Rien n'est exécuté.
Il ouvre ensuite **Aide**, qui montre la forme `grep -F MOT FICHIER` et explique
que `MOT` et `FICHIER` sont à remplacer. Il la ferme : sa ligne est intacte.
Il la termine avec `-F CONFIG_I2C .config`, puis choisit **Envoyer**. Pour une
nouvelle recherche, il rappelle cette ligne et n'en change que le mot.
Consulter le résultat ne valide pas l'exercice.

## Contrat d'interaction

Le **brouillon** est la ligne en cours, pas encore envoyée. L'**historique** est
la liste des lignes déjà envoyées dans cet essai.

### Saisir et envoyer

- Le chemin de l'invite vient de F01. Entrée dans le champ ou le bouton
  « Envoyer » soumet la ligne une fois à F02. Une ligne blanche ne fait rien.
- Pour chaque autre envoi, même refusé, conserver la ligne d'origine dans
  l'historique, vider le champ et montrer la commande, sa sortie et son bilan
  séparément. Après `cd`, l'invite reflète le chemin effectivement atteint, pas
  celui demandé en cas de refus.
- **Ligne trop longue (DEC-061).** Une ligne compte au plus 4 096 caractères (points
  de code Unicode). Une saisie ou un collage qui dépasserait ce maximum est refusé
  en entier avant l'envoi. Le texte déjà présent et le focus restent dans le champ ;
  un message, annoncé une fois, dit que c'est une limite de ce site, pas de Linux.
  Rien n'entre dans l'historique. Un collage de plusieurs lignes est aussi refusé en
  entier, avec sa propre raison : « Ici, collez une seule commande à la fois. »
  Une seule ligne suivie de son retour à la ligne n'est pas refusée (DEC-062) : ce
  retour est retiré avant l'insertion, la limite se compte ensuite et rien n'est
  envoyé. Un retour collé seul ne change rien, sans message (précision à confirmer). Un collage de plusieurs
  lignes, même trop long, donne la raison « une seule commande ».
  Message d'une ligne trop longue : « Ici, une ligne compte au plus 4 096 caractères.
  C'est une limite de ce site, pas de Linux. Rien n'a été ajouté. » Le message est
  affiché sous le champ et lié à lui : il est relu quand on revient au champ. Il
  disparaît dès que le texte change ou est envoyé. Des touches refusées à la suite ne
  le font pas annoncer de nouveau ; un nouveau collage refusé, oui. Le texte gardé
  reste valable : le champ n'est pas signalé en erreur.
- `man`, `help` et `--help` sont refusés selon F02. Leur bilan ajoute : « Ici,
  utilisez le bouton Aide. Cette demande peut être valable dans un vrai terminal. »
- Le champ demande au téléphone de ne pas ajouter de majuscule et de ne pas
  corriger l'orthographe : `Grep` ne serait pas reconnu.

### Rappeler une commande

- « Commande précédente » et « Commande suivante » sont des boutons, utilisables
  aussi au toucher ; Haut et Bas dans le champ offrent le même parcours, de la
  plus récente à la plus ancienne, puis retour au brouillon.
- **Un seul brouillon.** Parcourir l'historique sans rien modifier le conserve.
  Modifier une ligne rappelée, à la main ou par complétion, en fait le nouveau
  brouillon, qui remplace le précédent ; l'entrée d'origine ne change pas et le
  parcours repart de la plus récente. Après un envoi, le brouillon est vide et
  « Commande précédente » rappelle la ligne qui vient d'être envoyée.
- Seul un envoi ajoute une entrée, répétitions comprises.
- Ne pas boucler : à une extrémité, le bouton reste atteignable et garde le focus,
  mais l'activer ne change rien. Les boutons ne sont indisponibles que si
  l'historique est vide ou l'essai terminé.

### Compléter sans deviner la solution

- Sur demande, si le champ contient uniquement un début de nom, proposer les noms
  de F02 qui commencent ainsi, par ordre alphabétique ; à vide, proposer les dix.
  Ignorer les espaces au début et à la fin. Un nom complet est aussi proposé.
  La casse compte, comme sous Linux.
- Même avec un seul choix, attendre sa sélection : celle-ci remplace le champ par
  le nom suivi d'un espace et rend le focus à la saisie.
- Sans résultat, ou avec des arguments déjà saisis, conserver le texte et
  expliquer : « Aucune commande de ce terminal ne commence par `zz` » ou « Seul le
  nom de la commande peut être complété ». Pas de recherche de chemins, d'options
  ni de réponses à l'exercice.

### Aide

- Afficher pour chacune des dix commandes son but, les seules formes admises et
  un exemple indépendant de la solution. C'est une action de l'interface, pas
  une onzième commande. L'ouvrir ne compte pas comme un indice.
- Une courte rubrique **« Dans un vrai terminal »** évite d'emporter une habitude
  fausse :

> Ce terminal est simulé. Ailleurs, l'invite varie : `$` signale en général un
> utilisateur ordinaire, `#` l'administrateur, dont une erreur peut toucher tout
> le système. Tab complète souvent les noms de commandes et de fichiers.
> `grep --help` ou `man grep` donnent en général de l'aide ; `man` est souvent
> absent des cartes. L'historique peut être enregistré : n'écrivez pas de mot de
> passe dans une commande. Sans bouton « Recommencer », une modification peut être
> définitive.

### Clavier, toucher et lecture

| Action | Focus ensuite | Annonce, une seule fois |
| --- | --- | --- |
| Entrée dans le champ | Reste dans le champ | Le bilan de F02, sans seconde annonce de l'invite |
| Saisie ou collage refusé (DEC-061) | Reste dans le champ, texte et curseur inchangés | La raison, aussi affichée et liée au champ |
| Collage accepté, retour final retiré ou non (DEC-062) | Reste dans le champ, curseur après le texte collé | Aucune du site |
| Bouton « Envoyer » | Reste sur le bouton | Le même bilan |
| Rappel par bouton | Reste sur le bouton, pour pouvoir continuer | « Commande 1 sur 2 : pwd », la 1 étant la plus ancienne, puis « Brouillon : ca » ou « Brouillon vide » |
| Rappel par Haut ou Bas | Reste dans le champ, curseur en fin de ligne | La même |
| Rappel à une extrémité | Ne bouge pas | « Commande la plus ancienne » ou « Brouillon en cours » |
| Compléter, avec résultats | Premier nom de la liste | « 3 commandes proposées », puis chaque nom parcouru |
| Compléter, sans résultat | Reste sur « Compléter » | L'explication, aussi affichée |
| Ouvrir l'aide | Titre de l'aide | Le titre |
| Fermer l'aide ou annuler les suggestions | Bouton d'origine, brouillon intact | — |

Dans les tests 08 et 16, « focus dans la saisie » vise un envoi par Entrée depuis le
champ. Le bouton « Envoyer » suit la règle ci-dessus.

- Dans la liste, Haut et Bas parcourent les noms ; Entrée ou un appui sur un nom le
  sélectionne ; Échap ou le bouton « Annuler » referme. Aucune de ces
  actions n'envoie la commande. Tab ferme la liste sans rien insérer et passe à l'élément suivant. L'aide se ferme
  par Échap ou par un bouton placé juste après son titre.
- Tab ne complète jamais ici : Tab et Maj+Tab entrent et sortent du terminal.
- Pendant la composition d'un caractère (par exemple un caractère japonais saisi
  en plusieurs touches), Entrée confirme le caractère sans soumettre la ligne.
- À 360 px, les actions restent nommées et utilisables sans clavier physique, même
  quand le clavier de l'écran est ouvert. Un chemin long reste lisible sans
  élargir la page.

### Durée de vie

- Le brouillon et l'historique restent en mémoire dans cet essai et cet onglet,
  sans export, synchronisation ni XP. Recommencer, quitter l'exercice ou recharger
  la page efface les deux sans rejouer une ligne. Sortir du terminal avec Tab, lire
  un indice ou vérifier sans réussir les conserve. Les acquis enregistrés sont
  distincts.
- **Essai terminé**, par la réussite ou par le corrigé : le champ garde son
  brouillon en lecture seule. Envoyer, compléter et rappeler sont indisponibles et
  la raison est affichée avant le champ, puis lue avec lui quand il reçoit le focus,
  sans annonce séparée : le focus suit EDU-002-F03 (bilan ou titre du corrigé).
  Les commandes envoyées, leurs sorties et l'aide restent consultables ;
  « Recommencer » reste disponible.
- Avec le scénario en cache, aide et rappel fonctionnent hors ligne, même si le
  stockage est refusé. Sans scénario, suivre F01 : retour à la leçon, pas
  d'invite utilisable.

## Recette future

`LAB-001` → `LAB-001-F03` → `LAB-001-US03`. Cas non exécutés : le terminal
n'est pas encore développé.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| LAB-001-T12 : saisir | TEST-LAB-001-18 | `/projet/config` existe → depuis `/projet`, envoyer `cd config`, puis `cd absent` → deux entrées, invite `/projet/config $` après chaque envoi ; l'erreur est annoncée une fois. Envoyer des espaces → aucune entrée ni annonce. |
| LAB-001-T13 : rappeler | TEST-LAB-001-19 | Avant tout envoi → rappel indisponible. Après `pwd` puis `ls`, taper `ca` sans envoyer → trois fois « Commande précédente », puis trois fois « Commande suivante » → `ls`, `pwd`, `pwd` avec « Commande la plus ancienne », `ls`, `ca`, `ca` avec « Brouillon en cours » ; chaque rappel annonce sa position et sa valeur, focus resté sur le bouton activé. Refaire avec Haut et Bas → mêmes lignes. |
| LAB-001-T14 : aider | TEST-LAB-001-20 | Saisir `c` → Compléter annonce trois noms : `cat`, `cd`, `chmod` ; choisir `cd` → champ `cd` suivi d'un espace, focus dans le champ, aucune entrée. Champ vide → dix noms. `gr` entouré d'espaces → `grep`. Avec `zz`, `GR` ou `cd config` → explication affichée et annoncée, champ et fichiers inchangés. |
| LAB-001-T14 | TEST-LAB-001-21 | À 360 px, `gr` dans le champ → ouvrir l'aide au clavier → focus sur le titre ; dix commandes, chacune avec son but, les formes de F02 et un exemple qui ne donne pas la solution, puis « Dans un vrai terminal ». Fermer → focus au bouton, texte conservé. Ouvrir les suggestions, annuler avec Échap, puis utiliser Tab et Maj+Tab → aucune exécution ni piège clavier. |
| LAB-001-T13 | TEST-LAB-001-22 | Même exercice en cache, deux onglets hors ligne, stockage refusé → envoyer `pwd` dans A, consulter l'aide, rappeler `pwd` → B n'a aucune entrée. Recharger A → champ et historique vides ; aucune commande rejouée. |
| LAB-001-T12 | TEST-LAB-001-23 | Champ `c`, suggestions ouvertes sur `cat` → Bas puis Entrée → champ `cd` suivi d'un espace. Avec une composition de caractère active, confirmer avec Entrée → seul le caractère est validé. Dans les deux cas : aucune entrée dans l'historique, aucun bilan de commande. |
| LAB-001-T13 | TEST-LAB-001-24 | Envoyer `pwd` dans un exercice, le quitter pour un autre dans le même onglet, puis rouvrir le premier → historique vide dans le second et au retour dans le premier. |
| LAB-001-T13 | TEST-LAB-001-25 | `pwd` et `ls` envoyés, brouillon `ca` → rappeler `ls`, le modifier en `ls -l`, puis Précédente et Suivante → `ls`, puis `ls -l`. Envoyer → trois entrées, l'ancien `ls` intact, champ vide. Précédente → `ls -l` ; Suivante → champ vide. |
| LAB-001-T13 | TEST-LAB-001-26 | `pwd` envoyé, `ls` dans le champ → demander le corrigé → `ls` lisible mais impossible à envoyer, raison affichée, sortie de `pwd` et aide consultables. Au lecteur d'écran, atteindre le champ → lecture seule et raison lues. Recommencer → champ et historique vides, départ de F01, saisie possible. Même blocage après une réussite. |
| LAB-001-T14 | TEST-LAB-001-27 | `notes` existe → envoyer `man grep`, `help`, puis `grep --help` → trois entrées, fichiers inchangés, bouton « Aide » nommé dans chaque bilan. |
| LAB-001-T12 | TEST-LAB-001-28 | À 360 px, au toucher, avec lecteur d'écran et un chemin long → envoyer deux commandes, les rappeler par les boutons, compléter puis annuler → les annonces du tableau, chacune une seule fois ; annuler ramène au bouton sans autre message ; le rappel n'ouvre pas le clavier de l'écran, page non élargie. Saisir `gr` → pas de majuscule ajoutée (noter le clavier utilisé). Compléter, puis appuyer sur `grep` → champ `grep` suivi d'un espace, focus dans le champ, aucun envoi. |
| LAB-001-T12 | TEST-LAB-001-55 | `ls` dans le champ → coller un texte qui porte la ligne à 4 097 caractères, puis un texte de deux lignes → deux refus, chacun avec sa raison et annoncé une fois ; `ls` intact, historique vide, focus dans le champ. `ls` suivi de 4 094 espaces (4 096 caractères) → envoyer → liste affichée, une entrée. Ligne de 4 096 caractères contenant des émojis → collage non refusé pour sa longueur. Dans une ligne de 4 096 caractères, taper trois lettres de suite → rien n'est ajouté, une seule annonce. Quitter le champ, y revenir → raison lue avec lui. Effacer un caractère → message retiré (DEC-061). |
| LAB-001-T12 | TEST-LAB-001-56 | Champ vide → coller `pwd` suivi d'un retour à la ligne, essayé avec les fins de ligne Unix, Windows et ancienne Mac → champ `pwd`, aucun envoi, historique vide, focus dans le champ. Coller `pwd` suivi de deux retours, puis `pwd`, retour, `ls` → deux refus « Ici, collez une seule commande à la fois. », champ inchangé. Champ vide → coller un retour seul → rien ne change, aucun message. Coller 4 096 caractères suivis d'un retour → 4 096 dans le champ, aucun envoi ; champ vidé, coller 4 097 caractères suivis d'un retour → refus pour longueur, champ inchangé. Champ `ls /projet`, curseur après `ls` → coller ` -l` suivi d'un retour → `ls -l /projet`, curseur après `-l`. Après un refus affiché, coller `pwd` suivi d'un retour → raison retirée. Refaire le premier collage au clavier avec un lecteur d'écran, puis au toucher à 360 px → aucune annonce du site, aucun envoi, champ relu `pwd` (DEC-062). |

## Décisions et hypothèses

**Déjà fixé :** l'apprenant demande lui-même la vérification, et recharger ramène
au départ ([EDU-002-F03](EDU-002-exercice.md), DEC-011) ; isolation par exercice et
absence de shell hôte ([audit](../00_PROJECT_AUDIT.md), LAB-001). F01 et F02, dont
ce lot dépend, sont acceptées (DEC-016).

**Décidé ensuite (DEC-013) :** cinq choix, à revoir si l'essai avec des débutants
montre un besoin.

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Compléter seulement les noms de commandes, sur demande et avec confirmation | L'élève écrit lui-même les chemins et les options, qui sont l'objet des leçons. | Compléter aussi les chemins, comme un vrai shell. |
| Aucun historique entre deux essais | Un essai repart de zéro ; rien de personnel n'est enregistré. | Garder l'historique sur l'appareil. |
| Garder les répétitions et les lignes refusées | L'élève retrouve sa faute et la corrige. | Ne garder que les commandes acceptées. |
| Un seul brouillon : modifier une ligne rappelée remplace le précédent | Règle courte et prévisible ; en contrepartie, l'ancien brouillon est perdu. | Conserver les deux textes, avec un parcours plus complexe. |
| Le focus reste sur « Envoyer » après son activation | Le clavier du téléphone ne recouvre pas la sortie. | Revenir au champ pour enchaîner plus vite. |

**Revue spécialisée.** `ela-terminal-simule` a fait préciser le brouillon unique,
la fin d'essai et les cas limites de la complétion. `ela-accessibilite` a relevé
le risque d'envoi pendant la sélection ou la composition, puis le focus et
l'annonce de chaque rappel. `ela-linux-utilisateur` a demandé la rubrique « Dans
un vrai terminal ». `ela-exigences` a fait couvrir les règles sans test.
Ces avis ne remplacent ni un essai avec un débutant, ni un essai au lecteur d'écran.

**Sources de la rubrique**, consultées le 26 décembre 2026 : manuel de Bash 5.3,
[invite](https://www.gnu.org/software/bash/manual/html_node/Controlling-the-Prompt.html)
et [historique](https://www.gnu.org/software/bash/manual/html_node/Bash-History-Facilities.html) ;
[BusyBox](https://busybox.net/downloads/BusyBox.html), dont les commandes et leur
aide dépendent de la compilation. La complétion par Tab et la présence de `man`
restent à sourcer. Rien n'a été exécuté sur une carte.

**Suite :** [LAB-001-F04](LAB-001-verification.md), comparer l'état obtenu aux critères de l'exercice.
[LAB-001-F05](LAB-001-reinitialisation.md) détaille la remise à zéro des fichiers ; ce lot ne fixe que
l'effacement du brouillon et de l'historique.
