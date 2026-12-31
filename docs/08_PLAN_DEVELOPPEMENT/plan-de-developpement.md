# Plan de développement

Phase documentaire 8 · **Accepté le 31 décembre 2026 (DEC-062), rien n'est développé** · Du premier fichier de code à la
version `1.0.0`.

Ce document explique l'ordre du travail. Les 107 tâches sont dans deux tableaux :
[lots 0 et 1](premier-lot.md), puis [lots 2 à 6](lots-suivants.md). Pour réaliser une tâche, lire la ligne du
tableau, les fiches citées, puis l'[architecture du code](../04_ARCHITECTURE/architecture-du-code.md).

**Pour qui :** la personne qui développe, celle qui relit, et le mainteneur qui décide.

## L'idée

1. **Prouver avant de produire.** Une vraie leçon avec quiz et terminal est essayée en entier, téléphone hors ligne et
   mise à jour comprises, avant d'écrire les 32 leçons. DEC-059 le demande.
2. **Les règles avant l'écran.** Corriger un quiz ou simuler une commande se programme et s'essaie sans navigateur.
3. **Contrôler avant d'écrire en série.** Une erreur de contenu est refusée par la machine, pas découverte par l'élève.
4. **Publier à la fin, une fois.** Aucun cours en ligne avant l'accord propre à la livraison (DEC-045).

## Les sept lots

```mermaid
flowchart LR
  L0["0. Accords"] --> L1["1. La preuve"]
  L1 --> L2["2. Contrôles des contenus"]
  L1 --> L3["3. Parcours de l'élève"]
  L1 --> L4["4. Exercices, figures, projets"]
  L2 --> L3
  L2 --> L4
  L3 --> L4
  L2 --> L5["5. Les cours"]
  L4 --> L5
  L0 --> L5
  L3 --> L6["6. Mise en ligne"]
  L5 --> L6
```

En texte : les accords ouvrent la preuve. La preuve ouvre les lots 2, 3 et 4. Les cours attendent les contrôles, les
exercices et l'essai de la leçon témoin. La mise en ligne attend tout le reste. Une flèche signifie qu'**au moins une
tâche** en attend une autre, pas que le lot entier doit être fini.

| Lot | Tâches | À la fin, on peut… |
| --- | --- | --- |
| 0. Avant d'écrire du code | 5 | commencer à programmer |
| 1. La preuve | 44 | suivre une vraie leçon sur un téléphone, sans réseau, et décider si l'on continue |
| 2. Des contenus contrôlés | 12 | refuser une erreur de contenu avant sa publication |
| 3. Le parcours de l'élève | 12 | trouver sa leçon, voir ses acquis, les exporter et les reprendre |
| 4. Découvrir, illustrer, faire un projet | 15 | faire chaque type d'exercice, lire les figures, chercher, produire un projet |
| 5. Écrire les cours | 9 | lire les 32 leçons et faire les deux projets |
| 6. Mettre en ligne | 10 | ouvrir le site public, et réparer une mauvaise version |

## Lire une tâche

| Élément | Sens |
| --- | --- |
| Numéro | `1.13` = lot 1, tâche 13. Valable dans ce plan seulement. Un numéro n'est jamais réutilisé |
| Exigences et tâches fonctionnelles | Les `-Txx` des fiches. Une `-Txx` est finie quand la dernière tâche du plan qui la cite, **ou qui termine un de ses cas**, est finie |
| Objectif | Celui du lot, écrit au-dessus de son tableau |
| Résultat attendu et limites | Description, périmètre et résultat |
| Cas de recette | Tests nécessaires et critères de validation |
| Fichiers | Dossiers de l'architecture. **◆** : fichier sensible, le mainteneur lit la PR avant la fusion |
| Dépend de | Tâches à finir avant. L'ordre des tableaux respecte toutes ces dépendances : le suivre de haut en bas marche toujours |
| Taille | **S** : une règle ou une page simple. **M** : plusieurs règles, avec leurs cas d'erreur. **L** : plusieurs parties du code ou plusieurs navigateurs. Ce ne sont pas des durées |
| Priorité | **Critique** : sur le chemin le plus long, ou sur une suite de même poids ; nécessaire pour prouver un risque ; ou passage obligé vers l'accueil, les cours ou la mise en ligne. **Haute** : nécessaire à la preuve ou à un élément essentiel du lancement. **Normale** : dans le lancement, mais peut attendre la fin de son lot. **Personne** : demande une décision ou un essai humain ; à préparer tôt |
| Version | `1.0.0` pour toutes. Aucune version publique avant |

**Prérequis communs :** la fiche citée est acceptée, les tâches dont celle-ci dépend sont fusionnées, et les exemples
techniques nomment leur version.

**Une tâche trop grande** se coupe au départ : `1.34a`, `1.34b`. Le numéro d'origine reste, les autres ne changent pas. Une
tâche **L** doit être examinée ainsi avant de commencer.

### Quand une tâche est-elle finie ?

- Le résultat de la ligne se constate, et ses limites sont respectées.
- Chaque règle programmée a un essai juste et un essai faux.
- Les cas de recette de la ligne sont joués. Un cas « partiel » est joué pour la partie possible ; il est cité aussi sur
  la tâche qui le termine, et **celle-ci n'est pas finie sans lui**.
- Les contrôles sont verts, sans règle affaiblie pour y arriver.
- Une page nouvelle est essayée au clavier et à 360 px.
- Les spécialistes concernés ont relu ; leurs constats sont dans la PR, avec la tâche suivante.
- Rien n'est annoncé comme essayé sans l'avoir été.

**Exemple.** Tâche 1.16, `mkdir` et `touch`. On écrit d'abord les essais : trois cibles dont une impossible, un répertoire
sans droit d'écriture. On programme jusqu'au vert, sans écran. Le terminal arrive en 1.26 : les mêmes cas y sont rejoués au
clavier. `LAB-001-T09` ne sera finie qu'en 4.15, avec `chmod`.

## Le chemin le plus long

Un retard sur ce chemin retarde tout le reste.

- **Jusqu'à la preuve :** 0.2 → 0.4 → 1.1 → 1.2 → 1.6 → 1.7 → 1.9 → 1.33 → 1.34 → 1.35 → 1.36 → 1.37 → 1.38 → 1.41 → 1.44.
  Ce sont surtout les accords, le contenu, puis le fonctionnement sans réseau et la mise à jour.
- **Jusqu'à `1.0.0` :** la suite est 2.1 → 2.3 → 2.6 → 4.11 → 4.13 → 5.5 → 5.7 → 6.9 → 6.10.
  Ce sont les contrôles, les figures, le Device Tree et le projet 2, puis la recette.
- **D'autres suites pèsent autant après la preuve.** Les raccourcir compte aussi : les autres cours et les essais des
  corrections (4.12 ou 4.13, puis 5.3 ou 5.4, 5.9) ; la note des relectures et la livraison (2.4 ou 2.11, 2.12, puis 6.4 à
  6.6).

Calcul : S compte 1, M compte 2 et L compte 3. C'est un ordre de grandeur ; la charge réelle d'écriture des cours n'est pas
mesurée et peut changer ce chemin.

**Ce qui peut avancer à côté**, si plusieurs personnes travaillent : les règles (1.11 à 1.19) après 1.2, et 0.3 pour 1.14 ; l'essai de la
leçon témoin (0.5) après 0.2 ; le nom, l'adresse et le contact (6.8) dès maintenant. Une même personne garde une seule
tâche et une seule branche à la fois.

## Points d'arrêt

| Moment | Qui décide | Question |
| --- | --- | --- |
| Avant 1.1 | Mainteneur | Le catalogue et le format de leçon sont-ils acceptés ? Les phases documentaires 9 à 11 sont-elles finies ? Le code peut-il commencer ? |
| 1.44 | Mainteneur | La preuve suffit-elle ? Sinon, corriger ou revoir un choix |
| Avant 5.1 | Mainteneur, après l'essai 0.5 | Un débutant comprend-il la leçon témoin ? |
| 5.9 | Mainteneur, après les essais | Les corrections aident-elles vraiment ? |
| 6.10 | Mainteneur | Accord propre à cette livraison (DEC-045) |

## Risques

| Risque | Signe | Réponse prévue |
| --- | --- | --- |
| La mise à jour hors connexion mélange deux versions | Un essai de 1.36 à 1.38 échoue | S'arrêter au bilan ; suivre « Si cela échoue » du [choix des outils](../04_ARCHITECTURE/choix-des-outils.md) |
| Aucun débutant ni relecteur disponible | 0.5 n'a pas de date quand 1.9 commence | Chercher tôt. Le code avance ; les cours en série attendent |
| Pas d'iPhone ou d'Android | 1.41 sans appareil | Emprunter un appareil. Noter « non essayé » bloque la preuve |
| L'écriture des cours prend plus de temps que le code | Une leçon par module dépasse largement les autres | Ajuster après les premières leçons. Réduire le nombre de leçons demande un accord (DEC-006) |
| Une seule personne lit les fichiers sensibles | Des PR ◆ attendent | Petites PR ; avancer pendant ce temps une tâche sans ◆ |
| Un outil change ou contient une faille | Contrôle `npm audit` rouge | Versions exactes ; règle de `OPS-001-F03` |

## Après le lancement

Quarante-huit tâches fonctionnelles sont écrites mais **ne sont pas planifiées ici** : niveaux et défis (`GAME-002`),
régularité (`GAME-003`), notes et révisions (`USER-002`), compte (`USER-003`), laboratoires avancés (`LAB-003`),
traduction (`I18N-001-T04` à `T06`) et service distant (`OPS-001-T09` à `T12`). Leur ordre relève de la feuille de route,
phase 10. Aucun code n'est préparé pour elles pendant les lots 1 à 6.

## Choix acceptés (DEC-062)

| Choix retenu | Raison | Alternative écartée |
| --- | --- | --- |
| 1. Sept lots, la preuve d'abord | Un mauvais choix se voit avant 32 leçons | Finir chaque domaine l'un après l'autre |
| 2. La preuve emploie la leçon 8, et la leçon témoin en plus. **Précise DEC-059**, qui prévoyait une seule leçon complète | Terminal pour l'une, association pour l'autre | La leçon 8 seule, sans essai de l'association |
| 3. `cat`, `grep`, `find`, `chmod` et `ps` viennent après la preuve | La leçon 8 n'en a pas besoin | Les dix commandes dès le lot 1 |
| 4. Pas de durée ni de date | Aucune mesure n'existe encore | Estimer en jours, sans base |
| 5. Une PR par tâche, et une par leçon au lot 5 | Relecture courte, retour en arrière facile | Une PR par lot |
| 7. Une nouvelle leçon n'est écrite qu'après 0.5 et 1.44 ; les deux leçons d'essai restent en brouillon | L'essai peut changer le format | Écrire les cours dès maintenant |

## À arbitrer

| Choix proposé | Raison | Autre possibilité |
| --- | --- | --- |
| 6. L'accord permanent s'étend aux PR de code **sans** fichier ◆, relues par les spécialistes et vertes. Celles avec ◆ attendent la lecture du mainteneur. **Étendrait DEC-043** | Le travail avance ; les protections restent lues par une personne | Lire chaque PR de code |

Sans accord sur le choix 6, chaque PR de code attend le mainteneur : DEC-043 ne couvre que la documentation. Même avec cet
accord, chaque PR de cours attend sa lecture : elle modifie deux listes sensibles, les identifiants et les relectures.

## Traçabilité

- Les 190 tâches fonctionnelles du lancement figurent toutes dans au moins une tâche du plan. Aucune tâche citée
  n'est inconnue, aucune dépendance ne forme de boucle : vérifié par un script le 31 décembre 2026. Ce script n'est pas
  dans le dépôt.
- Les cas de recette viennent des fiches ; ce plan n'en crée pas. « Partielle » décrit une vérification de travail, pas un
  nouveau cas.
- La [matrice de traçabilité](../09_ASSURANCE_QUALITE/matrice-de-tracabilite.md) (phase 9) dit quels cas sont automatiques
  et lesquels demandent une personne.

## Relectures et passation

Quatre lectures en lecture seule le 31 décembre 2026, puis une contre-relecture de chacune. Avis favorables, sans point
bloquant restant ; les dernières corrections, de simples remplacements, sont reprises.

| Profil | Constats et traitement |
| --- | --- |
| `ela-pilotage` | Fichiers sensibles non signalés au lot 5, cours commencés avant leurs contrôles, écart à DEC-059 non annoncé. Corrigé. |
| `ela-architecture` | Suivi de la dernière leçon sans tâche, vrai GitHub Pages non essayé dans la preuve, dépendances oubliées. Tâche 1.43 et dépendances ajoutées. |
| `ela-exigences` | Preuves du terminal et des figures placées trop tôt, relecture notée sans son outil, livraison essayée au mauvais endroit. Corrigé. |
| `ela-recette` | Cas donnés comme complets avant de pouvoir l'être, preuves de DEC-059 absentes du lot 1. Les cas « partiels » nomment maintenant la tâche qui les termine. |

Un avis d'agent ne vaut pas validation humaine. Les tailles sont des hypothèses, à revoir au bilan de la preuve.

**Suite documentaire :** phase 9, stratégie de test ; puis la feuille de route (10) et la préparation au code (11).
