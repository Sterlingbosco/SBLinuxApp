# CORE-001-F04 — Recevoir une mise à jour sans perdre ses acquis

**Règles acceptées, non développées · MVP · Must.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §9.5](../Cahier_de_charge.md) ·
[Décisions](../00_PROJECT_AUDIT.md) · [Adresses](CORE-001-adresses.md) ·
[Cache](CORE-001-cache.md).

**CORE-001-US04.** En tant qu'apprenant qui retrouve une correction du site, je veux
choisir quand recharger ma page et comprendre quoi faire si la nouvelle version ne
s'ouvre pas, sans devoir supprimer ma progression.

**Objectif pédagogique.** Ne pas interrompre une manipulation ni changer ses critères
en cours d'essai. Distinguer les acquis enregistrés du travail temporaire.

**Entrée.** Une version du site est utilisable ; une nouvelle publication est détectée,
ou son ouverture échoue. Aucun compte. La connexion, le cache et le stockage de progression
peuvent être indisponibles indépendamment.

**Périmètre.** Préparation et activation d'une version, pages anciennes encore ouvertes,
échec d'ouverture et retrait des fichiers devenus inutiles. Le format et la conversion
des acquis restent ceux de [USER-001-F02](USER-001-sauvegarde-locale.md).
Le socle et les unités sont ceux de F03 (DEC-032). Le service worker sera écrit pour le projet (DEC-059).
Aucun code n'existe ; le domaine reste ouvert.

## Exemple : finir le quiz avant de changer de version

1. L'élève répond au quiz en version 1. Une version 2 est publiée.
2. Le site prépare la nouvelle version sans remplacer les questions, critères ou corrigés
   de l'essai affiché. L'élève peut terminer et enregistrer son résultat en version 1.
3. Une fois la préparation vérifiée : « Une nouvelle version du site est prête. Vous
   pouvez continuer ici ou la charger maintenant. », avec « Ouvrir la nouvelle version ».
4. L'élève ouvre la confirmation, lit l'avertissement, puis choisit de rester ou de recharger.
   Aucune page n'est rechargée à sa place.
5. Après confirmation, la même adresse s'ouvre avec la nouvelle version. Les acquis
   enregistrés restent présents. Le quiz repart au début, selon EDU-002.

Une publication n'est pas une activation réussie ; l'installation d'un service worker
par le navigateur ne prouve pas non plus que tous les cours nécessaires sont prêts.

## Trois états à ne pas confondre

| Terme | Rôle |
| --- | --- |
| Version de la page | Texte et code déjà chargés, avec la version des exercices et quiz de cette page. Ils ne sont pas remplacés sous les yeux de l'élève. |
| Version active | Référence commune pour les nouvelles ouvertures, le catalogue, les renvois et les retraits connus. Une recherche ouverte peut conserver sa liste, pas un droit d'ouvrir un contenu retiré. |
| Version candidate | Nouvelle version en préparation, qui ne remplace pas encore l'active. Elle peut échouer sans invalider ce qui fonctionne. |

Ces états décrivent un résultat observable, pas trois nouveaux stockages à créer.
Le format des acquis est une autre version : une page ancienne peut encore le comprendre,
et une page récente peut rencontrer des données qu'elle ne sait pas lire.

## Préparer sans retirer les cours déjà gardés

La recherche d'une mise à jour peut accompagner une ouverture en ligne ; pas de service
externe ni de compte. Aucune vérification périodique permanente n'est exigée. Une coupure
ou l'absence de nouvelle version ne devient pas une erreur de cours.

**Conditions pour annoncer « prête » :**

- Le socle candidat est complet et cohérent : catalogue, recherche, glossaire, fiches,
  navigation et accès d'accueil nécessaires, dans la même version. Il inclut les fichiers
  de l'écran d'échec de démarrage, utilisables sans le composant principal qui peut échouer.
- Pour chaque leçon ou projet déjà déclaré disponible hors connexion et toujours publié,
  la version attendue par le catalogue candidat est aussi complète. Une unité inchangée
  peut réutiliser des fichiers explicitement compatibles ; un projet reste entier.
- Un contenu retiré a son explication, sans exiger de télécharger de nouveau son texte.
  Les autres leçons et projets, jamais gardés, ne sont pas téléchargés pour cette mise à jour.
- Les données relues et les fichiers nécessaires sont effectivement disponibles : ni une
  réponse d'erreur, ni une préparation incomplète, ni un ancien indicateur ne suffisent.

Ainsi, accepter une correction ne transforme pas sans prévenir un cours gardé et toujours
publié en cours nécessitant une connexion. Cette politique demande parfois davantage de
place : en cas de refus, l'ancienne version reste utilisable et la préparation attend.

Le numéro de `format` de `version.json` et de la liste est lu en premier. Inconnu, le fichier est traité comme invalide : la
version n'est ni préparée ni activée (DEC-064).

Juste avant la bascule, revérifier les conditions et les unités devenues complètes entre-temps
dans un autre onglet. Si elles ne sont plus réunies, ne pas activer ni recharger : expliquer
que la préparation doit être terminée. Une candidate dépassée ne réactive pas une ancienne
version à la place d'une plus récente déjà active.

L'annonce de préparation n'interdit pas de lire ou de réussir l'exercice courant. Le réessai
de préparation ne recharge pas la page ; il ne réessaie pas à sa place un enregistrement
de progression refusé.

## Choisir le rechargement

L'information est non modale, placée au début du contenu, accessible depuis la page sans recouvrir le terminal ou les
commandes. L'apparition d'une version prête ne déplace ni le focus ni le passage lu.

Sur « Ouvrir la nouvelle version », confirmation selon les règles communes de focus :

> **Ouvrir la nouvelle version ?**
>
> Cette page sera rechargée à la même adresse. Le travail en cours et les réussites non
> enregistrées de cette page seront perdus. Les réussites déjà enregistrées sont conservées.
>
> Vous pouvez rester ici pour terminer votre essai et réessayer d'enregistrer avant de
> recharger. Les autres pages ouvertes ne seront pas rechargées. Si le format de progression
> change, elles pourront devoir être rechargées pour enregistrer à nouveau.
>
> [ Rester ici ] [ Recharger la page ]

« Rester ici », Échap et Retour ferment la confirmation, gardent le travail et ramènent
le focus sur son déclencheur. La seule ouverture de la confirmation ne change pas la
version active. Le consentement ne concerne que le rechargement de cette page, pas les autres.

Après confirmation et dernière vérification, activer la référence cohérente et recharger la
même adresse, au passage connu si elle en contient un. L'origine de consultation propre à
l'onglet reste celle de F01 : une leçon relue depuis recherche, glossaire ou projet ne change
pas soudain « Reprendre ». Si le contenu est retiré, l'explication de F01 remplace la page.
Si un autre onglet a déjà activé une version plus récente, ouvrir l'active sans rétrogradation.

**Autres ouvertures.** Une nouvelle page suit la version active. Quand il n'y a plus de page
ancienne à préserver, un prochain démarrage peut utiliser une version prête sans afficher
une confirmation pour un essai qui n'existe plus. Cela n'autorise jamais un rechargement
imposé d'une page encore ouverte. Les événements de fermeture ne suffisent pas à prouver
que toutes les pages sont terminées.

**Avec du réseau, avant l'activation.** Une page non gardée s'ouvre dans sa version publiée, entière,
sans fichier d'une autre version. Une adresse inconnue du catalogue actif est demandée au site publié
avant toute explication. Un retrait publié est expliqué si le site répond, même si le catalogue actif
l'ignore. Rien de cela n'active la candidate ni ne déclare l'unité « Disponible sans connexion ».

Le site ne promet pas de protéger un essai si l'utilisateur ferme le navigateur, recharge
avec ses commandes natives ou si le système arrête l'application. F01 et EDU-002 s'appliquent ;
pas de brouillon automatique ajouté par ce lot.

## Pages anciennes, nouvelles données

| Situation | Règle |
| --- | --- |
| Quiz, exercice ou étape déjà commencé | Fin et évaluation selon la version affichée, sans injecter un nouveau critère, corrigé ou fichier dans l'essai. |
| Nouveau projet ouvert | Production reconstruite avec le catalogue de cette ouverture, pas avec une archive de la version autrefois réussie. Une étape déjà affichée n'est pas réécrite pendant son essai. |
| Autre page ancienne encore ouverte | Ni rechargement, ni effacement de réponses, ni annonce de réussite automatique parce qu'une nouvelle version a été activée ailleurs. |
| Ancienne recherche, lien vers un contenu désormais retiré | Au clic, catalogue actif : explication du retrait, même si le texte ancien est encore gardé. Un essai déjà affiché n'est pas interrompu par une nouvelle ouverture dans un autre onglet. |
| Même format de progression compris par les deux pages | Lire les données actuelles avant chaque écriture, ajouter sans remplacer, mêmes règles de départage et d'effacement. L'âge de l'onglet seul ne le bloque pas. |
| Nouvelle page qui doit convertir les acquis | Copie, contrôle et remplacement selon USER-001-F02. Activation du site et conversion ne sont pas une opération qui efface ou restaure un ancien état de progression. |
| Ancienne page découvrant un format trop récent | Messages et blocages exacts de USER-001-F02, distincts à l'ouverture et lors d'une écriture. Pas d'écriture, d'effacement, de faux zéro ni de « Réessayer » condamné à échouer ; jamais de rechargement automatique. |
| Conversion déjà faite par un autre onglet compatible | La réussite en attente s'ajoute aux données actuelles avec le même identifiant de tentative, sans seconde conversion ni faux rechargement demandé. |
| Effacement de progression pendant la préparation | Respecter l'effacement. Ne pas restaurer les acquis ou résultats en attente depuis une ancienne copie ou un cache. |

**Nouveau catalogue, acquis existants.** À son activation, appliquer EDU-002-F05 et
PROJ-001-F03 : terminer une seule fois ce qui remplit désormais les conditions, puis déduire
progression et récompenses avant de présenter le tableau de bord. Inutile de rouvrir chaque
leçon. Une écriture refusée reste « Non enregistré sur cet appareil », sans points acquis
inventés. La présence d'une mise à jour ne suspend pas les protections USER-001.

**Ancien fichier demandé plus tard.** Tant qu'une page l'utilise, servir sa version si elle
est encore disponible. Si elle a disparu, garder le travail présent et expliquer le
chargement impossible, avec un réessai ciblé. Ne jamais substituer silencieusement un
fichier incompatible pour faire fonctionner un ancien exercice. Une image manquante peut
laisser son alternative lisible ; un critère indispensable absent ne peut donner une réussite.
Un rechargement proposé suit toujours l'avertissement de perte du travail temporaire.

## Échec et récupération

| État initial | Texte ou issue |
| --- | --- |
| Préparation interrompue, fichier invalide ou stockage refusé | « La nouvelle version n'a pas pu être préparée. Vous pouvez continuer ici. », avec « Réessayer la mise à jour ». Active et travail inchangés. |
| Candidate annoncée prête, devenue incomplète avant confirmation | Ne pas recharger. Revenir à une préparation réessayable ; ne pas déclarer la bascule réussie. |
| Activation refusée avant le rechargement | « La mise à jour n'a pas pu être appliquée. Vous pouvez rester ici et réessayer. » Pas de remise au départ de l'essai. |
| Nouvelle version activée mais page qui ne démarre pas après rechargement | Si le site peut encore répondre : « Le site n'a pas pu démarrer après la mise à jour. Réessayez sans effacer les données du site. », avec « Réessayer l'ouverture ». Pas de boucle automatique. |
| Plus aucun fichier permettant au site de répondre | Erreur du navigateur, notamment sans réseau. Ne pas promettre un écran de secours qu'il ne peut pas fournir. |
| Ancienne page et données saines d'un format plus récent | Suivre USER-001 : rechargement conseillé, reconnexion si nécessaire, pas de proposition de suppression ou de réparation des données. Avec du réseau, ce rechargement ouvre la version publiée, pas celle du cache, même si la candidate n'est pas prête. Sans réseau, les cours gardés restent lisibles ; les acquis, intacts, attendent la reconnexion. |

Le message de démarrage, s'il peut être fourni, ne doit pas dépendre uniquement du composant
qui vient d'échouer. Il reste à l'adresse demandée, lisible et actionnable sans page blanche.
Un réessai porte sur cette ouverture, pas sur la suppression du cache ou de la progression.
Un échec de conversion n'est pas présenté comme un échec d'installation à résoudre en
désinstallant l'application.

**Réparation publiée (DEC-045).** Avec du réseau, « Réessayer l'ouverture » ouvre la version réparée si elle est
en ligne, sans attendre une préparation ni effacer les acquis ou les cours gardés. Ces cours sont préparés ensuite
dans la version réparée. La version en panne est notée **à éviter** (DEC-060) : dans tous les onglets, chaque
ouverture va d'abord sur le réseau, jusqu'à ce qu'une version plus récente soit active. Rien n'est effacé. La même règle vaut pour « Recharger la page » après
un format plus récent : c'est la seule exception à « Une nouvelle page suit la version active ». Essais :
`TEST-CORE-001-47` et `TEST-OSS-001-43`, dans la fiche [versions et livraison](OSS-001-versions-livraison.md).

**Service worker réparé (DEC-060).** Il prend la place de l'ancien sans attendre la fermeture des onglets. Il ne
change pas la version active : aucune page ouverte ne change sans accord.

**Pas de retour automatique à une ancienne version après activation.** Un autre onglet
a peut-être déjà converti les données ; remettre l'ancien code ou une ancienne copie des
acquis pourrait les rendre illisibles ou perdre des réussites. Le repli avant activation
consiste à continuer la version actuelle. Après activation, réessayer la version active ou
attendre une publication corrigée, sans effacement. Le retour à une ancienne publication
par le mainteneur exige une compatibilité vérifiée avec les formats déjà écrits ; ce n'est
pas une commande de rétrogradation offerte à l'élève.

## Retirer seulement ce qui n'est plus utilisé

Ne retirer une ancienne ressource que si elle n'est plus nécessaire à la version active,
à son écran d'échec de démarrage, aux unités encore annoncées disponibles ni à une page
ancienne conservée. Les fichiers de secours actifs restent donc gardés lors du nettoyage
des versions précédentes. Si cet usage ne
peut pas être établi, conserver la ressource : ni délai arbitraire ni simple absence d'un
message de l'onglet ne prouvent sa fermeture. Manquer de place peut donc retarder la mise à
jour ; ce n'est pas une raison pour fermer l'onglet ou supprimer ses données.

**La version précédente (DEC-060),** c'est-à-dire la dernière qui a été active, est gardée tant que la place suffit.
Elle est retirée seulement si la place manque et qu'aucune page ne l'utilise.

Le nettoyage porte seulement sur les fichiers et versions propres à ce déploiement, selon
F01 et F03. Il ne touche ni les autres projets de même origine, ni préférences, acquis,
exports ou fichiers importés. Une erreur de nettoyage ne restaure pas une ancienne version
de progression. Le navigateur peut malgré tout évincer ses stockages : la séparation du
cache n'est pas une garantie de conservation des acquis ; le conseil d'export demeure.

## Clavier, lecteur d'écran et petit écran

- Préparation et issue sont annoncées une fois, sans lecture par fichier ni focus déplacé.
  La lecture et le terminal restent utilisables pendant l'attente.
- La confirmation nomme son titre et son avertissement. Focus initial sur « Rester ici » ;
  Tab reste dans la confirmation, Échap ou Retour la ferme ; le reste de la page n'est pas
  activable derrière. Réutiliser les règles de confirmation existantes, sans nouveau composant imposé.
- Échec de préparation sur réessai : focus sur « Réessayer la mise à jour », message annoncé
  une fois. Si ce bouton disparaît à la réussite alors qu'il a le focus, le placer sur
  « Ouvrir la nouvelle version ». Sinon, ne pas interrompre la lecture.
- Activation refusée après confirmation : la fermer, revenir à son déclencheur encore
  présent, annoncer l'erreur une fois. Rechargement réussi ou écran d'échec d'ouverture :
  focus sur le titre de page ou passage selon F01, jamais sur un ancien contrôle disparu.
- À 360 px en taille « Très grande », texte et boutons passent à la ligne sans masquer le
  contenu. Pas de geste, survol ou couleur comme seule explication.

## Recette future

`CORE-001` → `CORE-001-F04` → `CORE-001-US04`. Critère WBS : une mise à jour ne supprime
pas les acquis et une leçon gardée peut se rouvrir hors connexion. Les essais commencent
avec des acquis explicitement enregistrés dans le contexte testé, pas supposés transférés.
**Aucun cas ci-dessous n'est développé ni exécuté sur le produit.** Noter versions du site
et du format des données, appareil, navigateur, onglets, unités gardées et coupures injectées.
Reprendre la matrice F02 et les cas F03 concernés.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| CORE-001-T14 : préparer une nouvelle version | TEST-CORE-001-36 | Version 1, socle et deux unités gardées, autres cours jamais ouverts → détecter à l'ouverture une version 2 qui change une unité → « prête » seulement avec socle 2, écran d'échec indépendant et unités toujours publiées complètes, aucune autre leçon téléchargée. Fichier de secours manquant : pas d'état prêt. Unité retirée : explication suffisante, sans nouveau téléchargement de son texte. |
| CORE-001-T14 | TEST-CORE-001-37 | Quiz commencé et réussite non enregistrée dans la page 1 → interrompre chaque partie de la préparation 2, puis refuser l'écriture du cache → version 1 utilisable, réponses et résultat en attente conservés, réessai de mise à jour distinct de l'enregistrement. Reprendre TEST-CORE-001-24. |
| CORE-001-T14 | TEST-CORE-001-55 | Version 1 active, socle et une leçon gardés, un acquis enregistré → publier une version 2 dont le `version.json` a un format inconnu ; autre essai, `version.json` connu et liste au format inconnu → ouvrir en ligne → rien n'est préparé ni activé, issue d'un fichier invalide, la version 1 reste lisible sans réseau, acquis inchangé. |
| CORE-001-T15 : choisir l'activation | TEST-CORE-001-38 | Version 2 prête, terminal avec deux commandes → ouvrir la confirmation, puis « Rester ici », Échap et Retour dans trois essais → même travail, adresse et version active ; focus revenu, pas de rechargement. |
| CORE-001-T15 | TEST-CORE-001-39 | Page avec travail et réussite non enregistrée, acquis déjà gardés → confirmation affiche les deux types de perte/conservation ; confirmer → nouvelle version à la même adresse et au passage connu, essai au début, acquis gardés. Leçon ouverte depuis un projet ou une recherche → « Reprendre » inchangé après rechargement. |
| CORE-001-T16 : conserver les essais en cours | TEST-CORE-001-40 | Deux onglets au même format de données ; quiz, exercice puis étape commencés en version 1 dans A → activer 2 dans B → A non rechargé, critères et notation 1, résultat identifié en version 1. Nouvelle ouverture : version 2 ; production du projet reconstruite avec cette version, pas la version de l'acquis ancien. |
| CORE-001-T16 | TEST-CORE-001-41 | Page 1 ouverte, ancienne ressource retirée du serveur après publication → la demander : version 1 gardée servie. Retirer aussi ce fichier du cache pour l'essai → chargement impossible expliqué, travail intact ; aucun fichier 2 incompatible substitué et aucune réussite fondée sur un critère absent. |
| CORE-001-T15 | TEST-CORE-001-42 | Ancienne recherche affichée ; activer un catalogue qui retire L et rend une autre leçon terminée → lien ancien vers L : retrait expliqué, texte ancien non ouvert. Tableau de bord ouvert sans relire l'autre leçon : conditions recalculées, acquis et points une seule fois ; écriture refusée : pas de faux gain. |
| CORE-001-T16 | TEST-CORE-001-43 | Page A ancienne, page B convertit les données → A découvre le nouveau format à l'ouverture puis, autre essai, lors d'une écriture → messages USER-001 distincts, aucune écriture, faux zéro ou effacement proposé ; aucun rechargement automatique. Version 1 active en cache, acquis déjà convertis → recharger avec réseau → version publiée, acquis affichés ; sans réseau → message de reconnexion, données identiques. |
| CORE-001-T16 | TEST-CORE-001-44 | Page A compatible avec réussite non enregistrée, conversion d'abord refusée puis faite par B → réessayer dans A → même tentative ajoutée une seule fois, pas de seconde conversion. Refaire avec effacement dans B avant le réessai : A ne réintroduit pas l'ancienne réussite. |
| CORE-001-T15 | TEST-CORE-001-45 | A garde une confirmation pour 2 ; B active 3 → confirmer dans A : pas de retour en 2. Autre essai : un onglet finit de garder une unité 1 pendant la préparation 2 → la dernière vérification exige aussi sa version attendue avant bascule, pas de perte de disponibilité. |
| CORE-001-T18 : nettoyer sans interruption | TEST-CORE-001-46 | Page ancienne encore ouverte ou suspendue, caches témoins d'un autre projet, acquis et préférences → demander le nettoyage → ressources encore nécessaires ou d'usage incertain gardées, aucun délai ne force leur retrait. Navigateur entièrement fermé puis rouvert, aucune ancienne page restaurée : version active et précédente gardées, plus anciennes retirées, témoins et acquis inchangés. Place insuffisante, toutes les pages en version active → version précédente retirée ; une page ne répond pas → la version précédente est gardée (DEC-060). |
| CORE-001-T17 : récupérer après échec | TEST-CORE-001-47 | Nouvelle version activée, anciens fichiers nettoyés selon les règles ; données déjà converties par un autre onglet → provoquer un échec du composant principal au démarrage → fichiers de secours actifs toujours gardés, écran d'échec actionnable, réessai borné à l'ouverture ; aucun retour automatique à l'ancien code ni restauration d'acquis anciens. Autre essai, fichiers de secours supprimés par le navigateur et réseau coupé : erreur du navigateur. Autre essai, version réparée publiée mais préparation refusée faute de place → « Réessayer l'ouverture », suivre trois liens, puis ouvrir une page dans un second onglet → version réparée à chaque fois avec le réseau. Sans réseau → pages gardées proposées, rien d'effacé (DEC-060). |
| CORE-001-T17 | TEST-CORE-001-48 | Candidate annoncée prête, confirmation ouverte → retirer un de ses fichiers nécessaires avant de confirmer → pas d'activation ni de rechargement, préparation expliquée et réessayable, essai initial intact. Activation refusée malgré fichiers présents : même conservation du travail. |
| CORE-001-T17 | TEST-CORE-001-49 | Onglet et application à stockages distincts, chacun avec une réussite créée dans son contexte → mettre l'application à jour, fermer et rouvrir sans réseau → sa version et son seul acquis présents ; aucune mise à jour ou progression supposée transférée depuis l'onglet. |
| CORE-001-T15 | TEST-CORE-001-50 | Clavier, lecteur d'écran, 360 px, « Très grande » → notification, confirmation, annulation, échec puis réessai et rechargement → ordre et focus ci-dessus, aucune interruption imposée à la lecture, aucun contrôle masqué ni annonce répétée. |
| CORE-001-T18 | TEST-CORE-001-51 | Candidate avec socle de versions mélangées ou fichier de secours absent, ressource d'un ancien exercice écrasée ou manquante, démarrage hors chemin du projet → contrôle de publication et scénario d'ancienne page → défaut bloquant identifié avant mise en ligne. Refaire sous `/SBLinuxApp/` et à la racine d'un domaine d'essai, puis sur l'adresse réelle. |
| CORE-001-T15 | TEST-CORE-001-52 | Version 1 active, A et L gardées, B non gardée ; la version 2 en ligne modifie B, ajoute C et retire L ; sa préparation est refusée faute de place → avec réseau : B et C s'ouvrent en version 2, L est expliquée, A reste utilisable. Réseau coupé → A et L s'ouvrent en version 1, B et C demandent une connexion. Acquis inchangés. |
| CORE-001-T17 | TEST-CORE-001-53 | Second onglet ouvert. Cache ou base du hors connexion en erreur, puis trop lents → ouvrir une page avec le réseau → page publiée après une courte attente. Autre essai : service worker qui ne répond plus du tout → noter ce que montre chaque navigateur, sans promettre l'ouverture. Dans tous les cas, publier un service worker réparé, puis rouvrir le site → il prend la place sans fermer les onglets ; aucune page ouverte ne change de version, acquis et leçons gardées inchangés. |
| CORE-001-T17 | TEST-CORE-001-54 | Leçon gardée, base du hors connexion effacée, fichiers encore présents → ouvrir avec le réseau → page publiée, base reconstruite, aucune version devinée ; « Disponible » seulement après vérification. Réseau coupé avant reconstruction → pas de faux « Disponible » ni de versions mélangées ; acquis inchangés. |

## Décisions

**Déjà fixé :** versions des essais (DEC-008 et DEC-011), acquis jamais retirés et calcul
avec le catalogue actif (DEC-015), conversion et concurrence (DEC-018), projets entiers
(DEC-026), catalogue et recherche cohérents et listes figées (DEC-027 et DEC-028), fiches
avec le catalogue (DEC-029), adresses et retraits (DEC-030), installation et contextes distincts
(DEC-031), préparation hors ligne (DEC-032).

**Accepté ensuite (DEC-033) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Préparation en arrière-plan au fil des ouvertures | Ne pas interrompre la formation ni imposer une mise à jour à chaque connexion. | Vérification et préparation entièrement manuelles. |
| Préserver la disponibilité des unités déjà gardées et toujours publiées avant d'annoncer « prête » | Ne pas perdre un cours préparé pour un trajet. | Activer le seul socle et demander de télécharger à nouveau certains cours. |
| Rechargement choisi et confirmé ; nouveau démarrage sans essai à préserver autorisé | Recevoir les corrections sans effacer le travail à l'improviste. | Recharger tous les onglets automatiquement ou garder toujours l'ancienne version. |
| Conserver les anciens fichiers tant que leur usage demeure possible ou incertain | Éviter de casser un ancien exercice lors d'un chargement tardif. | Nettoyage immédiat ou délai fixe, plus économes mais risqués. |
| Réessais ciblés et écran d'échec à l'adresse demandée si le site peut répondre | Récupérer sans effacer ni désinstaller. | Page de maintenance séparée ou consigne de vider les données. |
| Aucun retour automatique à l'ancien code après activation | Protéger les données déjà converties dans un autre onglet. | Repli automatique, exigeant une compatibilité supplémentaire à définir et prouver. |

**Précisé ensuite (DEC-060) :** version en panne évitée sans être effacée ; version précédente gardée tant que la
place suffit ; service worker remplacé sans attendre ; fichier de secours séparé.

## Revue et passation

Quatre relectures en lecture seule ont croisé les mandats `ela-pwa` / `ela-ci-pages`,
`ela-progression-locale` / `ela-securite-plateforme`, `ela-accessibilite` / `ela-exigences`,
ainsi que `ela-exercices` et les règles des projets. Elles ont fait ajouter les fichiers
de secours aux conditions de préparation et de conservation : un nettoyage ne doit pas
faire disparaître l'écran qui explique un échec du composant principal.
Le mainteneur a ensuite accepté les choix ci-dessus (DEC-033). Ni cet accord, ni un avis favorable
d'outil ne valent essai d'une mise à jour réelle.

**Relecture de cohérence du 27 décembre 2026,** avant publication : `ela-pwa`.
Corrigé : ouverture d'une page avant l'activation et
rechargement vers la version publiée ajoutés, avec `TEST-CORE-001-52`.

- **Architecture (DEC-059) :** prouver activation cohérente, versions par page, rétention des
  fichiers et coexistence d'onglets ; distinguer activation du service worker et choix de
  version visible. Ne pas appliquer un exemple de nettoyage global de caches.
- **`USER-001` :** garder les contrôles de format avant chaque écriture dès la première version ;
  ni l'activation ni un échec de démarrage ne doivent restaurer une sauvegarde ancienne.
- **`UI-001-F01` à `F03` :** intégrer information de mise à jour, confirmation et erreurs à la
  navigation commune, avec les parcours clavier et mobile.
- **`OPS-001` :** publication reproductible, ressources nécessaires aux anciennes pages,
  correctif compatible et procédure de retour de publication testée sur les données récentes.

**Suite :** `UI-001-F01`, navigation sur ordinateur et mobile.

## Sources de conception

Documentation consultée le 27 décembre 2026 ; aucune de ces lectures ne teste le produit.

- [web.dev, cycle de vie du service worker](https://web.dev/articles/service-worker-lifecycle) :
  préparation, attente et risques de coexistence de versions ; une activation forcée n'est
  pas une preuve de compatibilité des fichiers.
- [MDN, état d'attente](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/waiting)
  et [détection d'installation](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/updatefound_event) :
  distinguer signal du navigateur et préparation fonctionnelle complète.
- [MDN, limites de beforeunload](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeunload_event) :
  pas de garantie de confirmation lors d'un arrêt sur mobile ; ne pas fonder la conservation
  du travail ou la preuve de fermeture d'un onglet sur cet événement seul.
