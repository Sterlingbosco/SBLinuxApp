# I18N-001-F02 — Traduire sans perdre le sens ni l'élève

**Règles acceptées (DEC-055), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §9.6](../Cahier_de_charge.md) · [Langue et identifiants](I18N-001-langue-identite.md) · [Contrôles avant
publication](OPS-001-contenu-dependances.md).

**I18N-001-US03.** En tant qu'élève, je veux lire une leçon en anglais quand elle existe, et savoir clairement
quand elle n'existe pas.

**I18N-001-US04.** En tant que traducteur, je veux voir ce qui manque ou a changé, pour traduire par petites
parties sans rien casser.

**Prérequis.** La séparation des textes et identifiants (`F01`).
**Déclencheur.** L'élève change de langue ; un texte français est publié ou modifié.
**Données.** Textes par langue, relecture de chaque traduction, version française relue.

**Périmètre.** L'anglais comme deuxième langue, traduit progressivement. Pas de traduction faite par le site, ni de
détection de la langue du navigateur.

## Un exemple

La leçon « Lire les messages du noyau » est traduite, son quiz aussi. Emma ouvre
`en/lecons/demarrage-messages-noyau/` et la réussit. Elle suit « Next lesson » : cette leçon n'existe qu'en
français. La page anglaise affiche :

> **This lesson is not available in English yet.**
> Décrire le matériel avec un Device Tree
> [ Read it in French ] [ Back to the learning path ]

Le texte d'une leçon n'est jamais mélangé : seuls un titre ou un commentaire de code peuvent rester en français, et
ils sont signalés.

## Ce qui se traduit ensemble

- **Une unité entière :** une leçon avec son quiz, son exercice, ses légendes et ses descriptions ; un projet avec
  toutes ses étapes. Une unité est disponible en anglais en entier, ou pas du tout.
- **Une définition est une unité à elle seule,** avec son propre état. Celles qu'une leçon utilise doivent exister
  en anglais avant elle.
- **Le socle du site** doit être complet avant d'ouvrir l'anglais : menus, messages, accueil, sauvegarde, aide,
  erreurs, titres des parcours et modules, plan, conditions des badges et fiches Ressources. Exception :
  « Nouveautés » reste en français ; le lien dit « What's new (in French) ».
- **Première ouverture :** socle, plus un module entier, plus ses définitions. Sinon, l'élève tombe trop vite sur
  des pages absentes.
- **Dans les listes anglaises,** une leçon non traduite garde son titre français, signalé comme tel au lecteur
  d'écran, avec « French only ».

Commandes, code, commentaires du code, fichiers d'un exercice, sorties d'outils et identifiants ne se traduisent
pas. L'explication traduite est placée autour. Un commentaire resté en français est signalé comme tel au lecteur
d'écran.

## Changer de langue

- **Un lien « English » ou « Français »** est le dernier de la navigation, après « Comment gagner des points ? »,
  dans « Menu » ou dans la navigation latérale. Il est aussi en pied de page. Il est écrit dans sa propre langue et
  n'apparaît qu'à l'ouverture de l'anglais. Pas de drapeau : un drapeau désigne un pays.
- **Il mène à la même page,** au même passage si possible. « Reprendre » n'en est pas changé : les règles de
  DEC-027 et DEC-028 s'appliquent.
- **Si la page n'est pas traduite,** le lien le dit avant : « English (this page is not available yet) ».
- **Sur une page avec un quiz, un exercice ou une étape,** le rappel de DEC-034 précède aussi ce lien et est lu
  avec lui : l'essai en cours repart du début. Aucune fenêtre ne s'ouvre. La réussite déjà enregistrée reste.
- **Aucune préférence gardée :** l'adresse dit la langue. L'icône d'accueil ouvre le français ; un lien mène à
  l'anglais. L'élève peut mettre l'accueil anglais en favori.
- **« Reprendre »** ouvre la leçon dans la langue de la page. Si elle n'y est pas, le bouton le dit : « Resume in
  French: », suivi du titre français signalé comme tel.
- **Totaux.** La page anglaise dit : « 9 of 32 lessons completed. 6 of the 32 are available in English. » Le
  français reste la référence (`F01`).

### Trois pages différentes

| Situation | Page anglaise |
| --- | --- |
| Publié en français, jamais traduit | « This lesson is not available in English yet. » |
| Traduction publiée, puis retirée | « The English version is no longer available. Your progress is kept. » |
| Inconnu ou jamais publié en français | Page introuvable de DEC-030, en anglais : aucun titre montré |

Les deux premières sont de vraies pages, trouvées par le serveur et présentes dans la liste des adresses. Le
message est le titre de niveau 1. Le titre français suit, avec un lien vers le français. Elles ne montrent rien
d'un brouillon anglais. Un contenu retiré ou repassé en brouillon en français l'est aussi en anglais, dans la même
PR, avec le message habituel de DEC-030, traduit : « This lesson is no longer published. »

## Une traduction en retard

| État | Quand ? | Ce que voit l'élève anglophone |
| --- | --- | --- |
| À jour | Relue par rapport au français publié | La leçon |
| À revoir | Changement français de fond | La leçon. Après son titre : « The French version is more recent. » et un lien. |
| Retirée | Erreur dangereuse, ou exercice ou quiz devenu différent | La page « no longer available » |

- **« Forme seulement »,** accepté par le mainteneur (`OPS-001-F03`), laisse la traduction « À jour ». Tout autre
  changement de cours français la passe « À revoir ». La relecture anglaise note l'empreinte du texte anglais et
  celle du français comparé.
- **Une phrase fausse retirée du français** l'est aussi de l'anglais dans la même PR, ou l'unité anglaise est
  retirée.
- **Quiz ou exercice qui change de version :** la traduction suit dans la même PR, ou l'unité anglaise est retirée.
  Le numéro change dès que la question, les réponses, les critères ou ce qui est jugé changent. Corriger seulement
  la langue d'un texte ne le change pas.
- **Retirer une traduction ne retire aucun acquis.** Réussite, points et badges restent. Une page déjà ouverte se
  termine avec sa version.
- **Pas de blocage du français :** une correction de cours part sans attendre l'anglais. Un nouveau texte du socle,
  lui, est écrit dans les deux langues.
- **Au bout de six mois « À revoir »,** l'unité est signalée au mainteneur, qui choisit : mettre à jour ou retirer.

## Contrôler la parité

Le contrôle automatique compare les deux langues et refuse :

- une question, une réponse, un critère, une étape, un passage ou une valeur en trop ou en moins ;
- une bonne réponse désignée par un autre identifiant ; une valeur, un code, une commande, une version ou une
  source différents ;
- un lien anglais qui ne mène ni à une page anglaise, ni à une page d'absence prévue ;
- une définition anglaise absente, une unité sans relecture, ou un texte encore marqué « à traduire ».

Il signale, sans refuser, un texte identique au français ou beaucoup plus court, et les mots acceptés propres à une
langue. **Il ne juge pas le sens.** Une personne qui lit les deux langues et connaît le sujet le fait. Une
traduction préparée par un outil est permise si une personne la relit entièrement et en prend la responsabilité ;
l'outil n'est jamais cité comme auteur (DEC-005).

Un **tableau de suivi** est produit à partir des fichiers : unité, état, version française relue. Il n'est pas tenu
à la main et ne nomme personne.

| Situation | Comportement attendu |
| --- | --- |
| Recherche depuis une page anglaise | Résultats anglais. Un lien propose de chercher en français, sans mélanger les listes. |
| Nombre tapé dans une page anglaise | Le point sépare les décimales. `8,500` vaut 8 500. Une virgule mal placée, comme `8,5`, est signalée sans compter comme une erreur. « Use a point for decimals. » est visible près du champ et lu avec lui, sans exemple tiré de la réponse. Le focus va à ce champ, lu avec le message, et la saisie est conservée (`EDU-002`). La règle française et l'hexadécimal ne changent pas. |
| Hors connexion | Le socle anglais est préparé à la première page anglaise ouverte, pas avant, dans la même version que le français. Chaque leçon est gardée par langue : « Available offline in French only. » si c'est le cas. |
| Texte anglais plus long | Passe à la ligne à 360 px. |

**Lecteur d'écran et clavier.** La page annonce sa langue. Le lien de langue est signalé dans la sienne :
« English » en anglais, « Français » en français. Après le changement, le focus va au titre du passage demandé, lu
une fois ; sans passage, ou s'il n'existe pas, au titre de la page. Le titre d'onglet est dans la langue de la
page. L'avis de retard ne prend pas le focus.

**Moteurs de recherche.** Chaque page traduite indique l'adresse de son équivalent. Une page d'absence n'est pas
déclarée comme une traduction.

## Traçabilité et recette future

`I18N-001` → `I18N-001-F02` → `I18N-001-US03` (T04) et `I18N-001-US04` (T05, T06). Cahier §9.6, NFR-11. **Aucun de
ces essais n'est encore exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| I18N-001-T04 : lire dans l'autre langue | TEST-I18N-001-10 | Leçon traduite, puis suivante non traduite → changer de langue, continuer → même passage, puis page « not available yet » avec deux choix ; aucun mélange. Traduction retirée → « no longer available ». Page française non traduite → le lien dit « English (this page is not available yet) » avant d'être activé. Adresse inconnue ou brouillon jamais publié → page introuvable en anglais, aucun titre. |
| I18N-001-T04 | TEST-I18N-001-11 | Quiz commencé → atteindre le lien → rappel visible et lu avec lui, réponses gardées ; l'activer, puis Retour → quiz au départ. Quiz réussi en anglais → réussi en français, points une fois. |
| I18N-001-T04 | TEST-I18N-001-12 | « Reprendre » une leçon non traduite, recherche, listes et accueil en anglais → français annoncé avant d'ouvrir, totaux justes. Première visite française → aucun fichier anglais gardé. Réseau coupé en anglais → pages anglaises gardées, message juste. |
| I18N-001-T04 | TEST-I18N-001-13 | Lecteur d'écran avec voix française et anglaise, clavier, 360 px, « Très grande » → changer de langue dans les deux sens, depuis la navigation puis le pied de page → langue annoncée et indiquée dans la page, titres français lus en français, focus sur le titre du passage, sinon de la page ; aucun débordement. |
| I18N-001-T05 : contrôler la parité | TEST-I18N-001-14 | Question oubliée, réponse différente, version différente, commentaire de code traduit, définition ou relecture absente, lien cassé → contrôler → refus nommé. « Next lesson » vers une leçon non traduite → accepté. Texte identique → simple signalement. Page traduite → équivalent indiqué dans les deux sens ; page d'absence → aucun équivalent déclaré. |
| I18N-001-T06 : suivre les retards | TEST-I18N-001-15 | « Forme seulement » → état inchangé. Explication modifiée → « À revoir », avis et lien. Phrase fausse retirée du seul français, ou réponse modifiée sans traduction → refus, ou unité anglaise retirée. Leçon française retirée → anglais retiré. Six mois « À revoir » → signalé. Tableau de suivi → états justes, aucun nom. |
| I18N-001-T06 | TEST-I18N-001-16 | Module presque traduit → demander l'ouverture → refus ; module, définitions et socle complets → accepté. Avant l'ouverture → aucun lien de langue ; après → lien dans la navigation et en pied de page. |
| I18N-001-T06 | TEST-I18N-001-17 | Leçon réussie en anglais, badge obtenu → retirer la traduction, recharger, exporter puis importer → page d'absence, réussite, points et badge gardés une fois ; leçon française déjà terminée. Page ouverte pendant le retrait → quiz terminé avec sa version. Faute corrigée dans le seul texte anglais d'un quiz → même numéro de version, réussite inchangée. |
| I18N-001-T04 | TEST-I18N-001-18 | Page anglaise, valeur attendue 8,5 → `8.5` → juste ; `8,500` → faux, avec explication ; `8,5` → signalé, focus sur le champ, rien de compté. Page française → `8,5` et `8.5` justes. |

## Décisions et hypothèses

**Déjà fixé :** anglais après le lancement (audit) ; adresses `en/` (DEC-030) ; rappel avant de quitter une
activité (DEC-034).

**S'appuie sur `F01` :** français de référence, version unique, une réussite par contenu, rubriques d'adresse non
traduites, état de publication par langue.

**Accepté ensuite (DEC-055) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Unité traduite en entier ou absente | Aucun mélange de langues. | Montrer le français à la place des parties manquantes. |
| Page d'absence pour un contenu publié en français seulement, **ce qui complète DEC-030** | L'élève sait que la leçon existe. | « Cette page n'existe pas. » |
| Ouverture avec socle et un module complet | Une première visite utile. | Dès la première leçon traduite. |
| « Nouveautés » en français seulement, **ce qui précise DEC-045** | Un seul texte à tenir. | Traduire chaque note. |
| Traduction en retard encore lisible, avec un avis, **ce qui précise `OPS-001-F03`** | Mieux qu'une page absente. | La retirer aussitôt. |
| Décision après six mois « À revoir » | Un retard ne dure pas sans fin. | Aucun délai. |
| Unité anglaise retirée si un quiz ou un exercice change de version sans elle | Deux langues ne se contredisent pas. | Bloquer la correction française. |
| Corriger seulement la langue d'un texte ne change pas le numéro de version, **ce qui répond à une question laissée ouverte par `F01`** | Rien de ce qui est jugé n'a changé. | Un nouveau numéro à chaque correction. |
| Aucune préférence de langue gardée | L'adresse suffit. | Retenir le dernier choix. |
| « Reprendre » annonce le français, et le total indique les leçons disponibles en anglais, **ce qui complète DEC-017** | L'élève n'est pas surpris. | Masquer les leçons non traduites. |
| Lien pour chercher en français, **ce qui complète DEC-027** | Une seule langue par liste. | Listes mêlées. |
| Point décimal dans une page anglaise, virgule mal placée signalée sans erreur, **ce qui complète DEC-010** | Un même nombre s'écrit autrement. | Accepter seulement l'écriture française. |
| Traduction par un outil admise après relecture complète, **ce qui précise DEC-012** | Aide un petit projet sans cacher la responsabilité. | Traduction humaine seulement. |
| Socle anglais gardé à la première page anglaise, **ce qui complète DEC-032** | Ne pas alourdir la visite française. | Garder les deux. |
| Lien de langue en fin de navigation et en pied de page, **ce qui modifie `UI-001-F01` et DEC-034** | Même place à toutes les largeurs, sans charger l'en-tête. | Dans l'en-tête. |

## Passation

- **`OPS-001-F03` :** ajouter ces refus et l'état par langue.
- **`UI-001-F01` :** à l'ouverture de l'anglais, réviser « ni sélecteur de langue », les six accès et les tests 01
  et 02.
- **`CORE-001-F01` à `F04` :** pages d'absence et adresses `en/` ; démarrage installé, leçons gardées et mise à
  jour par langue.
- **`USER-001-F01` :** « Reprendre » et totaux. **`GAME-001-F03` :** conditions des badges en anglais.
- **`EDU-002-F02` et `F03` :** nombres selon la langue. **`EDU-003-F01` et `F02` :** recherche et définitions
  anglaises.
- **`OSS-001-F02` à `F04` :** parcours du traducteur, relecture bilingue, « Nouveautés ».
- **Mainteneur :** trouver une personne qui relit l'anglais technique avant de promettre une date.

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-localisation`, `ela-exigences` | **Bloquants :** page d'absence contraire à DEC-030 et refusée par le contrôle ; règle de relecture différente de `OPS-001-F03`. | Trois pages distinguées, contrôle corrigé, écarts signalés. |
| `ela-localisation` | Acquis d'une traduction retirée, version des quiz, commentaires de code et nombres. | Règles et tests 17 et 18 ajoutés. |
| `ela-accessibilite` | Focus, rappel loin du lien, « Menu » absent sur grand écran, page non traduite annoncée trop tard. | Corrigés avec ses textes. |

Contre-relecture favorable des trois profils. Dernières retouches reprises de leurs textes, sans nouvelle
relecture.

**Suite :** `OPS-001-F02`, fabrication et mise en ligne, sans choisir les outils (choisis ensuite par DEC-059).

## Sources

Cahier §9.6 et règles internes citées plus haut. Langue de la page et des passages : [WCAG 2.2](https://www.w3.org/TR/WCAG22/),
critères 3.1.1 et 3.1.2, déjà employés par `F01`.
