# USER-001-F02 — Garder ma progression sur cet appareil

**Règles acceptées, non développées · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §10.5](../Cahier_de_charge.md) · [Réussites](EDU-002-reussite.md) ·
[Tableau de bord](USER-001-tableau-de-bord.md) · [Risques](../00_PROJECT_AUDIT.md).

**USER-001-US02.** En tant qu'apprenant sans compte, je veux que mes réussites soient
encore là demain, même si le site a changé entre-temps, et savoir franchement quand elles
ne sont pas enregistrées.

**Périmètre.** Ce lot dit ce qui est enregistré, quand, et comment ne rien perdre par la
faute du site. L'export et l'import relèvent de `USER-001-F03`, les préférences
d'affichage de `F04`. La progression sera rangée dans IndexedDB (DEC-059).

## Exemple : une mise à jour pendant la semaine

| Moment | Ce qui se passe | Ce que voit l'élève |
| --- | --- | --- |
| Lundi | Il réussit le quiz d'une leçon à exercice de lecture. Résultat, quiz réussi et leçon terminée sont enregistrés ensemble. | « Quiz réussi. Leçon terminée. » |
| Mercredi | Le site change sa façon de ranger les données. À l'ouverture, il prépare une version convertie, la contrôle, puis remplace l'ancienne. | Rien de particulier : ses acquis sont là. |
| Mercredi, sur un autre appareil | Le téléphone s'éteint pendant la conversion. | À la réouverture, l'ancienne version est intacte et la conversion reprend du début. |

## Ce qui est enregistré

| Donnée | Contenu | Sert à |
| --- | --- | --- |
| Réussites | Nature (quiz, exercice, leçon, étape de projet, projet), identifiant du contenu, date, jour local (DEC-050) et, sauf pour une leçon ou un projet, version | Progression, points |
| Résultats de quiz | Ceux que définit [EDU-002-F02](EDU-002-quiz.md), avec leur identifiant de tentative, leur date, leur jour local (DEC-050) et les identifiants des questions fausses (DEC-051) | Historique, révisions et régularité, après le lancement |
| Badges | Identifiant, date et jour local (DEC-050) | Garder un badge acquis (`GAME-001`) |
| Version du format | Un nombre entier croissant | Convertir ou refuser |
| Dernière leçon ouverte, **à part** | Identifiant de la leçon et de son parcours | Reprise |

**Pourquoi dès le lancement ?** Ces dates et ces questions ne se retrouvent pas après coup. L'élève qui
commence le premier jour aura donc un historique complet quand ces pages existeront.

**Jamais enregistrés :** réponses données, commandes, indices ouverts, temps passé, nom ou
adresse. Le score de chaque quiz envoyé est enregistré, même non réussi. Le total des points
ne l'est pas : il se recalcule à partir des réussites, ce qui évite deux chiffres différents.

Tout reste dans le navigateur. Rien n'est envoyé. La forme exacte est dans
[La progression](../05_DATA_MODEL/progression.md) (DEC-061). Dans un format connu, un champ inconnu rend les données
illisibles : le perdre sans le dire serait pire. Tout champ ajouté, retiré ou
qui change de sens, et toute valeur ou limite nouvelle, augmente donc la version du format.

## Règles

### Enregistrer sans tromper

- **Aussitôt.** Une réussite s'enregistre au moment où elle se produit, sans bouton
  « Enregistrer ».
- **Ensemble ou pas du tout.** Ce qu'une même action produit forme un seul enregistrement :
  résultat, réussites, leçon ou projet terminé et badge. Une coupure ne laisse pas la moitié.
- **Leçon ou projet terminé après coup.** Quand un nouveau catalogue en termine un, cette écriture
  est séparée. Si elle est refusée, les réussites déjà enregistrées restent et le site
  réessaie à la prochaine ouverture (EDU-002-F05).
- **Confirmé avant d'être annoncé.** Le site n'annonce une réussite comme acquise qu'après
  confirmation de l'écriture. En cas de refus : « Non enregistré sur cet appareil », avec
  « Réessayer » tant que la page reste ouverte. La date et le jour local restent ceux de l'envoi ou de la
  réussite, pas ceux du nouvel essai d'enregistrement.
- **La dernière leçon ouverte est secondaire.** Si elle est illisible ou refusée, les acquis
  restent lisibles et aucun message d'erreur n'apparaît.

### Demander au navigateur de garder plus longtemps

Après la première réussite **enregistrée**, obtenue ou importée, le site demande une fois au navigateur de
garder ses données
plus longtemps (DEC-059). Jamais à l'arrivée. La réussite est annoncée sans attendre la réponse. Certains
navigateurs posent alors une question à l'élève.
Un accord, un refus ou une fonction absente ne changent rien à l'écran : le conseil d'exporter reste, et
le site ne promet rien. Il ne redemande pas ensuite. Ce fait est noté à côté des réglages, jamais dans la
progression ni dans l'export. « Effacer ma progression » et « Rétablir les réglages d'origine » le gardent. Il
est noté avant la demande ; s'il ne peut pas l'être, le site ne demande rien.

### Plusieurs onglets

- **Ajouter, jamais remplacer.** Avant d'écrire, un onglet part de ce qui est enregistré à
  cet instant, pas de ce qu'il avait lu à son ouverture. Lire, calculer (leçon ou projet
  terminé, badge) et écrire forment une seule opération, qu'aucun autre onglet ne peut interrompre.
  Deux acquis identiques suivent le départage de EDU-002-F05.
- **Après un effacement.** Un onglet resté ouvert ne réécrit pas les anciens acquis. Une réussite non enregistrée,
  obtenue avant l'effacement, ne peut plus l'être : « Réessayer » disparaît et le site affiche « Votre progression
  a été effacée dans un autre onglet. » Chaque écriture vérifie donc qu'aucun effacement n'a eu lieu depuis la
  réussite. Une réussite obtenue ensuite est nouvelle : elle s'enregistre normalement. **Une exception
  (DEC-060) :** si le stockage était inaccessible depuis l'ouverture de la page, elle ne peut pas savoir qu'un
  effacement a eu lieu. « Réessayer » enregistre alors la réussite, pour ne pas en perdre une vraie.
- **Ancienne page, nouveau format.** Une page dont le format est plus ancien que celui
  des données enregistrées n'écrit plus. Ce n'est pas le moment d'ouverture de l'onglet
  qui décide : dès la première version du site, le format est contrôlé avant chaque écriture.
  Si la page découvre ce format plus récent à l'ouverture, le tableau ci-dessous s'applique.
  Si elle était déjà chargée et le rencontre lors d'une écriture, message :
  « Le site a été mis à jour. Pour enregistrer vos prochaines réussites, rechargez
  la page. Le travail en cours et les réussites non enregistrées de cette page seront
  perdus. » Bouton : « Recharger la page ». Jamais de rechargement automatique, ni de
  « Réessayer », qui échouerait toujours.
- **Conversion faite par un autre onglet compatible.** Avant de convertir ou de réessayer,
  relire le format qui fait foi dans l'opération indivisible. S'il est déjà celui de la
  page, ajouter la réussite en attente aux données actuelles, avec le même identifiant de
  tentative, sans reconvertir l'ancienne copie ni demander de rechargement. Les règles
  d'effacement et de départage ci-dessus continuent de s'appliquer.

### Quand le format change

| Données trouvées | Comportement |
| --- | --- |
| Format actuel | Lecture normale. |
| Format plus ancien | Conversion d'une copie, contrôle, puis remplacement. Un seul onglet convertit à la fois. |
| Conversion interrompue | L'ancienne version fait encore foi ; la conversion reprend du début. |
| Conversion refusée, par exemple faute de place | Acquis lus dans l'ancienne version et affichés. Nouvelle réussite : « Non enregistré sur cet appareil » et « Réessayer ». Si l'ancienne version ne peut pas être lue : données illisibles. |
| Format plus récent que le site affiché | Lecture et écriture suspendues : « Votre progression a été enregistrée par une version plus récente du site. Rechargez la page. » Sans réseau : « Reconnectez-vous, puis rechargez. » Ni « Repartir de zéro », ni « Effacer ma progression », ni « Réessayer d'enregistrer » ne sont proposés : les données sont saines, et seul le rechargement peut aider. |
| Données illisibles | Voir ci-dessous. |

**Une seule version fait foi à tout moment.** Dès que la nouvelle est confirmée, l'ancienne
n'est plus jamais convertie, même si son retrait a échoué.

Un identifiant de leçon inconnu du catalogue n'est pas une erreur : l'acquis est conservé
tel quel, sans lien.

### Contrôler ce qui est lu

À chaque ouverture, le site lit d'abord la version du format. Si elle est plus récente que la
sienne, il s'arrête là et suit le tableau ci-dessus. Sinon, il contrôle la structure, les
types, les longueurs et les valeurs possibles, selon les règles de ce format. Si un contrôle
des acquis échoue, ou si la version est absente ou invalide, les données sont « illisibles ».
Les champs obligatoires sont les mêmes que pour un fichier importé ([F03](USER-001-export-import.md)). La
dernière leçon ouverte est contrôlée à part : invalide, elle est seulement considérée
comme inconnue.

Une valeur enregistrée est toujours affichée comme du texte, jamais interprétée comme du
code, une mise en forme ou une adresse. Le site ne lit, ne convertit et n'efface que ses propres données.

### Quand les données sont illisibles

Le site n'efface rien et n'écrit rien à leur place. À la place de « Reprendre », il affiche le
message de `F01`, « Réessayer » et un lien « Autres solutions » vers la section
« Sauvegarde », qui propose :

1. « Télécharger les données telles quelles », précédé de : « Ce fichier contient votre progression : leçons,
   dates, résultats et questions manquées. Ne le publiez pas ; envoyez-le seulement à une
   personne de confiance. » Le site n'envoie pas ce fichier et n'en affiche pas le contenu ;
2. « Repartir de zéro ». Confirmation : « Repartir de zéro ? Les données illisibles de cet
   appareil seront supprimées. Cette action est définitive. Le fichier téléchargé contient
   votre progression : ne le publiez pas. » Choix, dans l'ordre : « Garder les données »,
   « Télécharger les données telles quelles » et « Repartir de zéro ».

Les leçons restent utilisables pendant ce temps, avec « Non enregistré sur cet appareil ».
Si le navigateur refuse toute lecture, il n'y a rien à télécharger : c'est le stockage
inaccessible de `F01`, avec « Réessayer » seulement.

### Effacer ma progression

L'action se trouve dans « Sauvegarde », pas à côté de « Reprendre ». Confirmation : « Effacer
votre progression sur cet appareil ? Vos 7 leçons terminées, vos projets, vos points et vos badges
seront supprimés. Cette action est définitive. » Les projets ne sont cités que si une étape au moins
est réussie, les leçons que s'il y en a. Choix, dans l'ordre : « Garder ma progression »,
« Exporter d'abord » (`F03`) et « Effacer ma progression ».

« Exporter d'abord » n'efface rien : la confirmation reste ouverte et attend un nouveau choix.
Elle contient les avertissements de [F03](USER-001-export-import.md) : contenu du fichier et,
s'il y a lieu, réussite non enregistrée qui n'y figurera pas.

Tout ce que liste « Ce qui est enregistré » est supprimé ensemble, restes d'une conversion
compris. Les leçons en cache, les préférences et les fichiers déjà téléchargés restent.
Les petites notes qui disent d'où vient l'élève (`UI-001-F01`, DEC-060) sont retirées juste après. Si ce retrait
échoue, l'effacement reste réussi ; elles sont retirées à la prochaine ouverture du site.
Une note restée là n'est plus appliquée : elle porte l'ancien repère d'effacement (DEC-061).

Si la suppression échoue, rien n'est supprimé : « Votre progression n'a pas pu être effacée.
Elle est intacte. » ou, pour « Repartir de zéro » : « Les données n'ont pas pu être
supprimées. Elles sont intactes. »

## Ce que le site ne peut pas garantir

- **Le navigateur peut effacer seul.** Manque de place, nettoyage par l'utilisateur, fin
  d'une navigation privée. Safari efface aussi les données qu'un site a enregistrées après
  sept jours d'utilisation du navigateur sans interaction avec ce site. Le site ne peut pas
  distinguer ce cas d'une première visite.
- **Ce que le site en dit.** Dans « Sauvegarde » : « Votre progression est gardée par ce
  navigateur, qui peut l'effacer, par exemple après une longue absence. Exportez-la pour en
  avoir une copie. » Une phrase, sans alerte ni compte à rebours.
- **Appareil partagé.** Toute personne qui utilise ce navigateur voit et modifie cette
  progression. Il n'y a ni profil, ni mot de passe au MVP. « Sauvegarde » le dit : « Sur un
  appareil partagé, les autres utilisateurs de ce navigateur peuvent voir et modifier votre
  progression. »
- **Adresse partagée.** Tant que le site partage son adresse avec d'autres projets du même
  compte, ceux-ci peuvent techniquement lire, modifier ou effacer cette progression.
- **Progression modifiable.** Un utilisateur averti peut changer ces données. Accepté au
  MVP : elles ne certifient rien (DEC-014).

### Clavier, lecteur d'écran et petit écran

- **Confirmations.** Elles suivent [LAB-001-F05](LAB-001-reinitialisation.md) : reste de la
  page inaccessible, focus sur le premier choix, Tab et Maj+Tab sur les trois boutons, Échap
  et Retour pour garder, boutons entiers l'un sous l'autre à 360 px.
- **Exporter ou télécharger.** Le focus reste sur le bouton. « Fichier de sauvegarde
  préparé », « Fichier de données préparé » ou l'échec est affiché et annoncé une fois.
- **Après un effacement.** Focus sur le titre de la page d'accueil et « Progression effacée »,
  lus ensemble une fois. En cas d'échec, la confirmation se ferme ; le message, placé juste
  après le bouton utilisé, reçoit le focus.
- **« Réessayer ».** Lu « Réessayer d'enregistrer » ou « Réessayer de lire la progression ».
  Enregistrement réussi : le bouton disparaît, le focus va à « Enregistré sur cet appareil »,
  lu une fois. Nouvel échec : focus sur le bouton, « Toujours non enregistré » annoncé une
  fois. Effacement dans un autre onglet : le focus va au message s'il était sur le bouton ;
  sinon, il ne bouge pas et le message est annoncé une fois, au retour sur l'onglet.
- **« Le site a été mis à jour ».** S'il apparaît pendant l'enregistrement d'une réussite,
  ce message suit « Non enregistré sur cet appareil » dans le bloc du score ou du bilan, et
  il est lu avec lui, sans annonce séparée. Sinon, il est placé au début du contenu et
  annoncé une fois, sans déplacer le focus.

## Recette future

`USER-001` → `USER-001-F02` → `USER-001-US02`. Critère de la WBS : le rechargement conserve
la progression. Aucun de ces cas n'est encore développé ni exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| USER-001-T05 : enregistrer une réussite | TEST-USER-001-17 | Leçon à exercice de lecture → réussir le quiz, fermer le navigateur dès que « Quiz réussi » est affiché, rouvrir → résultat, quiz réussi, leçon terminée et points présents. |
| USER-001-T05 | TEST-USER-001-18 | Coupure simulée au milieu de l'enregistrement → rouvrir → tout y est, ou rien ; jamais une leçon terminée sans son quiz. |
| USER-001-T05 | TEST-USER-001-19 | Écriture refusée → réussir un quiz → « Non enregistré sur cet appareil ». Écriture rétablie, « Réessayer » → enregistré une fois, avec le même identifiant de tentative, la même date et le même jour local, même si minuit est passé ; focus sur « Enregistré sur cet appareil », lu une fois. Encore refusée → focus sur le bouton, « Toujours non enregistré » annoncé une fois. |
| USER-001-T05 | TEST-USER-001-20 | Répondre à un quiz, taper des commandes, ouvrir un indice, puis lire les données enregistrées → score, date, jour local et identifiants des questions fausses présents, mais ni réponse donnée, ni commande, ni indice, ni total de points ; aucune requête réseau ne contient la progression. |
| USER-001-T05 | TEST-USER-001-21 | Dernière leçon ouverte illisible, acquis valides → ouvrir le site → acquis affichés, sans message d'erreur, reprise selon F01 (dernière leçon inconnue). Même résultat si seule son écriture est refusée. |
| USER-001-T06 : écrire depuis plusieurs onglets | TEST-USER-001-22 | Deux onglets ouverts sur deux leçons → réussir le quiz de l'une, puis de l'autre, sans recharger → les deux réussites sont conservées. Refaire avec deux écritures déclenchées au même moment → même résultat. Même essai avec l'exercice et le quiz d'une même leçon → leçon terminée une seule fois. |
| USER-001-T06 | TEST-USER-001-23 | Deux onglets, 7 leçons terminées → effacer dans l'un, réussir un quiz dans l'autre → seuls existent le résultat, le quiz réussi et, si rien d'autre n'est demandé, la leçon terminée. Autre cas : réussite non enregistrée dans un onglet, effacement dans l'autre, stockage rétabli → « Réessayer » a disparu, message d'effacement, rien n'est écrit. Si le focus était sur « Réessayer », il va au message, lu une fois ; sinon, il est inchangé et le message est annoncé une fois. |
| USER-001-T06 | TEST-USER-001-24 | Page déjà chargée avec le format 1, puis données converties au format 2 par une autre version du site → réussir un quiz dans cette ancienne page → rien n'est écrit, mention « Non enregistré », sans « Réessayer ». Focus sur le score ; score, « Non enregistré » et message de mise à jour, qui annonce la perte au rechargement, lus ensemble une fois. Données converties intactes. |
| USER-001-T06 | TEST-USER-001-56 | Stockage refusé dès l'ouverture de la page, quiz réussi → rétablir le stockage, « Réessayer » → réussite enregistrée une fois, sans message d'effacement. Même départ, mais progression effacée dans un autre onglet avant de réessayer → seule cette réussite est enregistrée, aucun ancien acquis ne revient. Autre essai : aucun effacement auparavant, stockage lisible mais écriture refusée, quiz réussi dans A ; première réussite enregistrée dans B, écriture rétablie → « Réessayer » dans A ajoute la sienne, sans message d'effacement. |
| USER-001-T07 : changer de format | TEST-USER-001-25 | Données de chaque ancien format publié (un format d'essai tant qu'il n'en existe qu'un), dont une réussite de leçon inconnue du catalogue → ouvrir le site → mêmes réussites, dates, jours locaux, versions, résultats, questions fausses et badges qu'avant. |
| USER-001-T07 | TEST-USER-001-26 | Interrompre la conversion à chaque étape, puis rouvrir → acquis complets, conversion terminée une seule fois. Interrompre juste avant le retrait de l'ancienne version, rouvrir, réussir un quiz, rouvrir → réussite conservée. Effacer, rouvrir → toujours vide. |
| USER-001-T07 | TEST-USER-001-27 | Format plus récent que le site en cache et de structure inconnue de lui, réseau coupé → message de reconnexion, données identiques octet pour octet, ni « Repartir de zéro », ni « Effacer ». Réseau rétabli, recharger → acquis affichés. |
| USER-001-T07 | TEST-USER-001-31 | Place insuffisante pour convertir → ouvrir le site, réussir un quiz → anciens acquis affichés et intacts, « Non enregistré » pour le nouveau. Place rétablie, « Réessayer » → conversion faite, tout est enregistré une fois. Autre essai : A et B connaissent tous deux le format 2, conversion depuis le format 1 refusée dans A, quiz en attente dans A ; B convertit puis enregistre une réussite → « Réessayer » dans A → les acquis de B et la tentative de A sont conservés, cette dernière une seule fois avec son identifiant initial ; aucune seconde conversion ni demande de rechargement. |
| USER-001-T08 : sortir d'un état illisible | TEST-USER-001-28 | Données illisibles → « Télécharger les données telles quelles » → avertissement lu avant, fichier au contenu identique, données en place, annonce unique, focus sur le bouton, aucune requête réseau. « Repartir de zéro » → aucun nombre de leçons dans la confirmation ; garder → inchangé ; confirmer → première visite, enregistrement de nouveau possible. |
| USER-001-T08 | TEST-USER-001-32 | Champ du mauvais type, ou balises dans l'identifiant d'une réussite, d'un essai, d'une question manquée ou d'un badge → données illisibles, inchangées, rien d'interprété. Identifiant inconnu mais bien écrit → gardé, sans lien ni effet. |
| USER-001-T09 : effacer | TEST-USER-001-29 | 7 leçons terminées, donnée témoin d'un autre projet à la même adresse → effacer, « Garder ma progression » → inchangé. Réussite non enregistrée connue de la page → avertissement lu dans la confirmation. « Exporter d'abord » → confirmation ouverte, rien d'effacé. Confirmer → première visite ; leçons en cache, préférences et donnée témoin conservées. Effacement refusé → confirmation fermée, rien n'est supprimé, focus sur le message. |
| USER-001-T09 | TEST-USER-001-30 | Clavier et lecteur d'écran à 360 px → ouvrir la confirmation → conséquences lues une fois, focus sur « Garder ma progression » ; Tab et Maj+Tab ne passent que par les trois boutons, la lecture libre n'atteint pas le reste de la page ; Échap → retour au bouton. Geste Retour au toucher → fermée, progression intacte. Boutons entiers, l'un sous l'autre. Confirmer → « Progression effacée » et titre lus une fois. |
| USER-001-T05 | TEST-USER-001-54 | Première visite → lire deux leçons → aucune demande au navigateur. Réussir un quiz → une seule demande, après l'enregistrement. Refuser, puis accepter dans un autre essai, puis navigateur sans cette fonction → même écran, conseil d'exporter présent. Autre réussite, puis nouvelle visite → pas de nouvelle demande. Effacer la progression, rétablir les réglages, réussir un quiz → pas de nouvelle demande. Première réussite importée → une demande. Question laissée sans réponse → réussite annoncée et enregistrée. Note refusée → aucune demande, réussite enregistrée. |
| USER-001-T08 | TEST-USER-001-57 | Format connu avec un champ inconnu, un score à virgule, une date impossible ou une `version` sur une leçon → ouvrir → données illisibles, inchangées. Format plus récent avec un champ inconnu → message du format plus récent, pas « illisibles » (DEC-061). |
| USER-001-T09 | TEST-USER-001-58 | L'onglet A laisse une note de passage, l'onglet B efface et le retrait de la note échoue → ouvrir la page visée → note non appliquée, ouverture ordinaire. Repère illisible à l'arrivée → ouverture ordinaire aussi ; illisible au départ → aucune note laissée (DEC-061). |

## Décisions et hypothèses

**Déjà fixé :** mode invité, sans compte ni envoi (DEC-001) ; réponses données non transmises (DEC-010,
modifiée par DEC-051 pour les seuls identifiants des questions fausses) ; réussite acquise seulement une fois
enregistrée, fusion et réévaluation
(DEC-015) ; protection des données illisibles (règle de `USER-001-F01`).

**Décidé ensuite (DEC-018) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Recalculer les points au lieu de les enregistrer | Un seul chiffre possible, même après une fusion. Si le barème change, le total change aussi ([GAME-001-F01](GAME-001-bareme.md)). | Enregistrer le total. |
| Données illisibles traitées en bloc | Simple et prudent : pas de progression amputée sans le dire. | Récupérer ce qui est lisible et signaler le reste. |
| Suspendre l'enregistrement si le format est plus récent | Un ancien site pourrait abîmer des données qu'il ne comprend pas. | Lire sans écrire. |
| Prévenir par une phrase que le navigateur peut effacer | Vrai et utile, sans inquiéter à chaque visite. | Un rappel périodique d'exporter. |
| Effacement complet seulement, en gardant leçons en cache et préférences | Une règle claire. Ces données ne sont pas des acquis. | Effacer un parcours ou une leçon ; tout supprimer. |
| Message propre au format plus récent, **qui remplace le message commun de `F01`** | Il dit quoi faire : recharger. | Garder « Votre progression ne peut pas être lue ». |
| Une page dont le format est plus ancien que celui des données n'écrit plus | Elle ne connaît pas le nouveau format ; un autre onglet qui le connaît peut continuer. | Recharger automatiquement, au risque de perdre le travail en cours. |
| Une réussite en attente disparaît si la progression est effacée ailleurs, sauf l'exception de DEC-060 | L'effacement demandé est respecté. | La laisser s'enregistrer. |
| Garder le score de tous les quiz envoyés, même ratés | Déjà prévu par EDU-002-F02 et F05 ; prépare l'historique. | Garder seulement les acquis, ce qui rouvrirait ces règles. |

**Revue spécialisée.** `ela-progression-locale` a relevé deux points bloquants, corrigés : deux
écritures simultanées pouvaient perdre une réussite, et une ancienne version restée après une
conversion pouvait faire disparaître ou revenir des acquis. `ela-securite-plateforme` a fait
ajouter le contrôle des données lues, l'avertissement avant téléchargement et le risque
d'adresse partagée ; `ela-accessibilite`, les confirmations, le focus et l'avertissement de
perte au rechargement ; `ela-exigences`, l'écart avec `F01`, les tests et les choix à
signaler. Ces avis ne valent pas validation humaine.

**Contre-revue transversale.** La règle de blocage porte sur le format compris par la
page, et non sur son ouverture avant une conversion. Les cas 24 et 31 distinguent une
ancienne page d'un onglet compatible, pour ne pas perdre une réussite en attente.
Profils consultés : `ela-progression-locale` et `ela-exigences`.

**Passation.**

- **Architecture (DEC-059) :** IndexedDB doit prouver une opération indivisible entre onglets et une suppression
  complète. Effacer vide les données dans une transaction, sans supprimer la base, et change un repère
  d'effacement au hasard, à part et sans donnée personnelle (DEC-060). Un ancien onglet ne doit bloquer ni la
  conversion ni l'effacement : essai avec deux onglets.
- **Adresse du site, à décider avant la mise en ligne :** `sterlingbosco.github.io` sert les
  sites Pages de ce compte, sauf ceux qui ont leur propre domaine. Ils partagent la même
  origine, donc le même stockage et ses quotas. Des noms propres au projet évitent les
  collisions, pas l'accès. Choisir un domaine propre à ce projet, ou accepter le risque.
  Changer d'adresse ensuite ferait repartir les élèves de zéro, sauf export puis import.
- **`CORE-001-F04` :** face à un format plus récent, le rechargement doit charger la version à
  jour du site, pas celle du cache.
- **`USER-001-F03` :** l'export reprend « Ce qui est enregistré » et la version du format.
  Dire si un import est possible quand les données de l'appareil sont illisibles. Appliquer au
  fichier les contrôles de ce lot, avec une taille maximale.
- **`GAME-001` :** l'effet d'un changement de barème est traité dans [F01](GAME-001-bareme.md).

**Sources** consultées le 26 décembre 2026 :
[limite de sept jours, WebKit, 2020](https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/),
dont les applications ajoutées à l'écran d'accueil ont leur propre compteur ;
[quotas et effacement, MDN](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria) ;
[origine, MDN](https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy). Le
comportement actuel de Safari et l'effet du stockage persistant sur cette limite restent à
vérifier sur un appareil.

**Suite :** [USER-001-F03](USER-001-export-import.md), exporter et importer sa progression.
