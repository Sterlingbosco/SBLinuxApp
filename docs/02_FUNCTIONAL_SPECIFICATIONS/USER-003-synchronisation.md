# USER-003-F02 — Accepter, puis réunir ses appareils

**Règles acceptées (DEC-053), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§9.5, 10.4 et 10.5](../Cahier_de_charge.md) · [Compte](USER-003-compte.md) ·
[Réussites](EDU-002-reussite.md) · [Export et import](USER-001-export-import.md).

**USER-003-US02.** En tant qu'apprenant, je veux choisir ce que j'envoie et retrouver la même progression partout,
sans perdre une tentative.

**Prérequis.** Un compte ouvert (`F01`) et un service en marche (`OPS-001-F04`).
**Déclencheur.** L'accord de l'élève, puis chaque changement enregistré.
**Données.** Réussites, badges, résultats de quiz avec date et questions manquées, choix de révision ; sur accord
séparé, notes, favoris et marques.

**Périmètre.** Accord, envoi, réception, réunion et arrêt. Aucun suivi d'usage, aucun partage avec un formateur.

## Un exemple

Yann réussit le quiz 5 sur son téléphone, dans le train, sans réseau. Le soir, il réussit le quiz 6 sur son
ordinateur. Quand le téléphone retrouve le réseau, les deux appareils montrent les deux quiz. Il avait raté le quiz
5 sur l'ordinateur la veille : cet essai est toujours dans son historique, et le quiz reste réussi.

## Demander l'accord

La question vient après la création du compte, jamais avec elle :

> **Envoyer votre progression sur notre serveur ?**
> ☐ Mes réussites, mes badges et mes résultats de quiz
> Avec les dates, les questions manquées (jamais vos réponses) et vos choix de révision.
> ☐ Mes notes, favoris et marques « À revoir »
> N'y mettez rien de confidentiel : l'exploitant du service peut techniquement lire vos notes.
> [ Envoyer ce que j'ai coché ] [ Ne rien envoyer ]

- **Cases vides au départ.** Fermer la page ou ne rien cocher veut dire non. Les deux boutons ont la même
  importance.
- **Deux accords séparés.** Une note peut contenir des choses personnelles.
- **L'accord vaut pour le compte.** Un appareil vide reçoit aussitôt ce que le compte contient. S'il contient déjà
  des données, rien n'est envoyé ni reçu avant le résumé décrit plus bas.
- **Arrêter est aussi simple :** les mêmes cases sont dans la page du compte. Décocher propose « Arrêter l'envoi :
  ce qui est déjà sur le serveur y reste » ou « Arrêter et effacer du serveur ». L'arrêt vaut dans les deux sens.
  Le serveur refuse ensuite tout envoi, même d'un appareil resté hors connexion. Chaque appareil garde ses données.
  Les copies de secours s'effacent en 30 jours au plus.
- **La date et le texte de l'accord** sont gardés avec le compte. Si le contenu envoyé change, la question est
  posée de nouveau ; en attendant, seul ce qui était accepté est envoyé.
- **« C'est revu »** suit les marques, donc le second accord ; « Plus tard » et « Ne plus proposer » suivent le
  premier.
- **Jamais envoyés :** réponses aux quiz, texte tapé dans le terminal, pages lues, dernière leçon ouverte, réglages
  d'affichage, travail en cours.

## Ouvrir son compte sur un appareil

**Première connexion sur un appareil qui contient déjà des données, ou changement de compte :** rien n'est envoyé
ni reçu avant le choix. La page montre :

> 12 réussites sur cet appareil, 4 dans votre compte.
> Ne réunissez que vos propres données : deux progressions réunies ne peuvent plus être séparées.
> [ Réunir ] [ Ne prendre que mon compte ] [ Annuler ]

- **« Ne prendre que mon compte »** remplace ce qui est sur l'appareil, après proposition d'export et confirmation.
- **« Annuler »** laisse le compte ouvert, sans envoi ni réception. « Reprendre l'envoi » montre de nouveau le
  résumé.
- **L'appareil retient à quel compte ses données sont liées.** Avec un autre compte, l'envoi en attente du premier
  ne part jamais.

Ensuite, les réunions se font seules, sans nouvelle question.

## Réunir sans perdre

Pour les réussites, les essais et les badges, les règles sont celles de l'import (DEC-015, DEC-019). Favoris,
marques et notes ont en plus les règles ci-dessous.

| Donnée | Règle |
| --- | --- |
| Essais de quiz | Tous gardés, un par identifiant d'essai. Un essai sans date, sans jour local ou sans liste des questions fausses est refusé, comme à l'import (`USER-001-F03`). |
| Réussites | Une par activité : la plus petite version réussie, puis la plus ancienne date et, à date égale, le plus ancien jour local. |
| Badges | Envoyés avec les réussites. Un par identifiant, à la date la plus ancienne avec son jour local (à date égale, le jour local le plus ancien), gardé même si sa condition a changé (DEC-019, DEC-024). |
| Points | Recalculés, jamais envoyés (DEC-018). |
| Favoris, marques et choix de révision | Un changement fait après avoir reçu l'autre l'emporte, quelle que soit la date. Sans cet ordre connu, la date la plus récente gagne ; une date future compte comme la date de réception. À égalité, le favori ou la marque est gardé ; pour les révisions, « Ne plus proposer », puis « Plus tard ». |
| Note changée d'un seul côté | La nouvelle version remplace l'ancienne : l'appareil sait quel texte il avait reçu. |
| Note changée des deux côtés | Les deux textes sont gardés à la suite (`USER-002-F01`). |
| Note supprimée d'un côté, changée de l'autre | Le texte changé est gardé, avec « Cette note avait été supprimée sur un autre appareil ». |
| Deux textes trop longs ensemble | Rien n'est coupé : les deux restent lisibles et cette note attend que l'élève la raccourcisse. Le reste continue. |

- **L'appareil d'abord.** Chaque changement est enregistré sur l'appareil, puis envoyé. Le résultat ne dépend pas
  de l'ordre d'arrivée.
- **Envoyer deux fois la même chose** ne change rien.
- **Des données illisibles sur l'appareil** n'écrasent jamais le compte, ni l'inverse. Une réponse du serveur est
  contrôlée comme un fichier importé.
- **Après chaque réunion,** leçons terminées, points et badges sont réévalués (DEC-015).

### Effacer

« Effacer ma progression » demande : « sur cet appareil » ou « partout ». Les notes ont leur propre effacement,
avec le même choix.

- **Sur cet appareil :** l'envoi et la réception sont mis en pause ; sinon, tout reviendrait aussitôt.
- **Partout :** le compte garde une marque d'effacement, sans se fier aux dates. À sa prochaine connexion, chaque
  appareil retire ce que le compte avait déjà reçu avant cette marque. Ce qu'il n'avait jamais envoyé est gardé à
  part, et la page demande : « 3 éléments n'avaient pas été envoyés : 2 essais de quiz et 1 exercice réussi. »,
  avec « Les garder » ou « Les effacer aussi ». Une réussite de quiz est rétablie si un essai réussi est gardé.
- **La marque reste** aussi longtemps que le compte. Un appareil vide n'est jamais pris pour un effacement.

## Ce que voit l'élève

L'état est écrit dans la partie « Sauvegarde » de l'accueil, et seulement là, sauf problème qui demande une
action :

| Situation | Message |
| --- | --- |
| À jour | « Sauvegardé sur votre compte, aujourd'hui à 18 h 20. » |
| En attente, hors connexion | « Sur cet appareil. Envoi au retour du réseau. » |
| Service en panne | Même message ; nouvel essai automatique, de plus en plus espacé, sans perte. |
| Session terminée | « Reconnectez-vous pour reprendre l'envoi. » |
| Site plus ancien que les données du compte | « Mettez le site à jour pour recevoir votre progression. » Rien n'est envoyé ni reçu entre-temps ; vos essais continuent d'être enregistrés sur cet appareil. |
| Essai de quiz contradictoire | Seul cet essai est mis de côté, ses deux versions gardées sur l'appareil ; le reste est réuni. « Un essai de quiz existe en deux versions. Garder celle du compte ou celle de cet appareil ? » Aucune réussite n'est retirée. La version non choisie reste sur l'appareil et dans l'export, marquée « écartée » ; elle ne compte pas. Le choix vaut pour tous les appareils. |
| Appareil plein, ou résultat trop gros | Règles de `USER-001-F02` ; rien n'est retiré du serveur, et la page l'explique. |
| Service qui ferme définitivement | Annonce au moins 90 jours avant, sauf urgence de sécurité (`OPS-001-F04`) ; export proposé ; les données de l'appareil restent. |

L'envoi se fait pendant que le site est ouvert. Il n'est pas promis en arrière-plan : tous les navigateurs ne le
permettent pas.

**Clavier, lecteur d'écran et petit écran.** Les cases sont de vraies cases avec leur texte entier. Un changement
d'état ordinaire n'est pas annoncé ; un problème l'est une fois. À 360 px, les choix se suivent.

## Traçabilité et recette future

`USER-003` → `USER-003-F02` → `USER-003-US02` (T04 à T06). Critère de la WBS : deux clients peuvent résoudre un
conflit sans perdre une tentative. **Aucun de ces essais n'est encore exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| USER-003-T04 : demander l'accord | TEST-USER-003-08 | Compte neuf → fermer la question → aucun envoi. Cocher la première case → réussites et badges envoyés, aucune note. Contenu envoyé modifié → nouvelle question. |
| USER-003-T04 | TEST-USER-003-09 | Arrêter → plus d'envoi ni de réception. Arrêter et effacer → données absentes du serveur, puis des copies au délai annoncé, appareil intact. Second appareil hors connexion depuis avant l'arrêt → son envoi est refusé. |
| USER-003-T05 : réunir les appareils | TEST-USER-003-10 | Deux appareils hors connexion, même quiz réussi sur l'un, raté sur l'autre → reconnecter dans un ordre, puis dans l'autre → mêmes données partout, deux essais, une réussite, points comptés une fois. Quiz sur l'un, exercice sur l'autre → leçon terminée une fois. First Boot obtenu, puis leçon ajoutée au module → badge présent sur un appareil neuf. |
| USER-003-T05 | TEST-USER-003-11 | Coupure au milieu, même envoi rejoué, réponse abîmée ou d'un format plus récent → aucune perte, aucun doublon. Même identifiant d'essai, deux scores → le reste est réuni, choix proposé, réussite gardée. |
| USER-003-T05 | TEST-USER-003-12 | Note changée d'un seul côté → un seul texte ; des deux → deux textes ; supprimée ici, changée là → texte gardé ; réunion trop longue → rien de coupé. Favori retiré ou note supprimée, puis ancien appareil reconnecté → ils ne reviennent pas. Date de 2030 sur un favori → elle ne gagne pas toujours. |
| USER-003-T05 | TEST-USER-003-13 | « Effacer partout » pendant que l'autre appareil apprend hors connexion → déjà envoyé effacé, jamais envoyé proposé. Même résultat avec une horloge fausse d'un an, dans les deux sens, et un appareil absent depuis un an. « Sur cet appareil » → rien ne revient. |
| USER-003-T06 : dire l'état | TEST-USER-003-14 | Hors connexion, panne, session finie, site ancien, appareil plein, fermeture du service → messages du tableau, cours utilisables, rien retiré du serveur. |
| USER-003-T06 | TEST-USER-003-15 | Appareil contenant déjà des données → se connecter → résumé avant tout échange ; « Annuler » → rien n'a changé ; « Ne prendre que mon compte » → export proposé, confirmation, seul le compte reste. Compte A avec un essai non envoyé, puis compte B → rien de A dans B sans « Réunir ». |
| USER-003-T06 | TEST-USER-003-16 | Relever les envois du navigateur pendant une heure d'usage → seulement les données acceptées, jamais les réponses, pages ou réglages. |

## Décisions et hypothèses

**Déjà fixé :** réunion des réussites (DEC-015) ; sauvegarde locale et contrôles (DEC-018) ; import qui ajoute
(DEC-019) ; réglages hors de la progression (DEC-020) ; badges gardés (DEC-009, DEC-024).

**Hypothèses :** une progression entière reste assez petite pour être envoyée d'un coup ; l'appareil peut retenir
ce qu'il a envoyé, le compte lié et la dernière marque d'effacement.

**Accepté ensuite (DEC-053) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Accord après le compte, cases vides, notes à part ; accord valable pour tout le compte | Un choix libre et précis, fait une fois. | Tout accepter à l'inscription, ou un accord par appareil. |
| Résumé à la première réunion d'un appareil seulement ; « Ne prendre que mon compte », **deux écarts à DEC-019** | Confirmer chaque envoi serait pénible ; une autre personne a pu utiliser l'appareil. | Résumé à chaque fois ; effacer, puis se connecter. |
| Essai contradictoire mis de côté, le reste réuni, **écart à DEC-015** | Un seul essai ne doit pas tout bloquer. | Tout refuser, comme pour un fichier. |
| Retraits de favoris, suppressions de notes et note changée d'un seul côté transmis, **ce qui complète `USER-002-F01`** | Sinon, ils reviendraient à chaque envoi. | Tout ajouter, comme un fichier importé. |
| Effacement partout, avec un choix pour ce qui n'a jamais été envoyé, **ce qui complète DEC-018** | Aucune horloge ne décide. | Tout effacer, ou tout garder. |
| Envoi repris seul au retour du réseau, **ce qui complète DEC-036** | Rejouer un envoi ne change rien. | Un bouton « Envoyer ». |
| Dernière leçon ouverte non envoyée, **écart à l'export de DEC-019** | Elle dit ce que l'élève lit. | L'envoyer pour « Reprendre » partout. |
| État visible seulement dans « Sauvegarde » | La leçon reste calme. | Une icône dans l'en-tête. |
| 90 jours avant une fermeture | Le temps d'exporter. | Un autre délai. |

## Passation

- **Phase documentaire 5 (données) :** marque d'effacement numérotée, sans dépendre de l'horloge ; date des favoris
  et marques ; essai écarté marqué à part dans l'export.
- **`USER-001-F02` et `F03`, `EDU-002-F05`, `USER-002-F01` et `F02`, `UI-001-F03` :** appareil lié à un compte,
  réunion, messages, au moment de développer ce lot.
- **`OPS-001-F04` :** contrôles refaits par le serveur, qui ne croit jamais le navigateur.

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-comptes-sync`, `ela-exigences` | **Bloquants :** badge perdu sur un appareil neuf ; effacement fondé sur l'horloge ; données de deux personnes mélangées ; conflit sans issue. | Règles réécrites, choix signalés, tests ajoutés. |
| `ela-securite-plateforme` | Le site ne peut pas savoir qui a utilisé l'appareil. | Question posée à chaque nouveau lien entre un compte et un appareil. |

Contre-relecture favorable des trois profils. Dernières retouches reprises de leurs textes, sans nouvelle
relecture.

**Suite :** `OPS-001-F04`, exploitation d'un service distant.

## Sources

Lues le 27 décembre 2026 : [règlement (UE)
2016/679](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32016R0679), article 7 (retirer son accord est
aussi simple que le donner) ; [CNIL, consentement](https://www.cnil.fr/fr/les-bases-legales/consentement).
