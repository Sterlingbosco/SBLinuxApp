# USER-001-F03 — Emporter ma progression sur un autre appareil

**Règles acceptées, non développées · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §10.5](../Cahier_de_charge.md) · [Réussites](EDU-002-reussite.md) ·
[Tableau de bord](USER-001-tableau-de-bord.md) ·
[Sauvegarde sur l'appareil](USER-001-sauvegarde-locale.md).

**USER-001-US03.** En tant qu'apprenant sans compte, je veux copier ma progression dans un
fichier et la reprendre ailleurs, sans rien perdre de ce que l'autre appareil contient déjà.

**Périmètre.** Ce lot dit ce que contient le fichier, comment le site le contrôle et ce que
voit l'élève. La façon de réunir deux progressions est déjà fixée par
[EDU-002-F05](EDU-002-reussite.md). Le format technique du fichier relève de
l'architecture.

## Exemple : de l'ordinateur au téléphone

Sur l'ordinateur, l'élève a terminé 7 leçons et réussi l'exercice de « Créer une
arborescence ». Sur le téléphone, il a terminé 3 leçons, dont 2 déjà faites sur
l'ordinateur, et réussi le quiz de « Créer une arborescence ».

Il exporte depuis l'ordinateur, transfère le fichier, puis choisit « Importer une
sauvegarde » sur le téléphone :

> **Ajouter cette sauvegarde ?**
> Sauvegarde du 26 décembre 2026.
> Elle ajoute 5 leçons terminées, 1 exercice réussi et le badge First Boot.
> Grâce à elle, « Créer une arborescence » sera aussi terminée.
> Rien de ce qui est sur cet appareil ne sera retiré.
> N'ajoutez que votre propre sauvegarde : deux progressions réunies ne peuvent plus être
> séparées.
> [ Annuler ] [ Ajouter à ma progression ]

Après confirmation, le téléphone affiche 9 leçons terminées : ses 3, les 5 nouvelles et
« Créer une arborescence ». L'ordinateur, lui, n'a pas changé : pour qu'il reçoive aussi les
acquis du téléphone, il faut exporter dans l'autre sens.

## Exporter

- **Contenu.** Ce que liste « Ce qui est enregistré » dans
  [F02](USER-001-sauvegarde-locale.md), la date de l'export et une marque qui identifie une
  sauvegarde de ce site. Dates, jours locaux et identifiants des questions fausses compris (DEC-050, DEC-051).
  Ni préférences, ni nom, ni réponses données.
- **Seulement ce qui est enregistré.** Une réussite marquée « Non enregistré sur cet
  appareil » n'est pas dans le fichier. Si la page en connaît une, elle le dit avant
  l'export. Une réussite en attente dans un autre onglet n'est pas connue de cette page.
- **Avant le bouton :** « Ce fichier contient vos leçons, dates, résultats et questions manquées. Toute personne
  qui l'obtient peut le lire : ne le publiez pas, et supprimez-le d'un appareil partagé après
  le transfert. »
- **Nom du fichier :** il contient le nom du projet et la date, sans rien de personnel.
- **Après :** « Fichier de sauvegarde préparé. Vérifiez qu'il se trouve bien dans vos
  téléchargements. » Le site ne peut pas savoir si l'élève l'a gardé. En cas d'échec : « Le
  fichier n'a pas pu être préparé. Votre progression n'a pas changé. »
- **Avec « Exporter d'abord »,** les deux avertissements figurent dans la confirmation
  d'effacement, car le reste de la page est alors inaccessible.

À l'export comme à l'import, le site n'envoie le fichier nulle part. Les deux fonctionnent
hors connexion.

L'export n'est pas proposé sans aucune donnée, si le stockage est inaccessible, si les données
sont illisibles (`F02` offre alors le téléchargement tel quel) ou si leur format est plus
récent que le site. Si une conversion a été refusée, il reste possible à partir de l'ancienne
version : c'est là qu'il est le plus utile.

## Importer

### Trois étapes

1. **Contrôler.** Le site lit le fichier sans rien enregistrer.
2. **Montrer.** Il affiche ce qui sera ajouté, comme dans l'exemple.
3. **Ajouter.** Après confirmation, il réunit les deux progressions en une seule opération,
   avec les leçons, projets et badges qui en découlent. Tout est ajouté, ou rien.

**Ce que compte le résumé.** Les leçons publiées, puis les seuls quiz et exercices réussis
des autres leçons publiées, puis les projets déjà terminés dans le fichier et les nouvelles étapes des
autres projets, puis les nouveaux badges, nommés. Un projet que la réunion termine est nommé, comme une
leçon (DEC-026). Les réussites de leçons ou de projets retirés ou absents du catalogue sont
annoncées à part et n'entrent pas dans le total. Pour un acquis déjà présent : « 2 réussites déjà
présentes prendront la version ou la date de la sauvegarde. »

**Si l'appareil change avant la confirmation.** À l'étape 3, le site repart de ce qui est
enregistré à cet instant et refait les contrôles qui dépendent de l'appareil.

- Nouvelle réussite dans un autre onglet : elle est gardée. Le message final donne ce qui a
  réellement été ajouté.
- Progression effacée : rien n'est ajouté. « Votre progression a été effacée dans un autre
  onglet. Vérifiez de nouveau ce qui sera ajouté. », puis un nouveau résumé.
- Conflit apparu : l'import est refusé. Format changé : message de `F02`.

### Ce que devient chaque donnée

| Donnée | Règle |
| --- | --- |
| Résultats de quiz, réussites | Règles de EDU-002-F05 : un résultat par tentative, un seul acquis par contenu. |
| Badges | Un seul par identifiant, avec la date la plus ancienne et son jour local ; à date égale, le jour local le plus ancien. |
| Leçon terminée sans exercice réussi | Gardée : l'exercice a pu devenir vérifié ensuite (DEC-015). |
| Projet terminé sans toutes ses étapes | Gardé : une étape a pu s'ajouter ensuite (DEC-026). |
| Leçon terminée sans quiz réussi | Le site n'en produit pas. Gardée, comme tout fichier modifié mais bien formé. |
| Points | Jamais lus dans le fichier : recalculés à partir des réussites. |
| Contenu inconnu du catalogue | Gardé et signalé : « 2 éléments concernent des leçons ou des projets absents de ce catalogue. » |
| Dernière leçon ouverte | Celle de l'appareil est gardée. À défaut, celle du fichier est prise ; si elle est invalide, elle est ignorée. Si seule cette donnée ne peut pas être enregistrée, l'import réussit quand même. |

### Quand le fichier est refusé

Un refus porte sur **tout le fichier** et ne change rien à l'appareil. Chaque message se
termine par : « Votre progression n'a pas changé. »

| Fichier | Message |
| --- | --- |
| Marque du site absente ou illisible | « Ce fichier n'est pas une sauvegarde de ce site, ou il est abîmé. » |
| Contrôle en échec | « Cette sauvegarde est incomplète ou abîmée. Essayez une autre copie. » |
| Trop volumineux, ou trop d'éléments | « Ce fichier est trop volumineux pour être importé. » |
| Format plus récent | « Cette sauvegarde vient d'une version plus récente du site. Rechargez la page, puis choisissez de nouveau le fichier. Les réussites non enregistrées de cette page seront perdues. » Sans réseau, le message commence par : « Reconnectez-vous d'abord. » |
| Même tentative avec deux résultats différents | « Cette sauvegarde contredit un résultat de quiz déjà présent. » ou, si la contradiction est dans le fichier : « Cette sauvegarde se contredit. » |

**Ancien format.** Le fichier est d'abord contrôlé selon les règles de son format, converti sur
une copie, puis contrôlé de nouveau. Un échec à l'une de ces étapes refuse tout le fichier.

**Contrôles.** Ceux de `F02` s'appliquent : version d'abord, puis structure, types, longueurs
et valeurs possibles. Une date future ou une version de contenu inconnue du catalogue n'est
pas une erreur : l'horloge peut être fausse, ou le catalogue en retard. Les textes du fichier
ne sont jamais interprétés comme du code ni comme une adresse ; les titres affichés viennent
du catalogue, pas du fichier.

Un résultat de quiz sans date, sans jour local ou sans liste des questions fausses est incomplet. Cette liste
peut être vide ; elle compte autant d'identifiants, tous différents, que de réponses fausses. Une réussite ou un
badge sans date ou sans jour local est incomplet aussi. Le jour local ne peut pas s'écarter de plus d'un jour
de la date UTC.

**Limites.** La taille est vérifiée avant la lecture, le nombre d'éléments avant leur
traitement. L'export applique les mêmes limites : si elles sont dépassées, il le dit au lieu
de préparer un fichier qui serait refusé ensuite. Elles sont très au-dessus d'un usage
normal (DEC-061) : 10 Mo (10 000 000 octets), 20 000 résultats de quiz, 5 000 réussites et 500 badges. Le
[format exact](../05_DATA_MODEL/progression.md) est lisible par l'élève et n'est pas chiffré.

- Export impossible : « Votre progression est trop volumineuse pour être exportée. Elle reste
  enregistrée sur cet appareil. »
- Import dont le résultat dépasserait la limite, refusé en entier : « Avec cette sauvegarde,
  votre progression serait trop volumineuse. »

**La marque du site** aide à reconnaître un fichier ; elle ne prouve pas son origine.

### Autres situations

| Situation | Comportement attendu |
| --- | --- |
| Rien de nouveau, par exemple un second import du même fichier | « Cette sauvegarde n'ajoute rien : tout est déjà sur cet appareil. » Pas de bouton « Ajouter ». |
| Seulement des essais de quiz ou des dates à compléter | Le résumé le dit : « Aucune nouvelle réussite. 4 essais de quiz seront ajoutés. » |
| Écriture refusée, place insuffisante | « La sauvegarde n'a pas pu être ajoutée. Votre progression n'a pas changé. », avec « Réessayer d'ajouter » et « Annuler ». |
| Données de l'appareil illisibles | Import impossible : « Les données de cet appareil sont illisibles. Pour importer une sauvegarde, il faut d'abord repartir de zéro. Vous pouvez avant cela télécharger ces données pour demander de l'aide, mais ce fichier ne pourra pas être importé. » |
| Conversion des données de l'appareil refusée | Import impossible : « Votre progression doit d'abord être mise à jour sur cet appareil. », avec « Réessayer de mettre à jour ». |
| Données de l'appareil d'un format plus récent, ou stockage inaccessible | Import impossible ; message de `F02` ou de `F01`. |
| L'élève annule, ou quitte la page avant de confirmer | Rien n'est gardé du fichier. |

## Clavier, lecteur d'écran et petit écran

- **Où.** « Exporter ma progression » et « Importer une sauvegarde » sont dans
  « Sauvegarde ». À la première visite, cette section n'a que l'import ; « J'ai une sauvegarde
  à importer » y mène et donne le focus à ce bouton.
- **Choisir le fichier.** Un bouton ordinaire. Le glisser-déposer peut s'ajouter, jamais le
  remplacer. Si l'élève ferme le sélecteur sans choisir, le focus revient au bouton, sans
  message.
- **Contrôle long.** « Lecture du fichier » est annoncé une fois. Le bouton garde le focus et
  un nouvel appui ne fait rien. À la fin, le focus va au résumé ou au message s'il est encore
  sur ce bouton ; sinon il ne bouge pas, et « Sauvegarde lue : résumé disponible » ou le refus
  est annoncé une fois.
- **Résumé.** Affiché dans la page, sous le bouton, sans fenêtre, avec un titre de niveau 3.
  Le focus y va selon la règle de lecture longue ci-dessus. « Ajouter à ma progression »
  est lu avec « Deux progressions réunies ne
  peuvent plus être séparées ». « Annuler » rend le focus au bouton d'import.
- **Nouveau résumé** après un effacement ailleurs. Il remplace l'ancien. Le message
  d'effacement est placé juste avant son titre ; le focus va à ce titre et les deux sont lus
  ensemble une fois. Un double appui sur « Ajouter » ne confirme jamais le nouveau résumé.
- **Import impossible.** Le message s'affiche dès l'appui sur « Importer une sauvegarde »,
  sans ouvrir le sélecteur, et reçoit le focus. « Réessayer de mettre à jour » : si cela
  réussit, le focus revient au bouton d'import et « Progression mise à jour, vous pouvez
  importer » est annoncé une fois ; sinon, il reste sur le bouton et l'échec est annoncé une
  fois.
- **Message final.** Il remplace le résumé et reçoit le focus, lu une fois : réussite, refus ou
  rien de nouveau. Seule la réussite donne le total : « Sauvegarde ajoutée. 9 leçons
  terminées, dont 6 nouvelles. », suivie d'un lien vers « Reprendre ». « Progression mise à
  jour » n'est pas annoncé en plus dans cet onglet.
- **Écriture refusée.** Le message remplace le résumé et reçoit le focus. Nouvel échec : focus
  sur « Réessayer d'ajouter », « Toujours pas ajoutée. Votre progression n'a pas changé. »
  annoncé une fois.
- À 360 px, les boutons sont entiers, l'un sous l'autre. Le nom du
  fichier choisi, affiché comme simple texte avec le résumé ou le refus, passe à la ligne.

## Recette future

`USER-001` → `USER-001-F03` → `USER-001-US03`. Critère de l'audit : une sauvegarde invalide
est refusée sans modifier la progression existante. Aucun de ces cas n'est encore développé
ni exécuté. La réunion elle-même est vérifiée par TEST-EDU-002-59, 60, 62 et 63.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| USER-001-T10 : exporter | TEST-USER-001-33 | Progression de l'ordinateur, réseau coupé → exporter, importer dans un navigateur sans progression où le site est en cache → mêmes réussites, dates, jours locaux, versions, essais, questions fausses, badges, points et dernière leçon ouverte. Badge présent des deux côtés → un seul, date la plus ancienne. |
| USER-001-T10 | TEST-USER-001-34 | Un nouveau catalogue termine une leçon, écriture refusée → page d'accueil → exporter → les deux avertissements sont lus avant l'export, leçon absente du fichier. Nom du fichier : projet et date seulement. Fichier relu → ni réponse, ni préférence, ni total de points ; aucune requête réseau ne le contient. |
| USER-001-T10 | TEST-USER-001-35 | Aucune donnée, puis données illisibles, puis format plus récent → ouvrir « Sauvegarde » → export absent dans les trois cas. Conversion refusée faute de place → export possible et importable ailleurs ; import impossible ici : message avant tout choix de fichier, focus dessus. |
| USER-001-T11 : contrôler un fichier | TEST-USER-001-36 | 7 leçons terminées → importer tour à tour : une image ; une sauvegarde coupée au milieu ; un fichier trop volumineux ; un petit fichier avec trop d'éléments ; un format plus récent, avec puis sans réseau ; une version absente ; un champ du mauvais type ; un score de 4 sur 3 ; un résultat sans date ; un résultat sans jour local, puis sans liste des questions fausses ; une réussite sans jour local ; un badge sans date, puis sans jour local ; deux fois la même question fausse ; un score de 2 sur 3 avec deux questions fausses ; un jour local éloigné d'une semaine de sa date ; deux fois la même tentative avec des scores différents ; un fichier valable sauf son dernier élément → message prévu par le tableau, page utilisable, aucun ajout même partiel, aucune requête réseau contenant le fichier. Fichier exporté juste sous la limite → accepté. Deux progressions sous la limite dont la réunion la dépasse → import refusé, appareil inchangé. Progression au-dessus de la limite → export refusé avec son message, données intactes. |
| USER-001-T11 | TEST-USER-001-37 | Sauvegarde de chaque ancien format publié (un format d'essai tant qu'il n'en existe qu'un) → importer → mêmes acquis qu'avec le format actuel. Même fichier avec un champ du mauvais type → refusé, appareil inchangé. |
| USER-001-T11 | TEST-USER-001-38 | Identifiant inconnu mais bien écrit → importer → gardé, compté parmi les leçons absentes du catalogue. Recharger, ouvrir le tableau de bord, exporter, réimporter → toujours du texte, sans lien ni effet. Identifiant d'une réussite, d'un essai, d'une question manquée ou d'un badge contenant des balises ou trop long → fichier entier refusé, rien d'interprété. Balises dans la seule dernière leçon → ignorée, le reste importé. Date future, version de quiz plus récente que le catalogue → acceptées. |
| USER-001-T12 : montrer puis ajouter | TEST-USER-001-39 | État de l'exemple → importer → résumé de l'exemple. Annuler → 3 leçons, focus sur le bouton d'import. Recommencer, confirmer → 9 leçons, « Créer une arborescence » terminée une fois. Importer de nouveau → « n'ajoute rien », sans bouton « Ajouter », focus sur ce message. Fichier avec seulement 4 nouveaux essais → le résumé annonce 4 essais et aucune réussite. |
| USER-001-T12 | TEST-USER-001-40 | Coupure pendant l'ajout → rouvrir → tout y est, ou rien ; importer de nouveau → aucun doublon. Autre essai : écriture refusée, page restée ouverte → rien n'est ajouté ; encore refusée → focus sur « Réessayer d'ajouter », échec annoncé une fois ; écriture rétablie → ajout fait une fois. |
| USER-001-T12 | TEST-USER-001-41 | Résumé affiché → réussir un quiz dans un autre onglet, puis confirmer → cette réussite et la sauvegarde sont présentes ; total final exact. Refaire en effaçant la progression dans l'autre onglet → rien n'est ajouté avant une nouvelle confirmation ; message d'effacement et titre du nouveau résumé lus une fois, focus sur ce titre. Double appui sur « Ajouter » → toujours rien d'ajouté. |
| USER-001-T12 | TEST-USER-001-42 | Appareil avec une dernière leçon ouverte → importer un fichier qui en porte une autre → celle de l'appareil est gardée. Appareil neuf → celle du fichier. Si elle est invalide → ignorée, acquis importés. |
| USER-001-T12 | TEST-USER-001-43 | Données de l'appareil illisibles → importer → refus, données identiques. Télécharger, « Repartir de zéro », importer la sauvegarde valable de départ → sa progression. Importer le fichier téléchargé tel quel → refus. |
| USER-001-T13 : importer sans la vue ni la souris | TEST-USER-001-44 | Clavier et lecteur d'écran à 360 px, première visite → « J'ai une sauvegarde à importer » → focus sur « Importer une sauvegarde ». Fermer le sélecteur → focus au bouton. Choisir un fichier → focus sur le titre du résumé. Tab jusqu'à « Ajouter » → avertissement lu avec le bouton. Confirmer → message lu une fois avec le total. Autre essai, fichier refusé → message lu une fois. Lecture ralentie → « Lecture du fichier » annoncé une fois ; se déplacer pendant l'attente → focus inchangé, résultat annoncé. Boutons et long nom de fichier entiers, page non élargie. |
| USER-001-T11 | TEST-USER-001-59 | Appareil sans progression → importer un fichier au maximum exact de chaque limite → accepté. Un octet, un essai, une réussite ou un badge de plus → refus entier, appareil inchangé (DEC-061). |
| USER-001-T10 | TEST-USER-001-60 | Progression de l'appareil au-dessus d'une limite → réussir un quiz, rouvrir, puis exporter → acquis gardés ; export refusé avec le message prévu, rien n'est retiré (DEC-061). |
| USER-001-T11 | TEST-USER-001-61 | Quiz de 3 questions, 2 justes, seuil 80, déclaré réussi → importer → refus. Version de contenu 10 000 → pas refusée pour cette raison (DEC-061). |

## Décisions et hypothèses

**Déjà fixé :** réunion de deux sauvegardes, refus entier en cas de conflit (DEC-015) ;
aucun compte ni envoi (DEC-001) ; une sauvegarde invalide ne change rien (audit, `USER-001`) ;
les choix de `F02`, dont ce lot dépend (DEC-018).

**Décidé ensuite (DEC-019) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Montrer un résumé avant d'ajouter | L'ajout ne peut pas être annulé ; l'élève voit s'il s'est trompé de fichier. | Importer aussitôt. |
| Ajouter seulement, sans option « Remplacer » | Aucun import ne peut faire perdre un acquis. Pour remplacer : effacer, puis importer. | Proposer les deux. |
| Pas d'import tant que les données de l'appareil sont illisibles | Aucune donnée n'est écrasée sans demande claire. | Importer à leur place après confirmation. |
| Garder la dernière leçon ouverte de l'appareil | L'élève reprend ce qu'il faisait ici. | Prendre celle du fichier. |
| Fichier sans mot de passe | Ni nom, ni réponse donnée ; un mot de passe oublié rendrait la sauvegarde inutilisable. | Fichier chiffré. |
| Préférences hors du fichier, **alors que le §10.5 du cahier les range parmi les données à exporter** | Elles dépendent de l'appareil, comme la taille du texte. | Les inclure dans le fichier. |
| Accepter un fichier modifié à la main s'il est bien formé | La progression ne certifie rien (DEC-014). | Signer le fichier, ce qu'un site statique ne peut pas garantir. |
| Refuser un import dont le résultat dépasserait la limite de taille | L'élève garde toujours la possibilité d'exporter. | Accepter l'import et perdre l'export. |
| Garder une leçon terminée sans son quiz réussi | Même règle que pour un fichier modifié. | Refuser le fichier. |
| Badge en double : garder la date la plus ancienne | Même esprit que pour les réussites. | Garder celle de l'appareil. |
| Garder et signaler un contenu inconnu du catalogue | Le catalogue en cache peut être en retard. | L'ignorer, ou refuser le fichier. |
| Nouveau résumé si la progression a été effacée entre-temps | L'effacement demandé est respecté, et l'élève confirme ce qu'il voit. | Ajouter quand même. |

Accepter un fichier modifié serait à rouvrir avant tout classement ou certificat.

**Revue spécialisée.** Aucun point bloquant. `ela-progression-locale` a fait traiter
l'effacement pendant le résumé, la conversion refusée et deux tests inexacts ;
`ela-securite-plateforme`, les limites de taille, le contrôle avant conversion et
l'avertissement de l'export ; `ela-accessibilite`, le focus, les échecs et « Exporter
d'abord » ; `ela-exigences`, l'écart au cahier et les choix non signalés. Ces avis ne valent
pas validation humaine.

**Passation.**

- **Report de DEC-061 :** format du fichier, marque du site et limites sont fixés dans
  [La progression](../05_DATA_MODEL/progression.md).
- **`USER-001-F04` :** les préférences restent hors du fichier (DEC-020).
- **`GAME-001` :** un badge importé reste acquis, même si sa condition a changé.

**Suite :** [USER-001-F04](USER-001-preferences.md), préférences d'affichage.
