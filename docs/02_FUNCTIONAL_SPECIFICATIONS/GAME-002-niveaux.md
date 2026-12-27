# GAME-002-F01 — Voir son niveau progresser

**Règles acceptées (DEC-049), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §6.2](../Cahier_de_charge.md) · [Barème](GAME-001-bareme.md) · [Points gagnés une seule
fois](GAME-001-attribution.md) · [Badges](GAME-001-badges.md) · [Page d'accueil](USER-001-tableau-de-bord.md).

**GAME-002-US01.** En tant qu'apprenant, je veux un niveau qui monte avec ce que j'ai réussi, pour voir le chemin
parcouru sur plusieurs semaines.

**Prérequis.** Les points et les badges fonctionnent (`GAME-001`).
**Déclencheur.** Une réussite, un import ou l'ouverture du site.
**Données.** Total de points et badges obtenus. Rien de nouveau n'est enregistré.

**Périmètre.** Les niveaux, leurs conditions et leur affichage. Ce sont les niveaux **de l'élève**, à ne pas
confondre avec les niveaux 0 à 13 du programme. Un niveau est un repère dans le site, **pas un diplôme**.

## Un exemple

Awa a 390 points : elle est au niveau 2, « Linux Beginner ».

| Ce qu'elle fait | Ce qu'elle voit |
| --- | --- |
| Elle réussit un quiz qui termine la leçon. | « Quiz réussi. Leçon terminée. 30 points gagnés. Vous passez au niveau 3 : Linux Developer. » |
| Elle continue jusqu'à 820 points, sans finir le module Architecture Kernel. | Toujours le niveau 3. Sur la page des points : « Niveau suivant : 4, Kernel Apprentice. Il faut 800 points : atteint ; le badge Kernel Explorer : à obtenir, en terminant toutes les leçons du module Architecture Kernel. » |
| Elle termine ce module. | « … Badge obtenu : Kernel Explorer, module Architecture Kernel terminé. Vous passez au niveau 4 : Kernel Apprentice. » |

## Les niveaux

| Niveau | Nom | À partir de | Avec le badge | Possible avec les cours du lancement |
| --- | --- | ---: | --- | --- |
| 1 | Linux Explorer | 1 point, donc dès la première réussite qui en rapporte | — | Oui |
| 2 | Linux Beginner | 100 points | — | Oui |
| 3 | Linux Developer | 400 points | — | Oui |
| 4 | Kernel Apprentice | 800 points | Kernel Explorer | Oui |
| 5 | Kernel Developer | 1 500 points | Driver Developer | Non : attend le cours sur les pilotes |
| 6 | Embedded Linux Engineer | À fixer | Device Tree Master et Buildroot Builder | Non |
| 7 | Embedded Linux Expert | À fixer | Yocto Specialist ou Real-Time Engineer | Non |
| 8 | Linux System Architect | À fixer | Linux Architect | Non |

- **Pourquoi un badge ?** Les points mesurent la quantité. Sans condition, un élève deviendrait « Kernel
  Apprentice » sans avoir ouvert un cours sur le noyau. Le cahier demande un niveau fondé sur l'expérience acquise.
- **Dans l'ordre.** Le niveau affiché est le plus haut dont toutes les conditions sont remplies, **ainsi que celles
  des niveaux précédents**.
- **Seuils provisoires.** Les contenus prévus au lancement valent 1 760 points. Une leçon rapporte 30 ou 50
  points : le niveau 2 arrive après deux à quatre leçons. À ajuster après un essai avec des débutants.
- **Un nouveau niveau n'est publié que s'il est possible** avec les contenus publiés. Les autres ne sont ni
  montrés, ni annoncés « bientôt ».
- **Un niveau déjà publié reste dans le catalogue** si ses cours sont retirés. Ceux qui remplissent ses conditions
  le gardent ; il n'est plus proposé aux autres, ni les suivants. Un élève qui a déjà le badge peut encore
  l'atteindre avec ses points. Un badge retiré, mais encore connu du catalogue, compte toujours.

## Règles

- **Calculé, jamais enregistré.** Le niveau vient du total et des badges, comme le total vient des réussites
  (DEC-018). Il est donc le même après un import, sur un autre appareil à jour, ou hors connexion.
- **Il ne baisse pas à cause d'une erreur, d'une pause ou du retrait d'un cours.** Les points et les badges restent
  acquis.
- **Il peut baisser si une valeur du barème baisse, si un seuil monte ou si une condition s'ajoute.** Chacun de ces
  changements demande l'accord du mainteneur, une date et une raison, affichées sur la page du barème. Le site
  montre le nouveau niveau, sans annonce ni reproche. Un niveau retrouvé ensuite est annoncé comme les autres.
- **Il ne débloque rien.** Tous les cours restent ouverts à tous (DEC-007). Il ne rapporte pas de points.
- **Personne n'est comparé.** Ni classement, ni moyenne, ni partage automatique.

**Dans le catalogue,** chaque niveau a un numéro, un identifiant, un nom, un seuil et, s'il y a lieu, ses badges,
tous demandés ou un seul au choix. La publication est refusée si un identifiant ou un nom manque ou est en double,
si les numéros ne se suivent pas, si un seuil n'est pas un nombre entier plus grand que le précédent, si un badge
est inconnu, si un **nouveau** niveau est impossible, ou si une condition change sans date ni raison. Les règles
d'identifiants de [GAME-001-F02](GAME-001-attribution.md) s'appliquent.

## Ce que voit l'élève

- **Accueil, « Points et badges » :** « Votre niveau : 3, Linux Developer », puis, sur la ligne suivante, les
  points et le lien « Comment gagner des points ? ». Tant qu'aucune réussite ne rapporte de points : ni niveau, ni
  « 0 point », même si un badge gardé est affiché.
- **« Comment gagner des points ? » :** une partie « Niveaux », de titre de niveau 2, après « Badges ». Elle montre
  les niveaux proposés, leur condition et « votre niveau », même si celui-ci n'est plus proposé. Elle dit : « Votre
  niveau dépend de vos réussites sur ce site. Il n'indique pas la difficulté d'un cours et n'est pas un diplôme. »
- **Niveau suivant :** seulement sur cette page. Chaque condition a sa ligne, avec « atteint », « obtenu » ou « à
  obtenir », et la façon d'obtenir le badge. Pour les points, le seuil suffit : l'écart n'est pas calculé. Ni
  compte à rebours, ni pourcentage, ni barre à remplir. S'il n'y a plus de niveau suivant proposé : « Vous avez
  atteint le dernier niveau disponible. »
- **À l'obtention :** un seul bloc, sans fenêtre, une ligne par information : réussite, points, badge, niveau, puis
  la suite. Il reçoit le focus et est lu une fois. Si plusieurs niveaux sont franchis, seul le plus haut est
  annoncé.

| Situation | Comportement attendu |
| --- | --- |
| Réussite non enregistrée | Aucun niveau annoncé. « Réessayer » refait la décision. |
| Import | Le résumé et le message final donnent le nouveau niveau, s'il monte. |
| Niveau qui change à l'ouverture, après un nouveau catalogue | Affiché sur l'accueil, sans annonce. |
| Aucune réussite, ou seulement un badge gardé | Page du barème : les niveaux et leurs conditions, sans « votre niveau ». « Le niveau 1 commence à votre première réussite qui rapporte des points. » |
| Progression en cours de lecture | « Chargement de votre progression… », conditions sans « atteint » ni « obtenu ». |
| Progression illisible, inaccessible ou d'une version plus récente | « Votre niveau ne peut pas être affiché pour le moment. », puis les conditions seules. |
| Badge importé que le catalogue ne connaît pas | Il ne compte pas pour le niveau tant qu'il est inconnu. |
| Deux onglets | Le niveau est annoncé une seule fois, par l'onglet qui enregistre la réussite. |
| Hors connexion | Même calcul avec le catalogue gardé. |

**Clavier, lecteur d'écran et petit écran.** Le niveau est écrit, avec son numéro et son nom ; un dessin n'apporte
rien de plus. Il est lu une seule fois, avec la réussite. Son nom anglais est signalé comme tel. À 360 px, la liste
des niveaux se lit de haut en bas, sans tableau large.

## Traçabilité et recette future

`GAME-002` → `GAME-002-F01` → `GAME-002-US01` (T01 à T03). Cahier §6.2. **Aucun de ces essais n'est encore
exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| GAME-002-T01 : calculer le niveau | TEST-GAME-002-01 | 90 points → réussir un quiz et terminer la leçon → 120 points, niveau 2. 90 et 390 points → niveaux 1 et 2 ; 100 et 400 → niveaux 2 et 3. |
| GAME-002-T01 | TEST-GAME-002-02 | 820 points sans Kernel Explorer → niveau 3. Obtenir le badge → niveau 4. Badge obtenu à 350 points → niveau 2, puis 4 seulement à 800. Catalogue d'essai, 1 500 points : badge du niveau 5 obtenu sans celui du niveau 4 → niveau 3. |
| GAME-002-T01 | TEST-GAME-002-03 | Niveau 3 → retirer une leçon, échouer à un quiz, ne rien faire pendant un mois → niveau 3. Élève à 420 points : baisser le barème jusqu'à un total sous 400, ou relever à 500 le seuil du niveau 3 → niveau 2, date et raison affichées, aucune annonce ; atteindre de nouveau le seuil → niveau 3 annoncé. Niveau 4, puis tout le module Architecture Kernel retiré → publication acceptée, niveau gardé ; élève de niveau 3 sans le badge → niveau 4 absent, message du dernier niveau. |
| GAME-002-T01 | TEST-GAME-002-04 | Niveau 3 → exporter, effacer, importer → même niveau ; aucun niveau écrit dans le fichier. Même réussite dans deux onglets → une seule annonce. Badge demandé mais inconnu du catalogue → il ne compte pas ; catalogue à jour → niveau affiché, sans annonce. Réseau coupé → même niveau. |
| GAME-002-T02 : montrer le niveau | TEST-GAME-002-05 | Aucune réussite → ouvrir l'accueil → aucun niveau. Franchir deux niveaux par un import → seul le plus haut annoncé. Écriture refusée → aucun niveau annoncé. Progression en cours de lecture, illisible, puis plus récente → conditions seules et message prévu. Dernier niveau atteint → message prévu. |
| GAME-002-T02 | TEST-GAME-002-06 | Clavier, lecteur d'écran, 360 px, « Très grande » → terminer la leçon qui donne un badge et un niveau → bloc lu une fois, une ligne par information : réussite, points, badge, niveau, suite ; nom anglais lu en anglais. Page du barème → conditions lisibles, aucun compte à rebours, aucun niveau « bientôt ». |
| GAME-002-T03 : contrôler les niveaux | TEST-GAME-002-07 | Seuil égal au précédent, décimal ou absent, numéro, nom ou identifiant manquant, identifiant en double, badge inconnu, nouveau niveau impossible, condition changée sans date ni raison → contrôler → refus dans chaque cas, niveau nommé. |

## Décisions et hypothèses

**Déjà fixé :** niveau après le lancement (DEC-017) ; total recalculé (DEC-018) ; barème et baisse sous accord du
mainteneur (DEC-021, DEC-022) ; annonce dans le même bloc (DEC-023) ; badges gardés (DEC-024).

**Hypothèses :** les seuils sont assez espacés pour donner un repère, pas une course ; les noms des cours restent
provisoires.

**Accepté ensuite (DEC-049) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Points **et** badge à partir du niveau 4 | Le nom du niveau correspond à un cours terminé. | Points seulement. |
| Noms anglais du cahier, avec « pas un diplôme » | Déjà choisis par le cahier, comme les badges. | Des noms français plus modestes. |
| Seuils 100, 400, 800 et 1 500, à essayer ; badges des niveaux 5 à 8 à confirmer avec leurs cours | Premier niveau rapide, puis plus espacés. | Des seuils réguliers. |
| Niveaux impossibles non montrés | Aucune promesse sans date. | Les huit niveaux, dont quatre fermés. |
| Niveau déjà publié gardé dans le catalogue si ses cours sont retirés | Un retrait urgent ne fait pas redescendre un élève. | Retirer aussi le niveau. |
| Niveau calculé, qui peut baisser si le barème, un seuil ou une condition change, avec l'accord du mainteneur, **ce qui étend DEC-022** | Une seule règle pour les points et le niveau. | Garder le plus haut niveau atteint. |
| Niveau suivant montré seulement sur la page du barème, sans compte à rebours, **ce qui complète DEC-022** | Informer sans presser. | Une barre de progression sur l'accueil. |
| Niveau affiché sur l'accueil, **ce qui complète DEC-017** | Demandé par le cahier §3.1. | Page du barème seulement. |
| Niveau annoncé avec la réussite ou l'import, le plus haut seulement, **ce qui complète DEC-019, DEC-023 et DEC-024** | L'élève voit aussitôt l'effet de sa réussite. | Le montrer seulement sur l'accueil. |
| Un niveau ne débloque aucun cours et ne rapporte pas de points | Les cours restent ouverts à tous. | Des cours réservés à un niveau. |

## Revue spécialisée

**Consultés :** `ela-recompenses`, `ela-exigences` et `ela-ux-navigation`.

| Constat | Traitement |
| --- | --- |
| **Bloquant :** retirer un cours faisait baisser un niveau, ou bloquait le retrait | Le niveau publié reste (TEST-03). |
| Baisse par un seuil non couverte par DEC-022 | Règle étendue, acceptée ensuite (DEC-049) (TEST-03 et 07). |
| Niveau de l'élève confondu avec la difficulté d'un cours | « Votre niveau » et phrase d'explication. |
| Condition du niveau suivant peu utile à un débutant | Une ligne par condition, avec la façon de l'obtenir. |
| Choix et cas d'erreur absents | Ajoutés au tableau et aux tests. |

Contre-relecture favorable des trois profils. Dernières précisions reprises de leurs textes, sans nouvelle
relecture.

## Passation

- **`GAME-001-F01` et `F03`, `USER-001-F01` et `F03` :** partie « Niveaux », ligne d'accueil et messages, au moment
  de développer ce lot.
- **Cours sur les pilotes, Buildroot, Yocto et temps réel :** fixer les seuils 6 à 8 quand leurs points seront
  connus.
- **Essai avec des débutants :** seuils, compréhension de « niveau » et de « badge ».

**Suite :** `GAME-002-F02`, défis guidés.

## Sources

Cahier §6.2 et règles internes citées plus haut. Aucune source externe n'est nécessaire.
