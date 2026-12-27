# USER-002-F03 — Comprendre sa progression en détail

**Règles acceptées (DEC-051), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §3.5](../Cahier_de_charge.md) · [Page d'accueil](USER-001-tableau-de-bord.md) ·
[Réussites](EDU-002-reussite.md) · [Révisions](USER-002-historique-revisions.md).

**USER-002-US03.** En tant qu'apprenant, je veux voir ce que je sais faire et ce qui reste, par parcours, pour
choisir la suite ou montrer mon avancée à mon formateur.

**Prérequis.** Des réussites enregistrées. Les erreurs fréquentes attendent `USER-002-F02`.
**Déclencheur.** « Voir ma progression en détail », sur l'accueil.
**Données.** Réussites, résultats de quiz, badges et catalogue. Rien de nouveau n'est enregistré.

**Périmètre.** Une page à lire et à imprimer. Elle ne note pas, ne certifie rien et n'envoie rien.

## Un exemple

> **Votre progression**
> 9 leçons terminées sur 32 · 1 badge · 1 projet en cours
>
> **Commandes Linux** — en cours, 3 leçons sur 8
> ✓ Se repérer dans l'arborescence — quiz réussi (4 sur 4), exercice réussi
> Objectifs travaillés : atteindre un répertoire ; lire son contenu.
> ○ Lire et rechercher — exercice réussi, quiz à faire [ Aller au quiz ]
>
> **À consolider :** les droits d'un fichier (raté dans 2 quiz sur 3). [ Relire ]

## Ce que la page contient

| Demande du cahier | Ce qui est montré | D'où cela vient |
| --- | --- | --- |
| Compétences acquises | Les objectifs des leçons terminées, sous « Objectifs travaillés » | Catalogue et leçons terminées |
| Modules validés | « Terminé », « en cours » ou « à commencer », avec le nombre de leçons | Règles de l'accueil (DEC-017) |
| Exercices réussis | Par leçon, avec le quiz | Réussites |
| Erreurs fréquentes | Trois objectifs au plus, ratés dans au moins deux quiz envoyés à des jours différents, le plus récent d'abord. Un objectif disparaît quand le dernier quiz envoyé le réussit. | Questions fausses de `USER-002-F02` |
| Badges | Badge, condition et date | `GAME-001-F03` |
| Projets réalisés | État et étapes ; lien vers la production | `PROJ-001-F03` |
| Résultats aux évaluations | Dernier et meilleur score de chaque quiz ; le meilleur est la plus grande part de réponses justes, puis le plus récent | Résultats de quiz |

- **« Objectifs travaillés » reste prudent.** Ce sont ceux des leçons terminées ; un quiz peut être réussi avec une
  question fausse. Si l'objectif a été manqué au dernier envoi, « à revoir » est écrit à côté. La page le dit :
  « Cette page résume vos réussites sur ce site. Ce n'est pas un certificat. »
- **Un objectif retiré du catalogue** n'est plus montré. La leçon retirée va sous « Autres réussites ».
- **Mêmes nombres que l'accueil.** Une seule règle calcule les totaux.
- **« Reprendre » ne change pas** quand une leçon est ouverte par « Relire ».
- **Un parcours est replié** au départ, sauf celui en cours. Les liens de haut de page mènent à chacun.
- **Ni pourcentage global, ni moyenne, ni comparaison, ni temps passé.**

## Imprimer ou montrer

« Imprimer cette page » utilise l'impression du navigateur, qui sait souvent créer un PDF. La version imprimée
ouvre tous les parcours, retire les boutons et ajoute la date et « Données déclarées par le navigateur de l'élève,
non vérifiées ». Aucun nom n'est ajouté ; l'élève l'écrit lui-même s'il le veut. Il n'y a pas de lien de partage :
la page n'existe que dans son navigateur.

| Situation | Comportement attendu |
| --- | --- |
| Ni réussite, ni quiz envoyé | « Votre progression s'affichera ici après votre premier quiz ou exercice réussi. », avec « Commencer ». |
| Quiz raté seulement | Le score est montré, avec « Refaire le quiz ». Rien sous « Objectifs travaillés ». |
| Leçon terminée, puis exercice devenu vérifié | Elle reste terminée ; l'exercice est « à faire », sans pression (DEC-015). |
| Contenu inconnu du catalogue | Compté sous « Autres réussites », sans nom inventé. |
| Progression illisible, inaccessible ou plus récente | Les messages et actions de l'accueil, sans chiffre. |
| Lecture en cours | « Chargement de votre progression… » |
| Réussite obtenue dans un autre onglet | Visible après rechargement ou retour sur la page. |
| Hors connexion | Même page avec le catalogue gardé. |

**Clavier, lecteur d'écran et petit écran.** Un titre par parcours et par module. Les états sont écrits, pas
seulement dessinés. À 360 px, chaque leçon est un bloc : aucun tableau large. Déplier un parcours garde le focus
sur son bouton.

## Traçabilité et recette future

`USER-002` → `USER-002-F03` → `USER-002-US03` (T07, T08). Cahier §3.5, DEC-017. **Aucun de ces essais n'est encore
exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| USER-002-T07 : résumer la progression | TEST-USER-002-15 | État de l'exemple → ouvrir → mêmes nombres que l'accueil ; objectifs des seules leçons terminées, « à revoir » près de celui manqué au dernier quiz ; dernier et meilleur score justes. |
| USER-002-T07 | TEST-USER-002-16 | Même objectif raté deux fois le même jour → pas d'erreur fréquente ; raté un autre jour → montré. Quatre objectifs concernés → trois au plus. Objectif raté deux jours, puis réussi → plus montré. Question retirée → aucune erreur. |
| USER-002-T07 | TEST-USER-002-17 | Aucune réussite, progression illisible, plus récente, contenu inconnu, leçon retirée → message ou place prévus, jamais de chiffre inventé. Quiz raté seulement → score, aucun objectif. Exercice devenu vérifié → leçon toujours terminée. Réseau coupé → même page. |
| USER-002-T08 : lire et imprimer | TEST-USER-002-18 | Imprimer avec un parcours replié → tout est lisible, date et mention présentes, ni bouton ni nom. Aucune donnée envoyée, aucune adresse contenant la progression. |
| USER-002-T08 | TEST-USER-002-19 | Clavier, lecteur d'écran, 360 px, « Très grande » → déplier, suivre un lien, revenir → états lus, focus et place retrouvés, page non élargie. |

## Décisions et hypothèses

**Déjà fixé :** page reportée après le lancement et temps non mesuré (DEC-017) ; réussites (DEC-015) ; badges
(DEC-024) ; projets (DEC-026) ; une sauvegarde ne certifie rien (DEC-019).

**Hypothèse :** les objectifs d'une leçon sont assez courts pour se lire en liste.

**Accepté ensuite (DEC-051) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| « Objectifs travaillés » des leçons terminées, au lieu de « compétences acquises », **ce qui précise le cahier §3.5** | Un quiz réussi peut contenir une erreur. | « Vous savez ». |
| Page `progression/` et lien d'accueil, **ce qui complète DEC-017, DEC-030, DEC-032 et DEC-034** | Page demandée au §3.5. | Une section de l'accueil. |
| Erreur fréquente : deux jours différents, trois objectifs au plus | Une distraction n'est pas une difficulté. | Toute erreur répétée. |
| Impression, sans partage ni certificat | Le formateur peut voir l'avancée, sans service distant. | Un lien de partage, plus tard. |
| Dernier et meilleur score, sans moyenne | Montre le progrès sans juger. | Tous les scores ; ils sont dans l'historique. |

## Passation

- **`EDU-002-F01` :** écrire chaque objectif pour qu'il se lise seul, avec un verbe.
- **`USER-001-F01`, `CORE-001-F01` et `F03`, `UI-001-F01` :** lien d'accueil, adresse `progression/` et cache, au
  moment de développer ce lot.

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-exigences` | **Bloquant :** « Vous savez » pouvait être faux. | « Objectifs travaillés », avec « à revoir » si besoin. |
| `ela-espace-personnel`, `ela-defis-revision` | Une erreur corrigée restait affichée. | Elle disparaît au dernier quiz réussi sur cet objectif. |

Contre-relecture favorable des profils cités.

**Suite :** `LAB-003-F01`, exercices sur le noyau.

## Sources

Cahier §3.5 et règles internes citées plus haut. Aucune source externe n'est utilisée.
