# PROJ-001-F03 — Avancer dans un projet et le terminer

**Proposition à relire · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§3.4 et 6.1](../Cahier_de_charge.md) · [Projet 1](PROJ-001-decouverte-systeme.md) ·
[Projet 2](PROJ-001-device-tree.md) · [Réussites](EDU-002-reussite.md) ·
[Barème](GAME-001-bareme.md).

**PROJ-001-US03.** En tant qu'apprenant, je veux avancer dans un projet en plusieurs fois, savoir
ce qui est attendu et ce qui me reste à faire, et garder ce que j'ai produit.

**Périmètre.** Ce lot fixe les règles communes aux projets du lancement : étapes, grille
d'évaluation, production, fin du projet, points et place sur l'accueil. Le contenu de chaque
projet relève de `F01` et `F02`. Aucune règle ne dépend du nombre d'étapes.

**Noms affichés.** « Découvrir un système » (projet 1) et « Décrire le matériel d'un boîtier »
(projet 2).

## Exemple : le projet 1, sur trois jours

| Moment | Ce que fait l'élève | Ce qu'il lit |
| --- | --- | --- |
| Lundi | Il réussit l'étape 1. | « Étape 1 réussie. La rubrique Fichiers de votre fiche est remplie. Étapes réussies : 1 sur 4. » |
| Mardi | Il réussit les étapes 2 et 3, puis ferme le site pendant l'étape 4. | Sur l'accueil : « En cours, 3 étapes sur 4 · Continuer le projet : Découvrir un système » |
| Mercredi | Il reprend l'étape 4 depuis son départ et la réussit. | « Étape 4 réussie. Projet terminé. 150 points gagnés. La rubrique Architecture de votre fiche est remplie. » |
| Mercredi | Il refait l'étape 2 pour s'entraîner. | « Étape 2 réussie. Vous l'aviez déjà réussie. » Aucun point. |

## Ce qui est réussi

| Réussite | Quand se produit-elle ? | Ce qu'elle contient |
| --- | --- | --- |
| **Étape réussie** | À la première vérification où tous ses critères sont atteints | Identifiant et version de l'étape, date de l'appareil |
| **Projet terminé** | Quand toutes ses étapes publiées sont réussies, dans n'importe quel ordre | Identifiant du projet, date de l'appareil |

Ces deux réussites suivent les règles de [EDU-002-F05](EDU-002-reussite.md) : acquises une seule
fois, jamais retirées, réunies de la même façon entre deux onglets ou deux sauvegardes. « Projet
terminé » se comporte comme « leçon terminée ». Refaire une étape déjà réussie n'écrit rien.

**Quand le site vérifie si un projet est terminé :**

- **Après une étape réussie.** L'étape et, s'il y a lieu, « projet terminé » sont enregistrés
  ensemble, ou pas du tout. Les réponses de l'élève ne sont pas enregistrées.
- **Pendant un import.** Les étapes ajoutées et les projets qu'elles terminent sont enregistrés
  dans la même opération que le reste.
- **À chaque ouverture du site.** Si un nouveau catalogue termine un projet, le site l'enregistre
  avant d'afficher la progression, sans annonce. Lire, vérifier et enregistrer forment une seule
  opération : si la progression a été effacée entre-temps, rien n'est écrit. En cas de refus, il
  réessaie à la prochaine ouverture.

### Quand le projet change

| Changement | Projet déjà terminé | Projet en cours |
| --- | --- | --- |
| Étape corrigée, nouvelle version | Reste terminé | L'étape déjà réussie compte toujours. |
| Étape ajoutée | Reste terminé ; la nouvelle étape est proposée, sans points de plus | Il faut aussi la réussir. |
| Étape retirée | Reste terminé | Le projet se termine si toutes les autres sont réussies. |
| Projet retiré, ou sans étape publiée | Lisible sous « Autres réussites », sans lien ; ses points restent | Il n'est plus affiché et ne peut pas se terminer. Ses étapes restent enregistrées. |

Seules les étapes publiées entrent dans « 3 étapes sur 4 ».

## La grille d'évaluation

La grille dit à l'élève, **avant** de commencer, ce qui sera vérifié, sans donner d'indice. Elle a
une ligne par étape : ce que l'élève montre, ce que le site vérifie et l'état, « Réussie » ou « À
faire ». Il n'y a ni note, ni niveau, ni moyenne.

**Projet 1**

| Étape | Ce que vous montrez | Ce que le site vérifie |
| --- | --- | --- |
| 1 | Se repérer dans les fichiers d'un système | Boîtier, chemins, seuil et rôle de trois répertoires |
| 2 | Relier un processus à son histoire | Premier processus, PID actuel, heure de relance |
| 3 | Lire des informations sur le matériel | Stockage, capteur, température et comparaison au seuil |
| 4 | Expliquer qui fait quoi | Place de six éléments, trajet de la mesure |

**Projet 2**

| Étape | Ce que vous montrez | Ce que le site vérifie |
| --- | --- | --- |
| 1 | Lire un DTS réparti dans deux fichiers | Adresse, étiquette, contrôleurs désactivés |
| 2 | Décrire un voyant à partir d'un câblage | Contrôleur, ligne, polarité |
| 3 | Activer un port sans toucher à la console | Nœud, `status`, port de la console |
| 4 | Décrire un capteur sur son bus | Bus, `compatible`, nom du nœud et `reg` |
| 5 | Relire un fichier avant de le livrer | Lignes à corriger, preuve attendue |

**Ce qui n'est pas évalué :** le temps passé, le nombre d'essais, les indices, les commandes
tapées, le corrigé consulté avant de recommencer. La page dit aussi : « Ce projet vous entraîne.
Il ne certifie pas un niveau. »

## La production

- **Construite par le site.** Chaque partie est liée à une étape et apparaît quand cette étape
  est **enregistrée**. Avant, elle porte « À compléter ». Une étape peut n'apporter aucune
  partie, comme les étapes 1 et 5 du projet 2.
- **Jamais enregistrée.** Le site la recompose à partir des étapes réussies et du catalogue. Si
  le projet est corrigé, elle montre la version actuelle.
- **Avant la réussite ou le corrigé, une étape ne montre jamais la partie qu'elle remplit.** Elle
  peut montrer celles des autres, comme l'étape 4 du projet 1. Une étape refaite s'ouvre avec son
  corrigé masqué.

## Ce que voit l'élève

### La page du projet

Dans l'ordre :

1. titre, état et bouton principal ;
2. « Le contexte » : objectif, situation, architecture et ce qui est simulé ;
3. « Pour vous aider » : leçons conseillées et ressources ;
4. « Ce qui est demandé » : la grille, avec un lien par étape. Elle sert de liste des tâches ;
5. « Votre production ».

La validation finale est la réussite de toutes les étapes. Ces parties couvrent les rubriques
demandées par le cahier (§3.4).

| État | Quand ? | Bouton principal | Sur l'accueil |
| --- | --- | --- | --- |
| À commencer | Aucune étape réussie, projet non terminé | « Commencer l'étape 1 » | « Commencer le projet : [nom] » |
| En cours | Au moins une étape réussie, projet non terminé | « Continuer : étape 3 », la première à faire | « En cours, 2 étapes sur 4 · Continuer le projet : [nom] » |
| Terminé | « Projet terminé » est enregistré, toutes les étapes sont réussies | « Voir la fiche » ou « Voir le fichier » | « Terminé · Revoir le projet : [nom] » |
| Terminé, étapes restantes | « Projet terminé » est enregistré, mais une étape publiée n'est pas réussie | « Voir l'étape à faire » | « Terminé, 1 étape à faire · Revoir le projet : [nom] » |

Le dernier état arrive quand une étape s'ajoute, ou quand une sauvegarde contient le projet
terminé sans toutes ses étapes. Celles qui manquent restent « À faire », et leur partie de la
production « À compléter », sans points de plus.

Tous les liens de l'accueil et du parcours ouvrent la page du projet.

### Après une étape

- **Un seul message,** dans cet ordre : réussite, projet terminé, points, partie remplie, nombre
  d'étapes. Le nombre n'est plus écrit quand le projet est terminé.
- **La suite.** « Étape suivante » mène à la première étape à faire placée après celle-ci ;
  sinon, à la première à faire du projet. Un second lien mène à la production : « Voir la fiche »
  ou « Voir le fichier ». Projet terminé : ce lien d'abord, puis « Retour au parcours ».

### Dans le parcours et sur l'accueil

- **Dans le parcours.** Le projet est placé après la leçon qu'il suit, avec son état. Il n'est
  jamais compté parmi les leçons ni les exercices.
- **À la fin de cette leçon.** Quand elle est terminée (leçon 14 ou 32), un second lien suit
  « Leçon suivante » ou « Retour au plan » : « Projet : Découvrir un système ».
- **Sur l'accueil.** Une ligne sous son parcours, dans « Votre progression », dès que ce parcours
  est commencé ou qu'une étape du projet est réussie. Rien à la première visite.
- **« Reprendre » reste réservé aux leçons.** Si toutes les leçons sont terminées mais pas tous
  les projets : « Toutes les leçons publiées sont terminées. Il reste un projet : Découvrir un
  système. », ou « Il reste deux projets : … et … ». Chaque nom est un lien ; celui vers les
  parcours pour réviser reste présent. Un projet terminé auquel une étape s'ajoute n'est pas cité.
- **Parcours, modules et badges.** Ils dépendent des leçons seulement. Un projet n'y change rien.
- **Points.** 150 points quand le projet est terminé, aucun par étape (DEC-025).
- **Première visite.** Une étape réussie suffit pour en sortir. L'accueil n'affiche alors ni « 0
  point », ni « 0 leçon terminée ». Si aucune leçon n'a encore été ouverte, « Commencer la leçon »
  propose la première ; sinon, les règles de `USER-001-F01` s'appliquent.

### Relire une leçon pendant une étape

Quitter une étape efface le travail en cours. Dans une étape, tout lien vers une leçon, y compris
dans un message d'erreur, s'ouvre donc dans un nouvel onglet et le dit dans son texte : « Relire
la leçon 9 (nouvel onglet) ». Une phrase le précède : « Pour revenir, retrouvez l'onglet de
l'étape. Si le navigateur la recharge, elle repart du début. »

- Depuis la page du projet, où rien n'est à perdre, la leçon s'ouvre dans le même onglet.
- Une leçon ouverte par l'un de ces liens ne devient pas la « dernière leçon ouverte » :
  « Reprendre » ne change pas, même si son onglet est rechargé. Une autre leçon ouverte ensuite
  depuis cet onglet suit la règle habituelle.
- Leçon absente du cache, sans réseau : « Connexion nécessaire » précède le lien et est lu avec
  lui. Les indices de l'étape restent disponibles.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Étape réussie, écriture refusée | « Étape 2 réussie. Non enregistré sur cet appareil. », avec « Réessayer », sauf dans les cas où [USER-001-F02](USER-001-sauvegarde-locale.md) l'exclut ; son message s'affiche alors. Ni point, ni partie remplie. |
| Étape déjà enregistrée, refaite alors que l'écriture est refusée | « Étape 2 réussie. Vous l'aviez déjà réussie. » Rien n'était à écrire. |
| « Réessayer » réussit | « Enregistré sur cet appareil. », puis le message habituel, dans le même ordre. Si l'étape a été enregistrée entre-temps dans un autre onglet : « Enregistré sur cet appareil. Vous l'aviez déjà réussie. » |
| Deux dernières étapes réussies dans deux onglets | Projet terminé une seule fois ; les 150 points sont annoncés dans un seul onglet. |
| Toutes les étapes enregistrées, « projet terminé » refusé à l'ouverture | Accueil et page du projet : « 4 étapes sur 4. Non enregistré sur cet appareil. », avec « Réessayer ». Bouton principal : « Voir la fiche » ou « Voir le fichier » ; lien de l'accueil : « Revoir le projet : [nom] ». Le projet n'est pas cité parmi ceux qui restent ; ses points attendent. Enregistrement réussi : « Enregistré sur cet appareil. Projet terminé. 150 points gagnés. » reçoit le focus et est lu une fois. |
| Progression illisible, inaccessible ou d'une version plus récente | Page du projet : message de `USER-001-F01` ou `F02` à la place de l'état, du bouton principal et de la production ; grille sans colonne d'état, liens utilisables. Accueil : aucune ligne de projet. |
| Lecture en cours | Même page, avec « Chargement de votre progression… ». |
| Progression effacée | Étapes et projets sont effacés avec le reste. La confirmation les cite. |
| Import | Le résumé compte les nouveaux projets déjà terminés dans le fichier, puis les nouvelles étapes de tous les autres projets, y compris ceux que la réunion va terminer. Un projet terminé par la réunion est nommé : « Grâce à elle, le projet « Découvrir un système » sera aussi terminé. » |
| Projet ou étape inconnus du catalogue, après un import | Gardés et annoncés à part, comme une leçon inconnue. Les points d'un projet terminé comptent. |
| Hors connexion | Un projet est mis en cache en entier, ou pas du tout. Absent du cache, il porte « Connexion nécessaire » avant son lien, sur l'accueil et dans le parcours. |

### Contrôler un projet avant publication

La publication est refusée, en nommant le projet et, s'il y a lieu, l'étape, si :

- un identifiant ou une version manque, ou si un identifiant est en double ;
- une rubrique demandée par le cahier (§3.4) manque ;
- une étape n'a pas de critère, d'indice, de corrigé ou de ligne dans la grille ;
- une partie de la production n'est liée à aucune étape publiée ;
- une leçon conseillée n'existe pas ;
- un projet ou une étape déclare ses propres points.

Les deux contrôles d'identifiants de [GAME-001-F02](GAME-001-attribution.md) s'appliquent aux
projets et aux étapes : changement à confirmer, jamais de réutilisation.

### Clavier, lecteur d'écran et petit écran

- **Titres.** Titre de niveau 1 : « Projet : Découvrir un système », repris dans l'onglet du
  navigateur. Les quatre parties de la page ont un titre de niveau 2.
- **Focus à l'arrivée.** Sur le titre de la page. « Voir la fiche » et « Voir le fichier » le
  placent sur « Votre production ». Revenir en arrière ramène au lien utilisé, s'il existe encore ;
  sinon, au titre de la page.
- **Grille.** Un vrai tableau, avec en-têtes. L'état est écrit. Le lien nomme l'étape et son
  titre. Quand la largeur ne suffit pas, chaque étape devient un bloc avec un titre de niveau 3,
  « Étape 2 : Le voyant », et les libellés « Ce que vous montrez », « Ce que le site vérifie » et
  « État ». L'ordre de lecture reste le même.
- **Message de réussite.** Il reçoit le focus une fois le résultat de l'enregistrement connu et
  est lu une fois. Après « Réessayer », le nouveau message remplace celui du refus et reçoit le
  focus. Nouvel échec : focus sur le bouton, « Toujours non enregistré » annoncé une fois.

## Recette future

`PROJ-001` → `PROJ-001-F03` → `PROJ-001-US03`. Critère de la WBS : production observable et
corrigé. Aucun de ces cas n'est encore développé ni exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| PROJ-001-T07 : reconnaître étapes et projet | TEST-PROJ-001-17 | Projet 1, aucune étape → suivre l'exemple → messages et états de l'exemple, 150 points une fois ; page du barème : « Projet terminé », 1 × 150. Recharger → même total. |
| PROJ-001-T07 | TEST-PROJ-001-18 | Projet 2 : réussir 5, 3, 1, 4, puis 2 → terminé à la dernière. Après l'étape 3, « Étape suivante » mène à la 4 ; après la 4, à la 2. |
| PROJ-001-T07 | TEST-PROJ-001-19 | Deux étapes manquantes, une ouverte par onglet → les réussir au même moment → deux étapes enregistrées, projet terminé une fois, 150 points annoncés dans un seul onglet. |
| PROJ-001-T07 | TEST-PROJ-001-20 | Projet terminé → ajouter une étape → « Terminé, 1 étape à faire », projet non cité parmi ceux qui restent ; la réussir → aucun point. Projet auquel il manque une étape → la retirer, écriture refusée → « Non enregistré », avec « Réessayer » ; rétablie, rouvrir → terminé, total augmenté de 150, sans annonce. Étape réussie puis corrigée → compte toujours. Projet terminé, puis retiré → sous « Autres réussites », points gardés. Projet en cours, puis retiré → plus affiché ; republié → étapes retrouvées. |
| PROJ-001-T07 | TEST-PROJ-001-21 | Dernière étape, écriture refusée → réussir → focus sur le message, lu une fois ; ni point ni partie remplie. « Réessayer », toujours refusé → focus sur le bouton, échec annoncé une fois. Rétablie → étape, projet terminé, 150 points et partie annoncés ensemble, focus sur ce message. Autres essais : étape enregistrée entre-temps dans un autre onglet → « Vous l'aviez déjà réussie. », sans points ; progression effacée dans un autre onglet → « Réessayer » disparaît, rien n'est écrit. |
| PROJ-001-T07 | TEST-PROJ-001-22 | Appareil : étapes 1 et 2 du projet 1, aucune autre réussite. Fichier : ses étapes 2 à 4 → importer → résumé : « 2 étapes de projet », projet terminé grâce à la sauvegarde ; puis 150 points gagnés. Réimporter → rien. Étape inconnue → gardée et signalée. Effacer → aucune étape, aucun projet, aucun point. Importer alors un fichier avec projet terminé, sans ses étapes → « Terminé, 4 étapes à faire », production « À compléter », 150 points comptés. |
| PROJ-001-T08 : présenter le projet | TEST-PROJ-001-23 | Projet 2, étapes 1 et 5 réussies → page du projet → deux lignes « Réussie », « Continuer : étape 2 », production entièrement « À compléter ». Réussir la 2 → voyant présent. Projet 1 terminé, refaire l'étape 4 → trois autres rubriques visibles, Architecture et corrigé absents. Progression illisible → message, ni état, ni « À faire », ni bouton principal ; liens des étapes utilisables. |
| PROJ-001-T08 | TEST-PROJ-001-24 | Clavier et lecteur d'écran, grand écran, puis « Très grande » à 360 px → grille lue avec ses en-têtes, puis en blocs avec titres et libellés ; page jamais élargie. « Voir la fiche » → focus sur « Votre production » ; revenir en arrière → focus sur le lien. Leçon 15 dernière ouverte, étape 3 commencée → « Relire la leçon 9 (nouvel onglet) », puis revenir → saisie intacte, « Reprendre » vise toujours la leçon 15. Hors connexion, leçon absente du cache → « Connexion nécessaire » lu avec le lien. |
| PROJ-001-T08 | TEST-PROJ-001-27 | Projet en cache, réseau coupé → toutes les étapes s'ouvrent. Mise en cache interrompue → « Connexion nécessaire » sur l'accueil et dans le parcours, aucune étape proposée seule. |
| PROJ-001-T09 : relier à l'accueil et au parcours | TEST-PROJ-001-25 | Première visite → aucun projet sur l'accueil. Réussir une étape → « En cours, 1 étape sur 4 », ni « 0 point », ni « 0 leçon » ; page du barème sans « Vos points ». Terminer la leçon 14 → « Leçon suivante », puis lien du projet, placé après elle dans le parcours. Toutes les leçons terminées, deux projets inachevés → les deux nommés, avec leurs liens. Terminer un projet → parcours, modules et badges inchangés. |
| PROJ-001-T10 : contrôler avant publication | TEST-PROJ-001-26 | Un défaut à la fois : version, rubrique, critère, indice, corrigé ou ligne de grille absents ; partie sans étape ; leçon conseillée inexistante ; étape qui déclare 20 points ; identifiant en double, ou réutilisé pour un autre contenu après un retrait → demander la publication → refus nommant le projet et l'étape. Changer l'identifiant d'une étape publiée → confirmation demandée. |

## Décisions et hypothèses

**Déjà fixé :** production complétée par le site, étapes dans n'importe quel ordre, règles des
exercices, 150 points à la fin et aucun par étape (DEC-025) ; points annoncés avec la réussite et
contrôles d'identifiants (DEC-023) ; projets affichés sur l'accueil, « Reprendre » pour les leçons
(DEC-017).

**À arbitrer :**

| Choix proposé | Pourquoi | Autre possibilité |
| --- | --- | --- |
| Enregistrer chaque étape réussie et « projet terminé » avec les règles des leçons, **ce qui étend DEC-015 et DEC-018** | L'élève avance en plusieurs fois ; mêmes règles partout. | N'enregistrer que le projet terminé. |
| Grille sans note : chaque étape est réussie ou à faire | Même règle que les exercices ; facile à comprendre. | Des niveaux, par exemple « acquis » et « à renforcer ». |
| Un projet terminé le reste si une étape s'ajoute | Même logique que pour une leçon. | Le rouvrir. |
| La production montre la version actuelle du projet | Rien de plus à enregistrer. L'élève peut y lire une réponse corrigée depuis. | Garder la version réussie. |
| Un projet ne change pas l'état du parcours ni les badges | L'état se déduit des leçons ; le projet reste un plus. | Exiger le projet pour terminer le parcours. |
| Projet affiché sur l'accueil une fois son parcours commencé, et cité quand toutes les leçons sont terminées, **ce qui complète DEC-017** | Le débutant n'est pas surchargé ; le projet n'est pas oublié. | L'afficher dès la première visite. |
| Une étape réussie suffit pour quitter la première visite, **ce qui complète DEC-017** | C'est une vraie réussite. | Attendre une leçon terminée. |
| Projet proposé à la fin de la leçon qu'il suit, **ce qui complète DEC-015** | Sinon, l'élève passe à côté. | Ne le montrer que dans le parcours. |
| Leçon relue dans un nouvel onglet pendant une étape | Le travail en cours n'est pas perdu. À essayer sur téléphone. | Le même onglet, avec un avertissement. |
| Une leçon relue depuis un projet ne change pas « Reprendre », **ce qui complète DEC-017** | Le fil des leçons n'est pas déplacé. | La traiter comme les autres. |
| Projets et étapes comptés à part dans le résumé d'import, **ce qui complète DEC-019** | Ce ne sont pas des leçons. | Ne pas les mentionner. |
| Projet mis en cache en entier | Jamais bloqué au milieu hors connexion. | Étape par étape. |

**Revue spécialisée.** `ela-projets-guides`, `ela-progression-locale`, `ela-recompenses`,
`ela-exigences`, `ela-accessibilite` et `ela-ux-navigation` n'ont relevé aucun point bloquant. Ils
ont fait séparer import et ouverture du site, définir l'état d'un projet terminé auquel une étape
s'ajoute, retirer des indices de la grille, garder l'accès à la production et signaler les choix
qui complètent des décisions acceptées. Ces avis ne valent pas validation humaine.

Leurs contre-relectures sont conformes après reprise des dernières corrections demandées.

**Passation.** Les reports vers `USER-001` et `EDU-002-F05` attendent l'accord du mainteneur sur
ces choix.

- **`USER-001-F01` :** ligne des projets, message de fin, première visite, dernière leçon ouverte,
  « Autres réussites », cas hors connexion et illisible. Si la dernière leçon n'est pas
  enregistrée, « Il ne reste rien à faire » doit aussi tenir compte des projets.
- **`USER-001-F02` :** deux nouvelles réussites enregistrées ; projets cités dans la confirmation
  d'effacement.
- **`USER-001-F03` :** projets et étapes dans le résumé d'import ; contenus inconnus « des leçons
  ou des projets ».
- **`GAME-001-F01` et `F02` :** projets retirés, import, nouveau catalogue et identifiants sont déjà
  rédigés et marqués « proposé » ; retirer cette mention après l'accord.
- **`EDU-002-F05` :** second lien vers le projet à la fin de la leçon qu'il suit.
- **`EDU-001` :** décrire un projet dans le catalogue (étapes, grille, production, leçon qu'il
  suit), garder le titre et le parcours des projets retirés, ajouter les contrôles ci-dessus.
- **`CORE-001` :** mettre un projet en cache en une fois.
- **Essai sur téléphone :** onglet déchargé par le navigateur, site installé, retour à l'étape.

**Suite :** [EDU-003-F01](EDU-003-recherche.md), recherche dans le site.
