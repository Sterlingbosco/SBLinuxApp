# GAME-001-F03 — Obtenir un badge et le garder

**Proposition à relire · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§6.3 et 15](../Cahier_de_charge.md) · [Barème](GAME-001-bareme.md) ·
[Attribution des points](GAME-001-attribution.md) · [Réussites](EDU-002-reussite.md).

**GAME-001-US03.** En tant qu'apprenant, je veux recevoir un badge quand j'ai vraiment terminé
une étape du programme, comprendre pourquoi, et ne pas le perdre si le cours évolue.

**Périmètre.** Ce lot fixe les badges du lancement, leur condition et leur affichage.
L'enregistrement relève de `USER-001-F02`, le dessin des badges de `UI-001`.

## Exemple : First Boot

| Moment | Ce qui se passe | Ce que voit l'élève |
| --- | --- | --- |
| Lundi | L'exercice de la sixième et dernière leçon du module Introduction à Linux est déjà réussi. Il réussit le quiz. | « Quiz réussi. Leçon terminée. 30 points gagnés. Badge obtenu : First Boot, module Introduction à Linux terminé. » |
| Jeudi | Une septième leçon est publiée dans ce module. | Module « en cours, 6 sur 7 ». Le badge reste. |
| Vendredi | Il termine cette leçon. | Les points de la leçon. Pas de second badge. |

## Les badges du lancement

| Badge | Condition | Contenu prévu |
| --- | --- | --- |
| First Boot (accepté, DEC-009) | Terminer toutes les leçons du module Introduction à Linux | Leçons 1 à 6 |
| Terminal Master | Réussir tous les exercices de type Terminal du module Commandes Linux | Leçons 7 à 11, 13 et 14 |
| Kernel Explorer | Terminer toutes les leçons du module Architecture Kernel | Leçons 15 à 21 |
| Device Tree Master | Terminer toutes les leçons du module Device Tree | Leçons 28 à 32 |

Seules les leçons **publiées** comptent. Les noms de modules sont provisoires. Le module
Démarrage (leçons 22 à 27) n'a pas de badge, car le cahier n'en prévoit pas.

Les six autres badges du cahier (Driver Developer, Network Engineer, Buildroot Builder, Yocto
Specialist, Real-Time Engineer et Linux Architect) attendent leurs cours ou leurs projets. Le
site ne les affiche pas avant.

## Règles

- **Lié à des réussites enregistrées.** Jamais au total de points, au temps passé ou aux pages
  ouvertes. Un badge ne rapporte pas de points.
- **Enregistré avec la réussite.** Le site vérifie les conditions après chaque réussite et
  chaque import, dans la même opération que leur enregistrement : tout est enregistré, ou rien.
- **Vérifié aussi à chaque ouverture.** Un nouveau catalogue peut remplir une condition sans
  nouvelle réussite : leçon retirée, exercice devenu lecture, condition modifiée ou badge
  ajouté. Si ce catalogue termine aussi une leçon, la leçon et le badge sont enregistrés
  ensemble ; sinon, le badge est enregistré seul. Si l'écriture est refusée, rien de nouveau
  n'est affiché et le site réessaie à la prochaine ouverture. Là aussi, lire les réussites,
  vérifier la condition et enregistrer le badge forment une seule opération. Si la progression
  a été effacée entre-temps, aucun badge n'est enregistré.
- **Obtenu une fois, gardé ensuite.** Le site enregistre l'identifiant du badge et la date de
  l'appareil au moment où la condition est constatée. Aucun changement du catalogue ou du
  barème ne le retire. Seul un effacement demandé par l'élève (`USER-001-F02`) le supprime.
- **Exercice devenu lecture.** Il ne compte plus dans Terminal Master. La condition porte sur les
  exercices de type Terminal publiés à cet instant.
- **Condition vide.** Si aucune leçon ou aucun exercice publié ne correspond, le badge n'est pas
  donné et n'est pas montré parmi les badges possibles. Un badge déjà obtenu reste affiché.

### Décrire un badge dans le catalogue

Un badge a un identifiant stable, un nom, une phrase de condition (« Terminer toutes les leçons
du module… »), sa forme courte pour l'annonce (« module… terminé ») et une règle, choisie parmi
deux : « toutes les leçons publiées d'un module » ou « tous les exercices d'un type publiés dans
un module ». Le module est désigné par son identifiant, jamais par sa place : un module ajouté
avant l'Introduction ne change pas First Boot.

La publication est refusée si un identifiant manque ou est en double, si l'une des deux phrases
manque, ou si la règle, le module ou le type d'exercice est inconnu. Les deux contrôles
d'identifiants de `GAME-001-F02` s'appliquent aussi aux badges : changement à confirmer, jamais
de réutilisation.

Un badge retiré garde son nom et ses phrases dans le catalogue, pour ceux qui l'ont obtenu. Il
n'est plus proposé et sa règle n'est plus contrôlée.

## Ce que voit l'élève

- **À l'obtention.** Le badge suit les points dans le même message, sans fenêtre. La suite à
  faire reste en dernier. Plusieurs badges sont nommés dans une seule phrase : « Badges
  obtenus : Terminal Master, [forme courte] ; Kernel Explorer, [forme courte]. »
- **Enregistrement refusé.** Aucun badge n'est annoncé. « Réessayer » refait la décision, comme
  pour les points.
- **Après un import.** Les nouveaux badges sont nommés dans le résumé et dans le message final.
- **Constaté à l'ouverture.** Le badge apparaît sur l'accueil, sans annonce : l'élève n'a rien
  fait à cet instant.
- **Sur l'accueil.** Une liste dans « Points et badges » : badges obtenus et condition, du plus
  ancien au plus récent ; à date égale, dans l'ordre du catalogue. Un badge gardé y figure même
  si aucune réussite n'est enregistrée.
- **Sur « Comment gagner des points ? ».** Une partie « Badges », après « Vos points » : les
  badges possibles, chacun avec son nom, « obtenu » s'il l'est, puis sa condition. Ni compteur,
  ni pourcentage, ni reproche.

La condition affichée est celle du catalogue actuel, même si elle a changé depuis l'obtention.

| Situation | Comportement attendu |
| --- | --- |
| Badge importé que le catalogue ne connaît pas | Gardé et exporté. Le résumé d'import et la liste de l'accueil indiquent « 1 badge est absent de ce catalogue. », sans nom inventé. Il s'affiche normalement dès que le catalogue le connaît. |
| Badge importé dont la condition n'est pas remplie | Gardé (DEC-019) : la progression ne certifie rien. |
| Même badge obtenu dans deux onglets ou deux sauvegardes | Un seul, avec la date la plus ancienne. |
| Page du barème, progression illisible, inaccessible ou d'une version plus récente | « Vos badges ne peuvent pas être affichés pour le moment. », puis les conditions, sans « obtenu » ni « non obtenu ». La raison est donnée par le message de la page (`GAME-001-F01`). |
| Page du barème, progression en cours de lecture | « Chargement de votre progression… », puis les conditions, sans « obtenu ». |
| Hors connexion | Badges obtenus et annoncés de la même façon. |

### Clavier, lecteur d'écran et petit écran

- Le badge est lu avec la réussite, une seule fois. Son dessin est décoratif : le nom et la
  condition sont écrits. « Obtenu » est écrit, pas seulement coloré.
- Les noms anglais sont signalés comme tels au lecteur d'écran, avec une condition en français.
- Les badges forment une liste, sous un titre de niveau 2. À 360 px, un nom long passe à la
  ligne.

## Recette future

`GAME-001` → `GAME-001-F03` → `GAME-001-US03`. Critère du cahier (§15) : les badges sont
débloqués selon les conditions. Aucun de ces cas n'est encore développé ni exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| GAME-001-T07 : décider d'un badge | TEST-GAME-001-18 | Cinq leçons sur six terminées, dernière leçon à exercice vérifié réussi → réussir son quiz → focus sur le bloc, message complet lu une fois, First Boot enregistré. Recharger, refaire le quiz → aucun badge annoncé. |
| GAME-001-T07 | TEST-GAME-001-19 | First Boot obtenu → publier une leçon de plus dans le module, changer le barème → badge gardé. Terminer cette leçon → pas de second badge. Modifier la condition, retirer toutes les leçons du module, puis retirer le badge du catalogue → toujours affiché sur l'accueil, avec son nom et la condition actuelle. |
| GAME-001-T07 | TEST-GAME-001-20 | Six exercices Terminal sur sept réussis dans Commandes Linux, aucun quiz réussi → réussir le septième → Terminal Master, aucune leçon terminée. Réussir l'exercice de la leçon 12, qui n'est pas de type Terminal → sans effet sur ce badge. |
| GAME-001-T07 | TEST-GAME-001-21 | Une seule leçon manquante dans Architecture Kernel → la retirer du catalogue, écriture refusée → badge absent ; rétablie, rouvrir → Kernel Explorer sur l'accueil, une fois, sans annonce. Six exercices Terminal sur sept réussis → le septième devient une lecture → Terminal Master, sans annonce. Dernière leçon du module Introduction à Linux, quiz réussi, exercice vérifié non réussi → il devient une lecture, écriture refusée → ni leçon terminée, ni badge ; rétablie, rouvrir → les deux, une fois. Badge dû à l'ouverture dans un onglet, progression effacée dans un autre avant l'écriture → aucun badge enregistré ; rouvrir → première visite. Module sans leçon publiée, badge jamais obtenu → ni donné ni proposé. |
| GAME-001-T07 | TEST-GAME-001-22 | Exercice vérifié de la dernière leçon déjà enregistré, écriture refusée → réussir le quiz → aucun badge annoncé. Écriture rétablie, « Réessayer » → focus sur « Enregistré sur cet appareil. Leçon terminée. 30 points gagnés. Badge obtenu : … », lu une fois. Coupure pendant l'enregistrement → rouvrir → leçon et badge présents, ou aucun des deux. Les deux dernières leçons du module terminées au même moment dans deux onglets → badge annoncé et enregistré une fois. |
| GAME-001-T07 | TEST-GAME-001-23 | Téléphone : leçons 1 et 2 terminées. Fichier : leçons 3 à 6, sans badge → importer → First Boot dans le résumé et le message final. Réimporter → rien. Import qui apporte deux badges → les deux dans la même phrase. Fichier avec un badge inconnu → gardé, signalé dans le résumé et sur l'accueil, présent dans un nouvel export. Appareil neuf, fichier bien formé avec un badge connu et aucune réussite → importer, ouvrir l'accueil → badge affiché, ni total ni « 0 point ». |
| GAME-001-T08 : contrôler les badges | TEST-GAME-001-24 | Identifiant absent ou en double, module, type d'exercice ou règle inconnus, phrase absente → demander la publication → refus nommant le badge à chaque fois. Changer l'identifiant d'un badge publié → confirmation demandée. Reprendre celui d'un badge retiré → refus. Badge retiré dont le module n'existe plus → publication possible. Ajouter un module avant l'Introduction → First Boot inchangé. |
| GAME-001-T09 : montrer les badges | TEST-GAME-001-25 | Clavier et lecteur d'écran, 360 px, « Très grande », First Boot obtenu → accueil, puis page du barème → liste atteinte par son titre, dessin non lu ; accueil : nom puis condition ; page du barème : nom, « obtenu », condition ; « obtenu » pour First Boot seulement ; aucun badge reporté, aucun compteur ; page non élargie. |
| GAME-001-T09 | TEST-GAME-001-26 | Progression illisible, puis inaccessible, puis d'une version plus récente → page du barème → message et conditions, sans « obtenu » ni « non obtenu ». Lecture ralentie → « Chargement de votre progression… ». Progression lisible sans badge → conditions, sans ces messages. |

## Décisions et hypothèses

**Déjà fixé :** First Boot, gardé si une leçon s'ajoute (DEC-009) ; badge en double à la date la
plus ancienne et contenu inconnu gardé (DEC-019) ; seule une réussite enregistrée donne droit à
une récompense (DEC-015).

**À arbitrer :**

| Choix proposé | Pourquoi | Autre possibilité |
| --- | --- | --- |
| Quatre badges au lancement | Ceux du cahier dont les cours sont prévus au lancement. | First Boot seulement. |
| First Boot lié au module Introduction à Linux, même si un module est ajouté avant, **ce qui précise DEC-009** | Le badge garde le même sens pour tous. | Suivre le module placé en premier. |
| Terminal Master limité au module Commandes Linux, **écart au cahier §6.3** | L'élève l'obtient dans le parcours du terminal. | Y ajouter la leçon 21, seul exercice Terminal d'un autre module. |
| Badges sans points | Les réussites en ont déjà rapporté. | Un bonus par badge. |
| Nommer le badge dans les messages de réussite et d'import, **ce qui complète DEC-015 et DEC-019** | L'élève voit aussitôt ce qu'il a obtenu. | Le montrer seulement sur l'accueil. |
| Montrer à l'avance les badges possibles, sans compteur | L'élève connaît le but sans pression. | Les garder secrets, ou afficher « 4 sur 6 ». |
| Garder les noms anglais du cahier, avec une condition en français | Noms déjà choisis par le cahier. | Les traduire. |
| Pas d'annonce pour un badge constaté à l'ouverture | Même règle que pour les points. | L'annoncer à l'ouverture. |
| Afficher un badge gardé même sans réussite enregistrée, par exemple après l'import d'un fichier modifié, **ce qui complète DEC-017** | Un badge gardé ne doit pas être caché. | Attendre la première réussite. |
| Signaler sur l'accueil un badge absent du catalogue, **ce qui complète DEC-017** | L'élève sait que rien n'est perdu. | Le signaler seulement à l'import. |
| Afficher la condition actuelle, même après un changement | Une seule phrase à tenir à jour. | Garder la phrase du jour de l'obtention. |

**Revue spécialisée.** Aucun point bloquant. `ela-exigences`, `ela-recompenses`,
`ela-progression-locale` et `ela-accessibilite` ont fait préciser le badge constaté à
l'ouverture, en cas de refus ou d'effacement dans un autre onglet, le badge gardé quand son
module se vide, les contrôles d'identifiants, les messages quand la progression ne peut pas être
lue et les choix qui touchent des décisions acceptées. Ces avis ne valent pas validation
humaine.

**Passation.**

- **`GAME-001-F01` :** ajouter la partie « Badges » à la page du barème, après « Vos points ».
- **`USER-001-F01` :** écrire « module Introduction à Linux terminé » dans l'exemple ; afficher
  un badge gardé même sans réussite enregistrée, et signaler un badge absent du catalogue.
- **`UI-001` :** dessin des quatre badges, lisible sans couleur.
- **`EDU-001` :** ajouter les badges aux contrôles de publication ; garder ceux qui sont retirés ;
  indiquer le type « Terminal » des exercices concernés.
- **`PROJ-001` et cours suivants :** ajouter les badges reportés avec leur contenu.

Les deux premiers reports attendent l'accord du mainteneur sur les choix ci-dessus.

**Suite :** [PROJ-001-F01](PROJ-001-decouverte-systeme.md), premier projet guidé.
