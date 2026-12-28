# USER-001-F01 — Voir où j'en suis et reprendre

**Règles acceptées, non développées · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§3.1 et 10.4](../Cahier_de_charge.md) · [Catalogue](EDU-001-catalogue.md) ·
[Leçons du lancement](EDU-001-couverture-mvp.md) · [Réussites](EDU-002-reussite.md).

**USER-001-US01.** En tant qu'apprenant sans compte, je veux retrouver le lendemain la
leçon que j'avais commencée et savoir ce qu'il y reste à faire, sans chercher ni
recommencer ce que j'ai déjà réussi.

**Périmètre.** Ce lot définit la page d'accueil et le choix de la leçon à reprendre.
L'enregistrement relève de `USER-001-F02`, l'export et l'import de `F03`, le calcul des
points et des badges de `GAME-001`.

## Exemple : la reprise le lendemain

Lundi, l'élève a terminé le module « Introduction à Linux » (6 leçons) et la leçon « Se
repérer dans l'arborescence ». Il ouvre « Créer une arborescence », réussit l'exercice et
ferme le navigateur avant le quiz. Mardi, il ouvre le site :

> **Reprendre : Créer une arborescence**
> Exercice réussi. Pour terminer la leçon, il reste le quiz.
> [ Aller au quiz ]
>
> **Votre progression : 7 leçons terminées sur 32**
> Introduction à Linux — terminé, 6 sur 6
> Commandes Linux — en cours, 1 sur 8 · Continuer Commandes Linux
> Architecture Kernel — à commencer, 0 sur 7 · Commencer Architecture Kernel
> Bootloader et Device Tree — à commencer, 0 sur 11 · Commencer Bootloader et Device Tree
>   Module Démarrage — 0 sur 6
>   Module Device Tree — 0 sur 5
>
> **310 points (XP)** · Comment gagner des points ?
> Badge First Boot : module Introduction à Linux terminé
>
> Votre progression est enregistrée dans ce navigateur, sur cet appareil.

Les 310 points viennent du [barème](GAME-001-bareme.md) : 7 quiz et 5 exercices vérifiés à 20
points, 7 leçons à 10 points. Les noms de modules sont provisoires.

## Quelle leçon reprendre ?

Le site retient la **dernière leçon ouverte** : celle dont la page a été chargée en dernier. Revenir sur un onglet
déjà ouvert ne compte pas, ni revenir à une leçon par Retour ou Suivant du navigateur ; la recharger compte
(DEC-060). Ouvrir une leçon depuis un projet, depuis une définition, depuis une recherche ouverte dans une leçon
ou une étape, ou depuis un glossaire ouvert dans une leçon, une étape ou la page d'un projet ne compte pas non
plus (DEC-026 à DEC-028). Ouvrir une leçon n'est pas une réussite. Le site applique la première ligne qui
convient :

| N° | Situation | Proposition |
| --- | --- | --- |
| 1 | Aucune leçon publiée | « Aucun parcours publié » (EDU-001) |
| 2 | Toutes les leçons publiées sont terminées | « Toutes les leçons publiées sont terminées », avec un lien vers les parcours pour réviser. S'il reste des projets, ils sont nommés, avec leur lien (DEC-026) |
| 3 | Ni leçon ouverte, ni réussite | Première visite : première leçon publiée du premier parcours qui en contient une (Introduction à Linux au lancement) |
| 4 | Dernière leçon ouverte publiée, non terminée | Cette leçon |
| 5 | Dernière leçon ouverte publiée, terminée ; son parcours ne l'est pas | La première non terminée placée après elle ; sinon, la première non terminée du parcours |
| 6 | Dernière leçon ouverte retirée ; son parcours n'est pas terminé | La première non terminée de ce parcours |
| 7 | Dernière leçon inconnue, par exemple après un import, et un parcours en cours | La première non terminée du premier parcours en cours |
| 8 | Tous les autres cas | La première non terminée du prochain parcours qui en contient une, dans l'ordre du catalogue, en revenant au premier après le dernier. Sans parcours de départ connu, chercher depuis le premier |

Pour ce choix et pour les liens des parcours, une leçon dont toutes les étapes sont
enregistrées est traitée comme terminée, même si « leçon terminée » n'a pas pu l'être. Elle
n'entre dans les totaux qu'une fois enregistrée. S'il n'en reste aucune autre : « Il ne reste
rien à faire. Votre dernière leçon n'est pas encore enregistrée sur cet appareil. », avec
« Réessayer ». S'il reste un projet, la première phrase devient « Il reste un projet : … ».

**Où mène le bouton.** L'élève n'est jamais envoyé au quiz d'une leçon qu'il n'a pas lue.

| Ce qui est acquis dans la leçon proposée | Bouton |
| --- | --- |
| L'exercice vérifié, pas le quiz | « Aller au quiz » |
| Le quiz, pas l'exercice vérifié | « Aller à l'exercice » |
| Rien, et c'est la dernière leçon ouverte | « Reprendre la leçon », au début de celle-ci |
| Rien, dans les autres cas | « Commencer la leçon » |

Si rien n'est acquis, une phrase dit ce qui est demandé : « Pour terminer la leçon :
l'exercice et le quiz. », ou « Pour terminer la leçon : le quiz. »

Une leçon à exercice de lecture suit donc les deux dernières lignes, même si seul son quiz
compte. L'exercice et le quiz repartent toujours de leur état de départ : la page ne promet
pas de retrouver un travail en cours.

**Changer de parcours.** Chaque parcours non terminé a aussi son lien, « Commencer » ou
« Continuer », vers sa première leçon non terminée. Avoir ouvert par curiosité une leçon
lointaine ne fait donc pas perdre le fil des autres.

**Projets.** Chaque projet a une ligne sous son parcours, une fois ce parcours commencé ou une étape
réussie : « En cours, 2 étapes sur 4 · Continuer le projet : Découvrir un système ». Il n'est pas
compté parmi les leçons. États, liens et cas particuliers :
[PROJ-001-F03](PROJ-001-regles-communes.md) (DEC-026).

## Ce que montre la page

Le cahier (§3.1) liste onze informations et demande une page sans surcharge.

| Information du cahier | Au MVP | Règle |
| --- | --- | --- |
| Dernier cours consulté, prochain objectif | Oui | Réunis dans « Reprendre ». |
| Progression globale | Oui | Leçons terminées sur leçons publiées. |
| Modules commencés, modules terminés | Oui | État de chaque parcours et, s'il en a plusieurs, de chaque module. |
| Points XP | Oui | Total fourni par [GAME-001-F02](GAME-001-attribution.md). |
| Badges obtenus | Oui | Nom et condition actuelle, fournis par [GAME-001-F03](GAME-001-badges.md). Un badge gardé est affiché même sans réussite enregistrée ; un badge absent du catalogue est signalé (DEC-024). |
| Niveau de l'apprenant | Plus tard | `GAME-002-F01`. |
| Défis disponibles | Plus tard | `GAME-002-F02`. |
| Recommandations de révision | Plus tard | `USER-002-F02`. |
| Temps d'apprentissage | Non mesuré | Une page ouverte n'est pas du temps passé à apprendre. |

Une information absente du MVP n'est pas affichée : ni case vide, ni « bientôt ».

**Première visite.** Une phrase d'accueil, « Apprenez le Linux® embarqué pas à pas, sans compte ni
matériel. » (DEC-057), affichée seulement à cette visite (DEC-058), « Commencer la leçon », les parcours et « J'ai
une sauvegarde à importer » (`F03`). Une étape de projet réussie suffit pour en sortir (DEC-026).
Après une étape seule, l'accueil n'affiche ni « 0 point », ni « 0 leçon terminée ». Le total, les
points et les badges n'apparaissent qu'après une première réussite, sauf un badge gardé (DEC-024).
Si le navigateur a effacé ses données, le site ne peut pas le savoir : le lien « J'ai une sauvegarde
à importer » sert aussi à cela.

Le lien « Comment gagner des points ? » ([GAME-001-F01](GAME-001-bareme.md), DEC-022) est à côté
du total. Sans total, il suit les parcours, avant « Sauvegarde ». Si la progression
ne peut pas être lue (illisible, inaccessible ou d'une version plus récente), il suit le message
et ses actions.

## Règles

- **Compter juste.** Seules les réussites enregistrées comptent. Le site applique d'abord
  les règles de [EDU-002-F05](EDU-002-reussite.md) (leçons à terminer après un import ou un
  nouveau catalogue), puis affiche la page.
- **État d'un parcours ou d'un module.** « Terminé » : toutes ses leçons publiées sont
  terminées. « En cours » : au moins un quiz, un exercice ou une leçon y est réussi. « À
  commencer » : aucune réussite. Le nombre de leçons est toujours écrit. Sans leçon
  publiée, il n'est pas affiché.
- **Catalogue enrichi.** Si une leçon s'ajoute à un module terminé, il redevient « en
  cours, 6 sur 7 ». Leçons terminées, points et badges restent acquis.
- **Leçon ou projet retiré.** La leçon ne compte plus dans le nombre de leçons ; ses points et ses
  badges restent acquis. Sa réussite est lisible, sans lien, sous « Autres réussites ». Le
  catalogue garde donc le titre et le parcours des leçons retirées. Un projet terminé suit la même
  règle. Si le catalogue en cache
  ne la connaît pas encore : « Leçon absente de ce catalogue ».
- **Sans pression.** Pas de reproche ni de décompte des jours d'absence.
- **Sans compte.** Rien n'est demandé ni envoyé : ni nom, ni adresse. La page rappelle que
  la progression est liée à ce navigateur, avec un lien vers la sauvegarde (`F03`).
- **Jamais un passage obligé.** Un lien direct vers une leçon l'ouvre sans passer par cette
  page.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Lecture en cours | Titre de la page présent, « Chargement de votre progression… ». Jamais « 0 leçon » en attendant. |
| Stockage inaccessible | « Votre progression ne peut pas être lue sur cet appareil. », à la place de « Reprendre », avec « Réessayer » et le lien vers les parcours. Ni totaux, ni première visite. |
| Lecture possible, écriture refusée | Les acquis enregistrés restent affichés. « Non enregistré sur cet appareil » remplace la phrase sur l'enregistrement. |
| Données écrites par une version plus récente du site | Message de [F02](USER-001-sauvegarde-locale.md), qui propose de recharger la page (DEC-018). Rien n'est écrit. |
| Données illisibles | Même message que pour un stockage inaccessible. Rien n'est écrit à leur place, pas même la dernière leçon ouverte. Une nouvelle réussite porte « Non enregistré sur cet appareil ». |
| Hors connexion, catalogue en cache | La page fonctionne. Une leçon absente du cache porte la mention « Connexion nécessaire ». Si c'est la leçon à reprendre, elle reste proposée avec cette mention et le lien vers les parcours. |
| Hors connexion, sans catalogue | « Une connexion est nécessaire pour afficher les parcours. » Les acquis sont intacts. |
| Progression modifiée dans un autre onglet | La page se met à jour quand on y revient. |
| Progression effacée dans un autre onglet | La page revient à la première visite et ne réécrit rien. |

### Clavier, lecteur d'écran et petit écran

- **Titres.** Niveau 1 : « Votre apprentissage » (DEC-057). Niveau 2, dans l'ordre
  de lecture : « Commencer » puis « Les parcours » à la première visite, « Reprendre » ensuite, même si la leçon
  proposée est nouvelle ; « Votre progression » ; « Points et badges » ; « Sauvegarde ». L'ordre est le même à
  360 px. Le bouton de reprise est la première action du contenu ;
  sur téléphone, la navigation est lue à la fin de la page (DEC-057).
- **Liens.** Le nom du parcours est visible dans son lien. Un bouton au texte court est lu
  avec sa cible : « Aller au quiz : Créer une arborescence ».
- **États.** « Terminé », « En cours » et « À commencer » sont écrits. Pas de barre de progression au lancement : le texte suffit (DEC-058).
- **Arrivée.** Le focus se place, une fois le contenu affiché, sur un titre qui nomme la
  leçon : « Quiz : Créer une arborescence », « Exercice : … », ou le titre de la leçon.
  Le titre de l'onglet du navigateur la nomme aussi. La mention « Connexion nécessaire »
  précède le bouton et est lue avec lui.
- **Chargement.** Si l'attente se prolonge, « Chargement » est annoncé une fois, puis
  « Progression chargée » ou l'erreur. Le focus ne bouge pas. Après « Réessayer », si la
  lecture réussit, il va au titre « Reprendre » ou « Commencer » ; sinon, il reste sur le
  bouton et l'erreur est annoncée de nouveau, une fois.
- **Mise à jour au retour sur l'onglet.** Si quelque chose a changé, « Progression mise à
  jour » est affiché et annoncé une fois. Le focus reste en place si son lien existe encore
  avec la même cible ; sinon, il va au titre de sa section, lu avec son nouveau contenu, ou
  à « Votre apprentissage » si la section a disparu.
- À 360 px, un nom long passe à la ligne, et chaque lien reste sous le parcours concerné.

## Recette future

`USER-001` → `USER-001-F01` → `USER-001-US01`. Critère de la WBS : le rechargement conserve
la progression. Aucun de ces cas n'est encore développé ni exécuté. « Leçon 1 » désigne ici
la position dans le parcours.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| USER-001-T01 : choisir la leçon à reprendre | TEST-USER-001-01 | État de l'exemple, navigateur fermé puis rouvert → ouvrir le site → contenu de l'exemple ; « Aller au quiz » ouvre le quiz de « Créer une arborescence », réponses vides. |
| USER-001-T01 | TEST-USER-001-02 | Aucune donnée → ouvrir le site → « Commencer la leçon », titre « Les parcours » et phrase d'accueil avec « Linux® », sans formulaire, total, point ni badge. L'ouvrir, revenir → « Reprendre la leçon », parcours toujours « à commencer ». |
| USER-001-T01 | TEST-USER-001-03 | Parcours Introduction, leçons 1, 2 et 4 terminées, dernière ouverte : la 4 → leçon 5 proposée. Ouvrir et terminer 5, puis 6 → leçon 3. La terminer → première leçon de Commandes Linux. Autre état : dernier parcours terminé, une leçon du premier non terminée → celle-ci. |
| USER-001-T01 | TEST-USER-001-04 | Leçon de Device Tree ouverte par un lien partagé, « Commandes Linux » en cours → tableau de bord → reprise sur la leçon partagée ; « Continuer Commandes Linux » mène à la première non terminée de ce parcours. |
| USER-001-T01 | TEST-USER-001-05 | Toutes les leçons terminées → message de fin, pas de bouton de reprise. Dernière leçon ouverte, non terminée, puis retirée du catalogue → première non terminée du même parcours, sans lien mort. Même cas, reste du parcours terminé → parcours suivant. |
| USER-001-T01 | TEST-USER-001-12 | Navigateur neuf, sauvegarde importée : trois premières leçons de Commandes Linux terminées, dernière leçon ouverte inconnue → tableau de bord → quatrième leçon proposée, « Commencer la leçon », pas de première visite. Même import avec seulement Introduction à Linux terminé → première leçon de Commandes Linux. |
| USER-001-T01 | TEST-USER-001-13 | Leçon 1 du parcours Introduction terminée ; la leçon 2 a un exercice de lecture → bouton de reprise → leçon 2 ouverte à son titre, pas au quiz. Revenir → « Reprendre la leçon », toujours au début. |
| USER-001-T01 | TEST-USER-001-55 | Ouvrir la leçon 10, puis la leçon 8, puis Retour → « Reprendre » reste à 8, que le navigateur ait gardé la page 10 ou non. Recharger la page 10 → « Reprendre » passe à 10. Autre essai : Retour, puis Suivant → « Reprendre » reste à 8. |
| USER-001-T02 : présenter la progression | TEST-USER-001-06 | Module terminé et badge acquis → publier une leçon de plus dans ce module → « en cours, 6 sur 7 », badge et points inchangés. Dans un autre module, réussir seulement un exercice → « en cours », 0 leçon terminée. |
| USER-001-T02 | TEST-USER-001-07 | Leçon terminée puis retirée du catalogue → nombre de leçons sans elle, points inchangés, son titre sous « Autres réussites », sans lien. |
| USER-001-T02 | TEST-USER-001-08 | Exercice réussi mais non enregistré → ouvrir le tableau de bord dans un autre onglet → il n'est pas compté. |
| USER-001-T03 : distinguer vide, attente et erreur | TEST-USER-001-09 | Lecture ralentie, puis stockage refusé → « Chargement », puis « ne peut pas être lue », jamais « 0 leçon » ni première visite ; le catalogue s'ouvre. « Réessayer », toujours refusé → focus sur le bouton, erreur annoncée une fois. Stockage rétabli, réessayer → focus sur le titre de reprise. Aucune leçon publiée → « Aucun parcours publié », sans bouton. |
| USER-001-T03 | TEST-USER-001-10 | Réseau coupé, catalogue en cache, leçon à reprendre absente du cache → proposée avec « Connexion nécessaire ». Sans catalogue en cache → message de connexion, acquis intacts au retour du réseau. |
| USER-001-T03 | TEST-USER-001-14 | Quiz enregistré, exercice vérifié non réussi ; un nouveau catalogue en fait une lecture, écriture de « leçon terminée » refusée → tableau de bord → « Non enregistré sur cet appareil », leçon ni comptée ni proposée ; la suivante non terminée l'est. Écriture rétablie, recharger → leçon comptée une fois. |
| USER-001-T03 | TEST-USER-001-15 | Données illisibles → ouvrir le tableau de bord, puis une leçon, réussir un quiz → « Non enregistré sur cet appareil » ; données d'origine identiques. |
| USER-001-T03 | TEST-USER-001-16 | Deux onglets → effacer la progression dans l'un, revenir dans l'autre, focus sur un lien de parcours → première visite, « Progression mise à jour » annoncé une fois, focus sur un titre présent ; recharger → toujours vide. |
| USER-001-T04 : utiliser la page sans la vue ni la souris | TEST-USER-001-11 | Clavier et lecteur d'écran à 360 px, chargement ralenti → « Chargement », puis « Progression chargée », une fois chacun ; titres dans l'ordre ; première action du contenu : « Aller au quiz : Créer une arborescence » ; navigation lue à la fin de la page ; totaux lus une seule fois, page non élargie. L'activer → focus sur le titre du quiz, qui nomme la leçon. Focus sur ce même bouton, terminer la leçon dans un autre onglet, revenir → mise à jour annoncée une fois, focus sur « Reprendre ». Refaire avec le focus sur un lien inchangé → il y reste. |

## Décisions et hypothèses

**Déjà fixé :** ce qui termine une leçon et rapporte des points (DEC-009) ; prérequis qui
conseillent sans bloquer (DEC-007) ; mode invité, sans compte (audit, `USER-001`). Les
règles de EDU-002-F05, dont ce lot dépend, sont acceptées (DEC-015).

**Décidé ensuite (DEC-017) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Reprendre la dernière leçon ouverte, avec un lien par parcours | L'élève retrouve ce qu'il faisait, et peut revenir à un autre parcours. | Reprendre la dernière leçon où une réussite a eu lieu. |
| Mener à l'étape restante seulement si l'autre est réussie, sans retenir l'endroit de la page | Simple, et ne fait jamais sauter la lecture. | Retenir la position de lecture. |
| Reporter niveau, défis et révisions, **pourtant listés au §3.1** | L'audit les classe en « Should ». Le lancement n'exige ni premier niveau ni défi guidé. | Les avancer dans le MVP. |
| Ne pas mesurer le temps d'apprentissage, **pourtant listé au §3.1** | La mesure serait trompeuse et demanderait de suivre l'activité. | Afficher la durée indicative des leçons terminées. |
| Compter en leçons ; afficher les projets à part, une fois `PROJ-001` spécifié (fait, DEC-026) | Leurs étapes et leur réussite n'étaient pas encore définies. | Leur réserver une place dès maintenant. |
| Pas de page détaillée de progression (§3.5) au MVP | La page d'accueil suffit pour reprendre. Elle est rattachée à `USER-002-F03`, après le lancement. | L'ajouter à `USER-001`. |
| Première visite sans totaux ni badges, sauf un badge gardé (DEC-024) | Rien à montrer, donc rien qui ressemble à un échec. | Afficher « 0 sur 32 ». |
| « En cours » seulement après une réussite ; un module terminé peut le redevenir | Les états se déduisent des acquis ; rien d'autre à enregistrer. | Compter aussi les leçons ouvertes ; garder « Terminé ». |

**Revue spécialisée.** `ela-ux-navigation` a relevé un point bloquant : la reprise menait au
quiz de leçons jamais lues. `ela-progression-locale` a fait traiter l'écriture refusée, les
données illisibles et l'effacement ; `ela-accessibilite`, les titres, les annonces et le
focus ; `ela-exigences`, les cas et les écarts au cahier. Ces avis ne valent pas validation
humaine.

**Passation.**

- **`USER-001-F02` :** enregistrer réussites, résultats de quiz, badges et version du format ;
  à part, la dernière leçon ouverte avec son parcours, pour qu'elle ne rende jamais les acquis
  illisibles. Traiter les écritures de deux onglets, l'effacement, une mise à jour du format
  interrompue et un format plus récent que le site. Proposer une issue quand les données sont
  illisibles, sans jamais les effacer sans demande explicite.
- **`USER-001-F03` :** dire si la dernière leçon ouverte est exportée. Proposition : garder
  celle de l'appareil si elle existe, sinon prendre celle du fichier. Dire si un import est possible
  quand les données de l'appareil sont illisibles. Refuser en entier un import invalide ou en
  conflit, et annoncer les leçons devenues terminées (EDU-002-F05).
- **`EDU-001` :** garder dans le catalogue le titre et le parcours des leçons retirées.

**Suite :** [USER-001-F02](USER-001-sauvegarde-locale.md), sauvegarde locale versionnée.
