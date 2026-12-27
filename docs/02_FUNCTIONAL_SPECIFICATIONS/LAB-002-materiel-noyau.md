# LAB-002-F03 — Relier un matériel à son pilote, puis à un programme

**Règles acceptées, non développées · illustration du MVP.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §§4 et 5.4](../Cahier_de_charge.md) ·
[Nœuds et propriétés](LAB-002-noeuds-proprietes.md) · [Démarrage](LAB-002-demarrage.md) ·
[Illustrations](UI-001-illustrations-mouvement.md).

**LAB-002-US03.** En tant que débutant, je veux voir ce qui se passe entre un composant décrit
dans le Device Tree et le programme qui l'utilise, pour savoir où chercher quand il manque un maillon.

**Compétence observable.** Dire ce que fait le noyau d'un nœud, ce qu'est un pilote associé, et par
où passe la lecture d'un programme.
**Public et prérequis.** Parcours Noyau, puis Bootloader et Device Tree. Les leçons 4 et 15 sont
conseillées, jamais bloquantes (DEC-007). Ni carte, ni compte, ni outil installé.
**Déclencheur.** Lire le passage d'une leçon publiée qui contient l'une des deux figures.
**Données.** Textes, figures fixes et sources de cette fiche.

**Périmètre.** Deux figures fixes et leurs textes. Pas de simulateur de panne, d'éditeur, de noyau
exécuté ni de commande à lancer. L'écriture d'un pilote relève de `LAB-003`, après le lancement.

## Exemple

Le boîtier 07 a un contrôleur I²C et, sur ce bus, un capteur de température LM75.

> Le nœud du contrôleur est bien écrit. Pourtant, le programme ne trouve aucune température. Le
> matériel est-il en panne ? Pas forcément : il manque peut-être le pilote.

La première figure montre comment le noyau trouve un pilote. La seconde montre le trajet d'une
lecture, une fois tout en place.

## Où montrer chaque figure

Les numéros sont ceux du [plan de couverture](EDU-001-couverture-mvp.md). Ces leçons sont prévues,
pas publiées.

| Leçon | Ce qu'elle montre |
| --- | --- |
| 4 — Du capteur à l'écran | Rien de plus : son schéma à trois acteurs reste le premier contact. |
| 15 — De quel côté de la frontière ? | Figure 2 en version courte, avec son propre texte. |
| 16 — Suivre un appel système | Figure 2 entière. |
| 19 — Quand le matériel demande l'attention | Figure 2, avec le paragraphe « Et l'interruption ? ». |
| 20 — Intégré au noyau ou en module ? | Pas de figure, une phrase : « Un pilote ne sert que s'il est présent dans le noyau : intégré, ou chargé comme module. Sinon, le matériel est là, mais Linux ne sait pas s'en servir. » |
| 30 — Du nœud au pilote | Figure 1 entière et le tableau « S'il manque un maillon ». |

**Exercices protégés.** Aucun ne reprend un exemple de cette fiche :

- leçon 16 : l'exercice fait ordonner le trajet d'un `read()` sur un fichier de `/dev`, avec des
  événements plus précis que les lignes de la figure ;
- leçons 15, 19 et 20 : les opérations à classer, la ligne à repérer et les modules à reconnaître ne
  sont pas ceux de cette fiche ;
- leçon 30 : l'exercice porte sur un autre matériel que le contrôleur I²C et le capteur ;
- projet 1, étape 4, et projet 2 : aucune aide ne propose ces figures. Elles montrent une partie des
  réponses. Les renvois déjà acceptés vers les leçons ne changent pas.

## Figure 1 : du nœud au pilote

**Titre visible :** « Exemple illustré : comment le noyau trouve un pilote ». Référence : Linux 6.12.

On suppose que le nœud du contrôleur est activé. Dans `carte.dtsi`, au départ du projet, il est
désactivé.

| Étape | Où | Ce qui se passe |
| --- | --- | --- |
| 1 — Le matériel existe | Matériel | Le contrôleur I²C est dans la puce, que Linux le connaisse ou non. |
| 2 — Un nœud le décrit | Device Tree | Le nœud `i2c@10020000` dit ce qu'il est, avec `compatible = "snps,designware-i2c"`, et où il est, avec `reg`. |
| 3 — Le noyau prépare les deux côtés | Noyau | Il tire du nœud une fiche interne qui représente ce matériel. Il l'appelle aussi **périphérique** : ici, ce mot désigne la fiche, pas la puce. De son côté, le **pilote**, intégré au noyau ou apporté par un module chargé, annonce les valeurs de `compatible` qu'il accepte. |
| 4 — Le noyau les associe | Noyau | La valeur du nœud figure dans la liste du pilote : le noyau lui confie le périphérique. |
| 5 — Le pilote prépare le matériel | Noyau | Le noyau appelle la fonction `probe` du pilote. Elle prépare le contrôleur. En cas d'échec, il n'y a pas d'association. |
| 6 — Le bus devient utilisable | Noyau | Le noyau crée les périphériques décrits sous ce bus, comme le capteur. Chacun trouve son pilote de façon semblable. |

```text
Materiel :      controleur I2C
                   . decrit par
Device Tree :   noeud i2c@10020000, compatible = "snps,designware-i2c"
                   | le noyau en tire
                   v
Noyau :         peripherique  <-- meme valeur ? -->  pilote
                   | oui : probe, puis association
                   v
                bus I2C utilisable --> peripherique du capteur --> son pilote
```

**Description complète.** Le contrôleur I²C est un matériel. Un nœud du Device Tree le décrit. Au
démarrage, le noyau en tire un périphérique. Il compare la valeur de `compatible` à celles que ses
pilotes annoncent. Si l'une correspond, il appelle la fonction `probe` de ce pilote, qui prépare le
contrôleur et enregistre le bus. Le noyau recommence alors pour les composants décrits sous ce bus.
Si `probe` échoue, il n'y a pas d'association.

**À retenir :**

- Le DTS ne contient pas le pilote. Il donne une valeur qui permet de le trouver.
- L'ordre entre le périphérique et le pilote n'est pas fixe. Un module chargé plus tard est comparé
  aux périphériques déjà créés.
- `compatible` n'est ni le nom du pilote, ni celui du module. Ici, le pilote s'appelle
  `i2c_designware`.
- Cette comparaison vaut pour ce type de contrôleur. D'autres bus, comme l'USB, reconnaissent
  eux-mêmes ce qui est branché.

### S'il manque un maillon

| Situation | Ce que fait le noyau | Ce que voit le programme | Où regarder d'abord |
| --- | --- | --- | --- |
| Nœud du contrôleur avec `status = "disabled"` | Il ne crée pas de périphérique. | Ni bus, ni capteur. | `status` du nœud. |
| Aucun pilote présent n'accepte la valeur du contrôleur, ou son module n'est pas chargé | Il garde un périphérique sans pilote. | Ni bus, ni capteur. | Pilote intégré, ou module chargé ? |
| Faute dans le `compatible` du contrôleur | Il cherche une valeur qu'aucun pilote n'annonce. | Ni bus, ni capteur. | `compatible`, comparé au *binding*. |
| Pilote du capteur absent | Le bus fonctionne. Le capteur reste sans pilote. | Pas de température. | Pilote du capteur, intégré ou en module ? |
| Capteur décrit mais débranché | Le bus fonctionne. Le pilote du capteur ne reçoit pas de réponse et `probe` échoue. | Pas de température. | Câblage et alimentation du capteur. |

La même absence a donc plusieurs causes. Ce tableau indique où commencer ; il ne donne pas de
diagnostic. Il n'a ni bouton, ni panne à déclencher.

## Figure 2 : le trajet d'une lecture

**Titre visible :** « Exemple illustré : lire une température ». Les deux pilotes sont en place.

| Zone | Acteur | Rôle |
| --- | --- | --- |
| Espace utilisateur | Application | Elle demande à lire un fichier sous `/sys`. |
| Espace utilisateur | Bibliothèque C | Elle transmet en général la demande par un **appel système**. |
| *Frontière* | Appel système | Le programme ne franchit pas la frontière lui-même : il demande, le noyau agit. |
| Noyau | hwmon, interface des capteurs | Elle relie le fichier au pilote du capteur. |
| Noyau | Pilote du capteur | Il sait quelle valeur demander au composant et comment la traduire en millièmes de degré. |
| Noyau | Pilote du contrôleur I²C | Il commande le contrôleur pour faire l'échange sur le bus. |
| Matériel | Contrôleur I²C, puis capteur | Le contrôleur interroge le capteur, qui répond. |

```text
Espace utilisateur :  application -> bibliotheque C
                        +----------------+  appel systeme
----------------------- v ------------------- frontiere
Noyau :               hwmon -> pilote du capteur -> pilote du controleur
                                                      v
Materiel :                                          controleur I2C -> bus -> capteur

La reponse revient par les memes acteurs, en sens inverse.
```

**Description complète.** Dans l'espace utilisateur, l'application demande à lire un fichier sous
`/sys`. La bibliothèque C transmet la demande par un appel système : c'est là que se trouve la
frontière avec le noyau. Dans le noyau, hwmon s'adresse au pilote du
capteur, qui utilise le pilote du contrôleur I²C. Côté matériel, le contrôleur interroge le capteur
sur le bus. La réponse remonte par les mêmes acteurs jusqu'à l'application, sous forme de texte.

**Version courte, leçon 15.** Titre : « Qui touche au matériel ? » Texte : « L'application est dans
l'espace utilisateur. Les pilotes sont dans le noyau. Le contrôleur et le capteur sont du matériel.
L'application ne commande pas le capteur elle-même : elle demande au noyau, de l'autre côté de la
frontière. »

**À retenir :**

- Il y a deux pilotes : un pour le bus, un pour le capteur.
- Le fichier sous `/sys` n'est pas rangé sur un disque. Le lire fait travailler le pilote.
- Certains pilotes rendent une valeur gardée depuis peu. Ce n'est pas le cas de `lm75` pour la
  température.

**Et l'interruption ?** Un échange sur le bus prend du temps. Le contrôleur peut prévenir le
processeur quand il a fini, par une interruption. Elle part donc du matériel vers le noyau, sans
qu'un programme l'ait demandée à cet instant. Le noyau appelle alors le code prévu par le pilote.

## Lecture guidée

**Leçon 16.** « Pourquoi y a-t-il deux pilotes ? » Explication à ouvrir : « L'un sait utiliser le
bus. L'autre sait ce que signifient les réponses du capteur. »

**Leçon 30.** « Le nœud est juste et activé, mais aucun pilote n'accepte sa valeur de `compatible`.
Le contrôleur existe-t-il ? Linux sait-il s'en servir ? »

Explication à ouvrir : « Oui, le contrôleur est dans la puce et le noyau a créé un périphérique. Mais
sans pilote, le noyau ne sait pas le commander. Il faut ajouter le pilote, pas changer le nœud. »

**« Comparer avec l'explication »** ouvre chaque réponse, même sans script. L'état, ouvert ou fermé,
est lu ; le focus reste sur la commande.

Ces questions n'enregistrent rien : ni réponse, ni score, ni point. Elles ne changent pas
« Reprendre ».

## Affichage

- Les deux figures sont fixes, même si les animations sont autorisées. Aucune étape à faire défiler.
- Figure, tableau et description sont visibles ensemble, dans l'ordre de lecture. Le texte suffit
  sans l'image.
- « Matériel », « Noyau » et « Espace utilisateur » sont écrits. La couleur et la position ne portent
  aucune information seules.
- À 360 px en « Très grande », les zones se placent l'une sous l'autre et chaque ligne de tableau
  devient un bloc, où chaque valeur garde l'intitulé de sa colonne, à l'écran comme à
  l'écoute. La page ne s'élargit jamais.
- Un lecteur d'écran lit le titre, le nom court de la figure, le tableau, puis la description. Les
  flèches du dessin ne sont pas lues : la description dit qui agit sur quoi. Leçon 30 : même conseil
  de ponctuation que `LAB-002-F02`, pour distinguer `designware-i2c` et `i2c_designware`.
- Depuis une étape de projet qui propose une de ces leçons, le lien porte « (nouvel onglet) » dans
  son texte (DEC-026). Le focus va au titre du passage ; l'étape garde sa saisie et son focus.

## Cas particuliers

| Situation | Résultat attendu |
| --- | --- |
| Image absente ou refusée | Texte complet lisible, « Réessayer l'illustration » (`UI-001-F04`). Le travail en cours est gardé. |
| Script indisponible | Figures, tableaux et réponse à ouvrir restent utilisables. |
| Hors connexion | Les figures et leurs textes font partie de la leçon gardée (`CORE-001-F03`). |
| Progression inaccessible | Aucun effet sur la lecture. |
| Nouvelle version de Linux de référence | Relire les deux figures et leurs sources avant de changer le numéro affiché (DEC-029). |

## Recette future

`LAB-002` → `LAB-002-F03` → `LAB-002-US03`. Critère de la WBS : illustrer les cours, sans simulation
enrichie. Aucun de ces cas n'est encore développé ni exécuté. Aucun noyau n'a été démarré.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| LAB-002-T11 : montrer l'association | TEST-LAB-002-27 | Leçon 30, figure 1 → lire sans l'image → matériel, nœud, périphérique et pilote distingués ; `compatible` compare, il ne lance rien ; `probe` peut échouer. |
| LAB-002-T11 | TEST-LAB-002-28 | Figure 1 → chercher l'ordre entre périphérique et pilote → présenté comme variable, module chargé plus tard compris. |
| LAB-002-T11 | TEST-LAB-002-29 | Extrait de départ, `i2c0` désactivé → comparer à la figure → l'hypothèse « nœud activé » est écrite ; aucun texte ne dit que le fichier de départ rend le bus utilisable. |
| LAB-002-T12 : expliquer un maillon absent | TEST-LAB-002-30 | Tableau des maillons → lire chaque ligne → nœud désactivé : pas de périphérique ; pilote absent ou faute dans `compatible` : périphérique sans pilote ; pilote du capteur absent : bus présent ; capteur débranché : échec de `probe`. Chaque ligne dit où regarder d'abord. Aucun diagnostic automatique, aucune panne à lancer. |
| LAB-002-T13 : montrer le trajet d'une lecture | TEST-LAB-002-31 | Leçon 16, figure 2 → lire sans l'image → aller et retour dans l'ordre, deux pilotes distincts, frontière placée à l'appel système. |
| LAB-002-T13 | TEST-LAB-002-32 | Leçon 19, figure 2 → lire « Et l'interruption ? » → départ du matériel, traitement dans le noyau ; aucune interruption attribuée à l'application. |
| LAB-002-T13 | TEST-LAB-002-33 | Leçon 15 → version courte de la figure 2 → son titre et son texte propres ; « appel système » absent. Leçon 20 → une phrase, ni figure, ni nœud, ni `compatible`. |
| LAB-002-T14 : protéger exercices et acquis | TEST-LAB-002-34 | Exercices des leçons 15, 16, 19, 20 et 30, projet 1 étape 4, projet 2 → comparer aux figures → aucun exemple repris, aucune aide ne propose les figures. Une figure qui donne une réponse → refus à la relecture. |
| LAB-002-T14 | TEST-LAB-002-35 | Réponse saisie dans l'exercice voisin → lire les figures, ouvrir la réponse guidée → réponse gardée ; points, badges et « Reprendre » inchangés. Lien « (nouvel onglet) » depuis une étape de projet → focus sur le titre du passage, saisie et focus de l'étape intacts. Progression inaccessible → même lecture. |
| LAB-002-T15 : lire partout | TEST-LAB-002-36 | Clavier, lecteur d'écran, 360 px, « Très grande », puis 320 px CSS et zoom → zones nommées, description lue une fois, intitulés de colonne lus dans chaque bloc, réponse guidée ouverte au clavier, état lu, page jamais élargie. Ponctuation activée → `designware-i2c` et `i2c_designware` distingués. Animations autorisées → figures toujours fixes. |
| LAB-002-T15 | TEST-LAB-002-37 | Image refusée, puis script coupé, puis réseau coupé avec la leçon gardée → même explication lisible, travail intact. « Réessayer l'illustration » → pas de rechargement. |
| LAB-002-T15 | TEST-LAB-002-38 | Figure sans description, source d'une autre version de Linux, flèche inversée, ou lien vers une leçon en brouillon → relecture avant publication → défaut nommé, figure non publiée. La relecture technique est faite par une personne. |

## Décisions

**Déjà fixé :** pas de compilation dans le site (DEC-001, DEC-002) ; leçons du lancement (DEC-006) ;
prérequis conseillés (DEC-007) ; règles des projets et « Reprendre » (DEC-026) ; Linux 6.12 comme
référence (DEC-029) ; figures fixes, description visible (DEC-037) ; carte du projet comme exemple
(DEC-039).

**Hypothèses :** nœud du contrôleur activé (figure 1) ; deux pilotes en place et capteur réellement
interrogé (figure 2) ; compréhension par un débutant, à vérifier.

**Accepté ensuite (DEC-040) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Deux figures : trouver le pilote, puis suivre une lecture | Ce sont deux moments différents ; un seul dessin les mélangerait. | Une grande figure unique. |
| Le contrôleur I²C, puis le capteur, comme fil conducteur | Le même boîtier sert déjà dans la leçon 4 et les deux projets. | Un autre matériel à chaque leçon. |
| Tableau « S'il manque un maillon », sans panne à déclencher | Aide à chercher une cause, sans simulateur. | Attendre un simulateur, après le lancement. |
| Leçon 4 laissée telle quelle, figures réparties entre les leçons 15, 16, 19 et 30 ; une phrase à la leçon 20 | Le premier contact reste simple. | Montrer la figure complète dès la leçon 4. |
| Figures jamais proposées en aide dans le projet 1, étape 4, ni dans le projet 2 | Elles donnent une partie des réponses. | Les proposer après la réussite de l'étape. |

## Revue spécialisée

Profils consultés en lecture seule sur le texte complet : `ela-pilotes`, `ela-noyau`, `ela-pedagogie`,
`ela-exigences`, `ela-accessibilite`. Aucun point bloquant. Corrections reprises :

- noms du pilote, du module et de `compatible` distingués ; flèche de l'appel système replacée ;
- « S'il manque un maillon » précise le nœud concerné et dit où regarder d'abord ;
- leçon 20 sans mot des leçons 28 à 30 ; version courte écrite pour la leçon 15 ;
- zones, frontière et échec de `probe` ajoutés aux descriptions lues sans l'image.

Le mainteneur a ensuite accepté les choix ci-dessus (DEC-040). Ni cet accord ni ces avis ne remplacent
la relecture par une personne qui connaît le noyau.

## Passation

- **`EDU-002` :** exercices des leçons 15, 16, 19, 20 et 30 rédigés avec d'autres exemples que ces figures.
- **`EDU-003-F02` :** « périphérique » au sens du noyau et `probe` sont définis dans la leçon 30. Leur
  ajout au glossaire est à décider avec son responsable. D'ici là, aucun renvoi du glossaire sur
  « périphérique » dans la leçon 30, où le mot a un autre sens.
- **`UI-001` :** dessiner les deux figures, puis essayer l'ordre de lecture et le petit écran.
- **`LAB-003` :** écriture d'un pilote et pannes simulées, après le lancement.
- **Relecture humaine :** une personne qui connaît le noyau relit les deux figures avant publication.

**Suite :** `OSS-001-F01`, licence et attribution.

## Sources

Consultées le 27 décembre 2026. Rien n'a été exécuté. Les textes et schémas sont originaux.

- Linux 6.12, [association d'un pilote](https://docs.kernel.org/6.12/driver-api/driver-model/binding.html)
  et [pilotes de plateforme](https://docs.kernel.org/6.12/driver-api/driver-model/platform.html) :
  comparaison à l'arrivée du périphérique ou du pilote, puis `probe`.
- Linux 6.12, [usage du Device Tree](https://docs.kernel.org/6.12/devicetree/usage-model.html) : des
  nœuds aux périphériques.
- Code de Linux 6.12 : [création depuis les
  nœuds](https://github.com/torvalds/linux/blob/v6.12/drivers/of/platform.c), nœuds désactivés
  ignorés ; [composants décrits sous un bus
  I²C](https://github.com/torvalds/linux/blob/v6.12/drivers/i2c/i2c-core-of.c) ; [pilote du
  contrôleur](https://github.com/torvalds/linux/blob/v6.12/drivers/i2c/busses/i2c-designware-platdrv.c),
  valeur acceptée et nom ; [pilote
  lm75](https://github.com/torvalds/linux/blob/v6.12/drivers/hwmon/lm75.c), dont `probe` lit le
  capteur et s'arrête s'il ne répond pas.
- Linux 6.12, [interface hwmon](https://docs.kernel.org/6.12/hwmon/sysfs-interface.html) et
  [sysfs](https://docs.kernel.org/6.12/filesystems/sysfs.html) : lecture d'une valeur par un fichier.
