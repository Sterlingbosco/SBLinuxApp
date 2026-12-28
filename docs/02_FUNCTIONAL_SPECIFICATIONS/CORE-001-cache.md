# CORE-001-F03 — Retrouver ses cours sans connexion

**Règles acceptées, non développées · MVP · Must.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §9.5](../Cahier_de_charge.md) ·
[Décisions](../00_PROJECT_AUDIT.md) · [Adresses](CORE-001-adresses.md) ·
[Installation](CORE-001-installation.md).

**CORE-001-US03.** En tant qu'apprenant qui prépare un trajet sans réseau, je veux savoir
quels cours je pourrai rouvrir et utiliser, sans croire qu'une page affichée ou une icône
suffit à les garder.

**Objectif pédagogique.** Pouvoir lire, essayer, demander un indice et comprendre une
correction sans réseau, avec les mêmes critères de réussite qu'en ligne.

**Entrée.** Première visite en ligne, ouverture d'une leçon ou d'un projet, puis retour dans
ce navigateur ou cette application. Aucun compte ni installation obligatoire. Le stockage
du cache peut être refusé, incomplet ou supprimé par le navigateur.

**Périmètre.** Contenu gardé, préparation, disponibilité et comportement sans réseau.
Le remplacement d'une version, son activation et sa récupération relèvent de `CORE-001-F04`.
Les invariants de cohérence nécessaires sont rappelés ici, pas un algorithme de mise à jour.
La progression relève de `USER-001`. Aucun cache ni service worker n'est implémenté dans ce lot.
Le service worker sera écrit pour le projet (DEC-059). Le domaine n'est pas choisi.

## Exemple : préparer une leçon pour le train

1. En ligne, l'élève ouvre « Créer une arborescence ». Il peut commencer à lire sans attendre
   la préparation hors ligne.
2. Sous le titre, « Préparation hors connexion… » devient « Disponible sans connexion dans
   ce navigateur ou cette application. » seulement une fois les éléments nécessaires gardés.
3. Il ferme le site, coupe le réseau et le rouvre dans le même contexte. L'accueil et les
   parcours s'affichent ; cette leçon peut s'ouvrir par son lien ou son adresse directe.
4. Terminal simulé, vérification, indices et corrigé fonctionnent. La réussite s'enregistre
   si le stockage de progression l'autorise ; sinon, elle porte « Non enregistré sur cet appareil ».
5. Une leçon non gardée reste visible dans le parcours avec « Connexion nécessaire ».
   Le site ne lui attribue ni échec ni réussite pour cette indisponibilité.

La disponibilité est constatée dans le contexte courant, pas garantie pour toujours :
le navigateur ou l'utilisateur peut supprimer ces données. Une application installée peut
avoir un stockage distinct de l'onglet qui a préparé la leçon (DEC-031).

## Ce qui est gardé ensemble

Les éléments sont des fichiers publics du projet, dans une version identifiée. Le cache ne
garde ni écran personnalisé, ni réponses, commandes, historique du terminal, recherche saisie
ou fichier importé. Les acquis et les préférences restent dans leurs stockages `USER-001`.

| Unité | Contenu nécessaire | Déclenchement retenu |
| --- | --- | --- |
| Socle commun | Accueil et section Sauvegarde ; pages des parcours et plans publiés ; recherche et son index ; glossaire et définitions ; fiches Ressources ; page des points ; aide d'installation ; explications d'indisponibilité, retraits et renvois connus ; fichiers de navigation et d'affichage nécessaires. | Première visite en ligne, même depuis l'adresse d'une leçon. Catalogue, index, glossaire et fiches sont préparés ensemble, dans la même version. |
| Leçon | Page et passages, texte, images et alternatives, quiz et explications, exercice, indices, corrigé, scénario et commandes du terminal simulé si présents, ainsi que les fichiers nécessaires pour les utiliser. | Ouverture de la leçon en ligne, sans attendre un défilement jusqu'au quiz ou au corrigé. Aucune leçon voisine n'est préparée d'office. |
| Projet | Présentation, grille, toutes les étapes, fichiers fournis, indices, corrections et données de production. | Ouverture du projet ou d'une de ses étapes en ligne : le projet entier est préparé, jamais une étape seule (DEC-026). |

Le socle ne contient pas le texte complet de toutes les leçons ou de tous les projets. Les
leçons conseillées par un projet restent des unités séparées : leur lien indique leur
disponibilité. Le projet doit rester compréhensible avec ses propres données et indices.
Les sources et pages externes, GitHub compris, ne sont jamais téléchargées en arrière-plan
ni gardées par ce mécanisme. Leurs liens suivent DEC-029.

Les corrigés font partie des fichiers de cours nécessaires au hors-ligne, mais ne sont pas
ajoutés à l'index de recherche. Leur présence locale ne transforme pas le site en examen
inviolable : les réussites gardent les limites du MVP, sans certification.

**Complet avant d'annoncer.** Une unité n'est déclarée disponible que si tous ses éléments
nécessaires sont présents, lisibles, de la version attendue et utilisables hors connexion.
Le socle doit aussi permettre de revenir depuis l'accueil et d'ouvrir la leçon. La simple
fin d'un téléchargement, un statut réseau ou un drapeau ancien ne suffit pas. Une page
d'erreur renvoyée à la place d'une ressource ne compte pas comme cette ressource.

Une interruption ne rend pas un projet partiellement disponible. Les préparations
incomplètes restent sans état « disponible ». Le site peut retirer ses seuls éléments
temporaires devenus inutiles ; il ne retire pas une unité complète encore utilisable pour
faire de la place. Si une version complète existait, elle n'est pas détruite par cet échec.

**Lecture dégradée.** Un problème de cache ne ferme pas la page déjà lisible. Une définition
absente ne bloque pas une leçon dont le texte reste accessible : les messages du glossaire
s'appliquent. Cela ne justifie pas d'annoncer une préparation complète, ni de proposer après
fermeture une étape isolée d'un projet incomplet.

## Ce que voit l'élève

Sous le titre de la leçon ou du projet, un texte court décrit sa préparation. Une étape
utilise l'état du projet entier. Dans les listes de parcours et de recherche, l'état d'une
leçon ou d'un projet est écrit avec son lien, pas porté par la couleur seule.

| État constaté | Texte et action |
| --- | --- |
| Préparation commencée | « Préparation hors connexion… » Une seule préparation est présentée pour une même unité et version. Pas de pourcentage ni de durée inventés. |
| Unité et accès nécessaires vérifiés | « Disponible sans connexion dans ce navigateur ou cette application. » |
| Non préparé ou vérification impossible | Pas de promesse de disponibilité. Sans réseau : « Connexion nécessaire » avant le lien, selon les lots concernés. |
| Échec de préparation, page encore lisible | « L'enregistrement hors connexion n'a pas abouti. », avec « Réessayer la préparation ». Le travail affiché reste intact. |
| Manque de place connu | « L'espace disponible ne permet pas de garder ce cours hors connexion. », avec le même bouton. Ne pas affirmer que la progression est perdue. |
| Cache supprimé depuis la dernière visite | Ne plus annoncer l'unité disponible. Expliquer la connexion nécessaire ; ne pas remettre la progression à zéro. Si le navigateur a aussi supprimé la progression, appliquer USER-001 sans prétendre connaître la cause. |

Pour le socle, l'état est présenté sur l'accueil, près de l'explication du hors-ligne.
Un socle complet n'annonce pas que toutes les leçons le sont. Les états sont revérifiés
au retour sur le site et avant l'ouverture d'une unité : pas de liste de cours gardés
fondée uniquement sur une ancienne visite.

Le bouton de préparation ne recharge pas la page et ne réinitialise ni quiz ni exercice.
Il reprend ou recommence seulement la préparation de l'unité manquante et de ses dépendances.
Si la connexion revient, aucune page ni tentative n'est remplacée automatiquement. La
préparation pourra être retentée à une nouvelle ouverture en ligne ou sur ce bouton.

Le navigateur peut mal estimer le réseau. Une indication « en ligne » n'est pas une preuve
que le site répond ; une indication contraire ne désactive pas les liens ou « Réessayer ».
Le résultat des chargements nécessaires décide. Aucun service externe n'est interrogé
uniquement pour tester la connexion.

## Ouvrir sans réseau

| État initial | Résultat |
| --- | --- |
| Première visite sans rien de gardé | Erreur du navigateur. Le site ne peut pas afficher une aide qu'il n'a jamais fournie. |
| Socle et unité disponibles dans ce contexte | Même contenu et mêmes critères qu'en ligne. Ouvrir par un lien, une adresse directe, un favori ou l'icône respecte F01 et F02. |
| Socle disponible, page publiée connue mais non gardée | « Une connexion est nécessaire pour ouvrir cette page. », avec « Réessayer ». Les liens vers recherche et parcours restent utilisables si leurs pages sont disponibles. |
| Adresse inconnue du catalogue actif gardé | « Une connexion est nécessaire pour ouvrir cette page. », puis « Elle n'est pas enregistrée sur cet appareil. Vérifiez aussi l'adresse. », avec « Réessayer ». Jamais « n'existe pas » (DEC-030). |
| Retrait connu du catalogue actif, ancien texte encore gardé | Explication du retrait et remplaçant éventuel selon F01. Ne pas rouvrir l'ancien texte, même depuis des résultats de recherche figés. |
| Catalogue ancien qui ignore encore le retrait | Le contenu complet qu'il connaît peut encore s'ouvrir. Le site ne promet pas de connaître un retrait publié après la dernière connexion. |
| Ancienne adresse déclarée ou barre finale manquante, paramètres sans effet sur la page | Même page et passage que selon F01, sans fabriquer un cache par paramètre. |
| Stockage de progression inaccessible ou écriture refusée | Lire, essayer et comprendre la correction reste possible si les fichiers sont disponibles. Enregistrement et récompenses suivent USER-001 et GAME-001, sans faux acquis. |
| Application installée dans un contexte distinct | Seuls ses propres fichiers gardés comptent. Le cache de l'autre contexte et le fichier d'export de progression ne sont pas transférés avec les acquis. |

Une adresse quittée puis rouverte remet l'essai au départ selon EDU-002. Le cache fournit
le contenu de départ, pas la sauvegarde d'un exercice en cours. Ouvrir la recherche ou une
leçon d'aide dans un nouvel onglet conserve les règles de « Reprendre » existantes.

## Versions, place et limites de responsabilité

- **Cohérence.** Catalogue, index, glossaire et fiches d'une version sont remplacés ensemble
  ou pas du tout. Une page de recherche ouverte peut garder son ancienne liste ; au clic,
  les retraits connus du catalogue actif s'appliquent. Un début de préparation ne vaut
  jamais activation de la nouvelle version.
- **Unités de cours.** Texte, quiz, critères et correction d'une même unité ne mélangent
  pas deux versions. Une page déjà ouverte garde les règles d'évaluation de sa version.
  La disponibilité annoncée pour une nouvelle ouverture doit correspondre au catalogue
  actif. F04 précise quand activer, conserver ou remplacer les unités.
- **Plusieurs onglets.** Deux préparations simultanées, de la même unité ou d'unités
  différentes, ne retirent pas le contenu complet de l'autre. Un échec dans un onglet
  n'efface ni la réussite ni les fichiers utilisables préparés dans l'autre.
- **Place insuffisante.** Pas de suppression automatique d'un autre cours utilisable ou
  de progression pour réussir une préparation. L'échec reste visible et réessayable.
  La version précédente du site peut être retirée si aucune page ne l'utilise (DEC-060) ;
  les cours de la version active restent. Ce lot n'ajoute pas de gestionnaire de téléchargements ni de bouton d'effacement
  du cache au MVP ; un tel besoin serait à arbitrer séparément.
- **Effacement volontaire.** « Effacer ma progression » garde les cours et les préférences
  (DEC-018). Inversement, nettoyer nos seuls fichiers de cache ne doit jamais appeler
  l'effacement des acquis. L'aide n'invite pas à effacer les données du site pour réparer :
  ces commandes du navigateur peuvent supprimer aussi la progression.
- **Pas de durée garantie.** Le navigateur peut supprimer le stockage ou en refuser l'usage.
  L'effacement par Safari après sept jours sans interaction (USER-001-F02) peut aussi toucher les
  cours gardés.
  Cache et progression peuvent partager le quota de l'origine ; leur séparation logique
  n'empêche pas une suppression globale par le navigateur sous pression de stockage.
  Les noms de caches n'isolent pas les autres projets de même origine. Ne pas annoncer
  « conservé pour toujours » ni promettre que le cache protège la sauvegarde ; le conseil
  d'export de USER-001 reste valable.
- **Chemin du projet.** Le mécanisme de hors-ligne et les noms de caches sont propres au
  déploiement et à ses versions, sous son chemin configuré. Ne lire et retirer que nos
  fichiers déclarés ; ne pas nettoyer tous les caches de l'origine ni contrôler les autres
  projets du compte. Le domaine reste à décider avant publication.

## Clavier, lecteur d'écran et petit écran

Le texte d'état suit le titre dans l'ordre de lecture. Une évolution de préparation ne
déplace pas le focus et ne relit pas le cours. Le début puis l'issue sont annoncés une fois,
pas chaque fichier. Sur un retour de page, lire l'état à sa place sans annonce supplémentaire.
Les mises à jour des listes ne provoquent pas une annonce par résultat.

« Réessayer la préparation » garde le focus pendant l'attente. Nouvel échec : même bouton,
message annoncé une fois. Réussite : si le bouton disparaît alors qu'il a le focus, celui-ci
va au texte « Disponible sans connexion… », lu une fois ; sinon il ne bouge pas. Le réessai
d'une page absente, distinct de cette préparation, suit F01.

À 360 px en taille « Très grande », états et actions passent à la ligne. Pas d'action
réservée au survol, de fenêtre à fermer pour lire ou de notification système.

## Recette future

`CORE-001` → `CORE-001-F03` → `CORE-001-US03`. Critère WBS : ouvrir une leçon hors connexion
après préparation et retrouver ses acquis ; une mise à jour n'efface rien.
**Aucun de ces cas n'est développé ni exécuté.** Noter versions du site, appareil, navigateur,
contexte, réseau, unités présentes et état du stockage. Reprendre la matrice d'appareils de F02.
Le passage du réseau à l'arrêt doit être réel pour la recette finale, pas un simple indicateur visuel.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| CORE-001-T09 : préparer le socle commun | TEST-CORE-001-21 | Navigateur neuf, première visite par l'accueil, puis autre essai par une leçon profonde → attendre la fin de préparation, fermer et couper le réseau → accueil, plans, recherche, glossaire, fiches et points accessibles dans une même version. Les leçons non ouvertes et les autres projets ne sont pas téléchargés. |
| CORE-001-T10 : garder une unité complète | TEST-CORE-001-22 | Leçon de terminal ouverte en ligne, sans faire défiler jusqu'à l'exercice → attendre « Disponible », fermer et couper le réseau → texte, images, terminal, vérification, indices et corrigés utilisables. Refaire avec un quiz et un exercice non terminal. Les sources externes ne sont pas requises pour comprendre. |
| CORE-001-T10 | TEST-CORE-001-23 | Ouvrir directement une étape de projet en ligne → préparation du projet entier ; hors ligne après fermeture, toutes les étapes et la production s'ouvrent. Autre essai, préparation interrompue → pas d'état disponible, liens « Connexion nécessaire », pas d'étape proposée seule. |
| CORE-001-T11 : survivre aux interruptions | TEST-CORE-001-24 | À chaque élément du socle, d'une leçon puis d'un projet : interrompre la préparation ou renvoyer une erreur à la place du fichier → jamais « Disponible » avant complétude. Préparation précédente complète présente → elle n'est pas détruite par l'échec. Page actuellement lisible et essai conservés. |
| CORE-001-T11 | TEST-CORE-001-25 | Préparation A complète, acquis et préférences enregistrés, donnée témoin d'un autre projet → refuser les nouvelles écritures du cache par manque de place, ouvrir B → échec utile et réessayable ; A, acquis, préférences et donnée témoin inchangés. Ne pas supprimer A pour garder B. |
| CORE-001-T11 | TEST-CORE-001-26 | Leçon annoncée disponible → supprimer ensuite un fichier nécessaire, puis rouvrir → état revérifié, plus de promesse de disponibilité ; message adapté si le chargement échoue. Supprimer seulement le glossaire → texte de la leçon encore lisible, définition indisponible expliquée. Acquis non remis à zéro par le site. |
| CORE-001-T12 : ouvrir sans réseau | TEST-CORE-001-27 | Socle disponible, A gardée, B connue non gardée, réseau coupé → A avec ou sans barre finale, avec paramètres et passage : même leçon ; B : besoin de connexion ; adresse inconnue : pas de fausse inexistence. Catalogue actif retire A mais son texte reste en cache → retrait expliqué, par lien ancien et adresse directe. Exécuter aussi TEST-CORE-001-08. |
| CORE-001-T11 | TEST-CORE-001-28 | Deux onglets préparent la même unité, puis deux unités différentes → succès cohérents. Faire échouer une préparation pendant que l'autre aboutit → aucun contenu complet de l'autre effacé et aucun faux état disponible. |
| CORE-001-T12 | TEST-CORE-001-29 | Onglet avec leçon gardée ; application à stockage distinct → pas de disponibilité ni d'acquis empruntés à l'onglet. Préparer dans l'application, accueil compris, puis y enregistrer une réussite ; fermer, couper le réseau, ouvrir l'icône → accueil, leçon et cette réussite accessibles. Sans réussite enregistrée ou importée dans l'application, aucun acquis n'y apparaît automatiquement. Reprendre TEST-CORE-001-17. |
| CORE-001-T12 | TEST-CORE-001-30 | Cache utilisable, sauvegarde de progression refusée → réussir le quiz ou l'exercice hors ligne → retour pédagogique normal, « Non enregistré », pas de récompense. Inspecter le cache : fichiers publics seulement, aucune réponse, commande, recherche saisie ou sauvegarde importée. |
| CORE-001-T12 | TEST-CORE-001-31 | Clavier, lecteur d'écran, 360 px, « Très grande » → début et issue annoncés une fois, aucun focus volé à la lecture ou au terminal. Réessayer, nouvel échec puis réussite → règles de focus ci-dessus, état lisible sans couleur et page non élargie. |
| CORE-001-T11 | TEST-CORE-001-32 | Exercice commencé, préparation échouée, réseau annoncé disponible mais serveur inaccessible → bouton utilisable, nouvel échec expliqué sans toucher au travail. Serveur rétabli malgré indicateur « hors ligne » → réessayer fonctionne, état complet vérifié ; ni rechargement ni remise au départ ni appel à un service de test externe. |
| CORE-001-T13 : borner le cache | TEST-CORE-001-33 | Site sous `/SBLinuxApp/`, caches et données témoins d'autres projets, lien externe dans une source → préparer puis retirer nos seuls fichiers temporaires → témoins inchangés, aucun document externe demandé automatiquement, aucun contrôle hors du chemin du projet. Refaire à la racine d'un domaine d'essai. |
| CORE-001-T11 | TEST-CORE-001-34 | Version 1 utilisable, page et recherche ouvertes → préparer une version 2, interrompre → version 1 toujours cohérente, pas d'activation implicite ni d'effacement des acquis. Après activation contrôlée selon F04, les nouvelles ouvertures suivent le catalogue actif ; les retraits restent prioritaires sur les anciens résultats. |
| CORE-001-T13 | TEST-CORE-001-35 | Liste de fichiers déclarés sans image nécessaire, correction ou étape ; référence à un autre projet ou à une version incohérente → contrôler avant publication → refus nommant l'unité et l'élément fautif. Un lien externe de source, explicitement non nécessaire au hors-ligne, n'est pas une dépendance à télécharger. |

## Décisions

**Déjà fixé :** contenu lisible et exercices utilisables quand gardés ; projet entier ou rien
(DEC-026) ; glossaire et recherche avec le catalogue (DEC-027 et DEC-028) ; fiches avec le
catalogue, pas de chargement externe automatique (DEC-029) ; adresses et retraits (DEC-030) ;
installation sans promesse de cache ni partage entre contextes (DEC-031) ; progression
indépendante et non effacée pour réparer le site (DEC-018 et DEC-019).

**Accepté ensuite (DEC-032) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Socle commun automatiquement gardé dès la première visite | Pouvoir revenir à l'accueil, chercher et choisir sans réseau. | Tout charger à la demande, avec davantage de pages absentes. |
| Préparation automatique des seuls cours ouverts, projet entier compris | Un usage simple, sans télécharger tout le programme ni ajouter un gestionnaire. | Sélection et téléchargement explicites de parcours entiers. |
| État discret, complet seulement après vérification | Ne pas confondre page vue et cours utilisable sans réseau. | Ne donner aucune indication. |
| Réessai de préparation sans rechargement, pas de pourcentage ni durée estimée | Ne pas perdre un exercice ni donner une fausse précision. | Recharger toute la page pour réessayer. |
| Aucun cours complet utilisable supprimé automatiquement pour faire de la place | Ne pas retirer sans prévenir ce que l'élève préparait pour son trajet. | Suppression des cours les moins récemment ouverts. |
| Pas de gestionnaire de cache ou de téléchargement global au MVP | Garder ce lot limité ; expliquer le refus plutôt que créer une nouvelle page. | Liste de téléchargements, suppressions et quotas, à concevoir séparément. |

## Revue et passation

Trois relectures en lecture seule ont croisé les mandats `ela-pwa` / `ela-ci-pages`,
`ela-progression-locale` / `ela-securite-plateforme` et `ela-accessibilite` / `ela-exigences`.
Elles ont fait préciser le cas 29 : une réussite doit être enregistrée dans le contexte de
l'application avant d'y vérifier sa conservation hors ligne, sans transfert implicite.
Le mainteneur a ensuite accepté les choix ci-dessus (DEC-032) ; aucun avis d'outil ne constitue
un essai réel du hors-ligne.

**Relecture de cohérence du 27 décembre 2026,** avant publication : `ela-pwa`.
Corrigé : titre, « Réessayer » et limite de Safari repris.

- **`CORE-001-F04` :** activation et récupération, anciennes pages, retrait et remplacement
  d'unités, nettoyage des anciennes versions sans perte d'acquis. Préciser le devenir des
  anciennes unités complètes ; respecter les cas 24, 28 et 34 et les contrats F01/F02.
- **Architecture (DEC-059) :** mécanisme de préparation complète et de vérification, portée du service worker,
  stockage du cache séparé de la progression ; demande de stockage persistant selon USER-001-F02, jamais
  promise ni obligatoire pour lire. La liste des fichiers de chaque leçon est produite à la fabrication.
- **`UI-001` :** états de disponibilité, boutons distincts pour préparer et ouvrir une page,
  navigation sans réseau et absence de vol de focus.
- **`OPS-001` :** valider les fichiers nécessaires par unité, puis refaire les essais sous
  l'adresse réelle. Conserver un témoin d'un autre projet pour vérifier les limites de nettoyage.

**Suite :** `CORE-001-F04`, récupération après mise à jour.

## Sources de conception

Documentation consultée le 27 décembre 2026 ; ce ne sont pas des essais du produit.

- [MDN, mise en cache PWA](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Caching)
  et [Cache](https://developer.mozilla.org/en-US/docs/Web/API/Cache) : ressources, versions et limites.
- [MDN, quotas et éviction](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria) :
  stockage partagé par origine, refus et suppression possibles ; une estimation n'est pas une garantie.
- [MDN, état du réseau](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/onLine) :
  ne pas bloquer une action sur la seule indication de connexion.
- [MDN, portée du service worker](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/register) :
  le chemin contrôlé est distinct du périmètre de présentation du manifeste.
