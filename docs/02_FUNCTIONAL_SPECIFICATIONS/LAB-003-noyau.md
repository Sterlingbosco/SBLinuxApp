# LAB-003-F01 — S'exercer sur le noyau, sans le compiler

**Règles acceptées (DEC-052), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §7.4](../Cahier_de_charge.md) · [Règles des exercices](EDU-002-exercice.md) · [Matériel et
noyau](LAB-002-materiel-noyau.md).

**LAB-003-US01.** En tant qu'apprenant, je veux configurer un petit noyau d'exemple, suivre un appel système et
lire un journal, pour comprendre ce que je ferai plus tard sur un vrai noyau.

**Prérequis.** Les leçons sur le noyau du niveau 2.
**Déclencheur.** Un exercice d'une leçon.
**Données.** Une fiche d'exercice : options, relevés, réponses attendues.

**Périmètre.** **Simulation.** Aucun noyau n'est compilé, configuré ou démarré. Les options sont inventées et
commencent par `DEMO_`. Le lien entre un module et son périphérique est dans `LAB-003-F02`.

## Un exemple : la configuration

```text
config DEMO_BUS
	tristate "Bus de démonstration"

config DEMO_CAPTEUR
	tristate "Capteur de température"
	depends on DEMO_BUS
```

Au départ, les deux options sont à `n`. Aya veut un capteur utilisable sans charger de module, donc obtenir
`CONFIG_DEMO_CAPTEUR=y`.

| Elle choisit | Valeurs possibles du capteur | Ce que la page explique |
| --- | --- | --- |
| Bus à `n` | `n` | « Le capteur dépend du bus. Sans lui, l'option n'est pas proposée. » |
| Bus à `m` | `n`, `m` | « Le bus sera un module. Le capteur, qui en dépend, ne peut pas être intégré au noyau. » |
| Bus à `y` | `n`, `m`, `y` | « Les deux peuvent être intégrés. » |

Elle met les deux à `y`. La page montre le fichier obtenu :

```text
CONFIG_DEMO_BUS=y
CONFIG_DEMO_CAPTEUR=y
```

**Vérifier** compare les deux valeurs, pas la suite de ses choix.

## Les quatre formes d'exercice

| Forme | Ce que fait l'élève | Ce qui est vérifié |
| --- | --- | --- |
| Configurer | Choisir `n`, `m` ou `y` pour six options au plus | Les valeurs finales |
| Lire un `.config` | Dire si une fonction est intégrée, en module ou absente | La réponse, ligne ou absence de ligne à l'appui |
| Suivre un appel système | Remettre dans l'ordre ce que fait `cat` : ouvrir, lire, écrire à l'écran, lire la fin, fermer. Relevé simplifié : d'autres versions de `cat` procèdent autrement | L'ordre et le côté, programme ou noyau |
| Lire un journal ou un module | Repérer la ligne qui prouve un fait ; lire le nom, les dépendances et le noyau visé (`vermagic`) d'un relevé `modinfo`. Ce relevé décrit un fichier, pas un module chargé | La ligne ou la valeur |

« Visualiser les composants du noyau », aussi demandé par le cahier, est couvert par les figures de
[LAB-002-F03](LAB-002-materiel-noyau.md).

## Règles de la configuration simulée

- **`depends on` limite vers le haut.** Une option à trois états ne dépasse pas la valeur de ce dont elle dépend.
  Avec plusieurs dépendances, la plus basse compte.
- **`select` impose une valeur minimale.** Si A sélectionne B, B vaut au moins A. L'exemple précise que `select` ne
  vérifie pas les dépendances de B, et que c'est pour cela qu'on l'emploie avec prudence.
- **Cas de `bool`.** Une telle option ne vaut que `n` ou `y`. Si sa dépendance est à `m`, elle peut quand même
  valoir `y`. Si une option à `m` la sélectionne, elle passe à `y`.
- **Une option non satisfaite** montre la raison à côté d'elle ; elle n'est pas seulement grise.
- **Baisser le bus** baisse aussi le capteur, et la page le dit : « Capteur passé de `y` à `m`, car il dépend du
  bus. » Remonter le bus redonne au capteur la valeur choisie par l'élève, et la page le dit. Le vrai outil fait de
  même tant qu'on ne l'a pas fermé.
- **Une option proposée, mais laissée à `n`,** s'écrit `# CONFIG_DEMO_BUS is not set`. Si ses dépendances manquent,
  elle n'a en général aucune ligne : ici, le capteur disparaît du fichier. La page explique que cette ligne n'est
  pas un simple commentaire : les outils la lisent.
- **Seulement ces mots :** `config`, `tristate`, `bool`, `depends on` et `select`. La page dit : « Le vrai langage
  a d'autres règles. »
- **L'élève ne modifie pas le texte Kconfig.** Il choisit des valeurs.

Un `.config` contient des choix pour une compilation. Il ne prouve ni quel noyau tourne sur une carte, ni qu'un
module à `m` y est installé ou chargé. La page le rappelle.

| Situation | Comportement attendu |
| --- | --- |
| Fiche d'exercice illisible | « Cet exercice n'a pas pu être chargé. », avec « Réessayer » ; la leçon reste lisible. |
| Réponse vide | Demandée avant la vérification ; rien n'est compté. |
| Recharger la page | Retour au départ, comme les autres exercices (DEC-011). |
| Hors connexion | Fonctionne si la leçon est gardée. |

**Clavier, lecteur d'écran et petit écran.** Chaque option est un groupe de boutons radio nommé, avec sa raison
liée. Un changement entraîné par un autre est annoncé une fois. L'ordre des étapes se change avec « Monter » et
« Descendre », sans glisser-déposer obligatoire. À 360 px, les options se suivent et seuls les extraits défilent
dans leur cadre.

**Réussite et points.** Les règles et les 20 points d'un exercice vérifié s'appliquent. Ce n'est pas un travail
pratique sur machine : pas de 40 points.

## Traçabilité et recette future

`LAB-003` → `LAB-003-F01` → `LAB-003-US01` (T01 à T03). Cahier §7.4. **Aucun de ces essais n'est encore exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| LAB-003-T01 : simuler la configuration | TEST-LAB-003-01 | Exemple → bus à `n`, `m`, `y` → valeurs possibles du tableau. Tout à `y`, puis bus à `m` → capteur à `m`, raison annoncée une fois. Remonter le bus à `y` → capteur revenu au choix de l'élève. |
| LAB-003-T01 | TEST-LAB-003-02 | A à `m` sélectionne B → B vaut au moins `m` ; A à `y` → B à `y`. Deux dépendances, `y` et `m` → au plus `m`. Option `bool` qui dépend d'une option à `m`, ou sélectionnée par elle → `y` possible, puis imposé. Lignes `DEMO_` identiques à celles de l'outil `conf` de Linux 6.12, la fiche étant complétée par une option `MODULES` (mot-clé `modules`) à `y`. |
| LAB-003-T02 : lire et ordonner | TEST-LAB-003-03 | Relevés avec une option intégrée, une en module et une absente → trois bonnes réponses. Appels système dans le désordre → première erreur expliquée ; ordre juste → réussi. |
| LAB-003-T03 : retours, erreurs, accès | TEST-LAB-003-04 | Fiche abîmée, réponse vide, rechargement, réseau coupé → comportements du tableau. Réussir → 20 points, une fois. |
| LAB-003-T03 | TEST-LAB-003-05 | Clavier, lecteur d'écran, 360 px, « Très grande » → configurer, ordonner, vérifier → raisons lues, focus gardé, page non élargie. « Simulation » visible avant le premier choix. |

## Décisions et hypothèses

**Déjà fixé :** manipulation simulée après le lancement (WBS) ; règles des exercices (DEC-011) ; barème (DEC-021) ;
Linux 6.12 comme référence (DEC-029).

**Accepté ensuite (DEC-052) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Options inventées, préfixe `DEMO_` | On ne confond pas l'exercice avec une vraie option. | De vraies options, plus nombreuses et changeantes. |
| Cinq mots de Kconfig seulement | Suffisent pour `y`, `m` et les dépendances. | Ajouter `choice`, `imply`, `if`. |
| Choisir des valeurs, sans écrire de Kconfig | Aucun analyseur de texte libre à faire. | Un éditeur Kconfig. |
| Ni simulateur de mémoire, ni vue des processus, **écart au cahier §3.3** | Exercices à définir avec les leçons. | Deux formes de plus. |
| Six options au plus par exercice | Lisible à 360 px. | Un vrai menu complet. |

## Passation

- **Leçons du niveau 2 reportées :** choisir où placer ces exercices.
- **Auteurs :** comparer chaque fiche au vrai outil `conf`, et noter la version.
- **`EDU-002-F03` et `OPS-001-F03` :** formes d'exercice et contrôle des fiches.
- **Personne qui connaît le noyau :** relire les fiches et les relevés avant publication.

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-noyau` | Cas de `bool` oublié ; une option dont les dépendances manquent n'a pas de ligne ; comparaison avec `conf` impossible telle quelle. | Règles et tests corrigés ; `bool` vérifié dans le code de Linux 6.12. |
| `ela-exigences` | Valeur après remontée du bus non dite ; écarts au cahier non signalés. | Ajoutés. |

Contre-relecture favorable des profils cités. Dernières retouches reprises de leurs textes, sans nouvelle
relecture.

**Suite :** `LAB-003-F02`, exercices sur les pilotes.

## Sources

Pages de Linux 6.12, lues le 27 décembre 2026 : [langage
Kconfig](https://www.kernel.org/doc/html/v6.12/kbuild/kconfig-language.html) (trois états, `depends on`,
`select`) ; [code de l'outil `conf`](https://github.com/torvalds/linux/blob/v6.12/scripts/kconfig/symbol.c) (cas de
`bool`). Autres sources : [read(2)](https://man7.org/linux/man-pages/man2/read.2.html) ;
[modinfo(8)](https://man7.org/linux/man-pages/man8/modinfo.8.html).
