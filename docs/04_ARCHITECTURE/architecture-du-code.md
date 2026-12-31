# Architecture du code du site

Phase documentaire 4 · **Accepté le 28 décembre 2026 (DEC-060), rien n'est développé** · Concerne toute la
première version (MVP). [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §10](../Cahier_de_charge.md) ·
[Méthode, §8](../recommandation.md) · [Outils choisis](choix-des-outils.md) (DEC-059) · [Hors connexion et
onglets](hors-connexion-et-onglets.md)

**À qui sert ce document ?** À la personne qui écrira le code. Il dit où ranger chaque chose, qui a le droit
d'appeler qui, et ce qui se passe quand quelque chose échoue. Il ne contient pas de code.

**Ce qu'il ne fixe pas :** la forme exacte des leçons, des quiz et de la sauvegarde. Elle vient avec la phase
documentaire 5 (données).

## L'idée en une minute

Le site est fabriqué à l'avance, puis envoyé comme de simples fichiers. Dans le navigateur, quatre parties
travaillent, chacune avec un seul rôle :

1. **les pages** montrent le cours ;
2. **les activités** font vivre le quiz, l'exercice et le terminal simulé ;
3. **les règles** décident : juste ou faux, terminé ou non, combien de points ;
4. **les données** gardent la progression et les réglages sur l'appareil.

À côté, **le hors connexion** garde les fichiers du site.

**Exemple : Lina réussit un quiz.** C'était la dernière étape du module Introduction à Linux. Elle appuie sur
« Envoyer mes réponses ». L'activité demande aux règles de corriger, puis affiche la correction. Elle demande
ensuite aux données d'enregistrer. Les données écrivent tout en une fois : le résultat, le quiz réussi, la leçon
terminée et le badge. L'activité affiche alors « Quiz réussi. Leçon terminée. 30 points gagnés. Badge obtenu :
First Boot, module Introduction à Linux terminé. » Si l'écriture est refusée, la correction reste affichée, avec
« Non enregistré sur cet appareil ».

### Quelques mots utiles

- **Gabarit :** modèle de page. Il contient ce qui est commun à toutes : en-tête, menu, bas de page.
- **Catalogue :** la liste des parcours, modules, leçons et projets publiés.
- **Empreinte :** une suite de caractères calculée à partir d'un fichier. Si le fichier change, elle change.
- **Service worker :** petit programme installé par le navigateur. Il peut répondre sans réseau.
- **IndexedDB, localStorage, sessionStorage :** trois rangements du navigateur. Le premier écrit plusieurs données
  ensemble. Le deuxième garde de petites valeurs. Le troisième est propre à un onglet.

## Les parties et leurs liens

```mermaid
flowchart TB
  contenu["Contenus et textes (dépôt)"] --> outils["Outils de fabrication"]
  outils --> fichiers["Fichiers du site"]
  outils --> regles
  subgraph navigateur["Dans le navigateur"]
    pages["Pages et gabarits"] --> activites["Activités"]
    pages --> donnees["Données"]
    pages --> client["Hors connexion, côté page"]
    activites --> regles["Règles"]
    activites --> donnees
    activites --> client
    donnees --> regles
    client <-->|messages| sw["Service worker"]
  end
  fichiers --> pages
  fichiers --> sw
```

**En mots.** Les contenus du dépôt passent par les outils de fabrication, qui produisent les fichiers du site. Ces
outils emploient les mêmes règles que le navigateur. Dans le navigateur, une page lance ses activités, et une
flèche veut dire « peut appeler ». Le tableau ci-dessous dit la même chose, avec les limites.

| Partie | Son rôle | Peut appeler | N'a pas le droit de |
| --- | --- | --- | --- |
| **Contenus** | Leçons, quiz, exercices, projets, glossaire, ressources, textes du site | — | Contenir du code qui s'exécute dans la page |
| **Outils de fabrication** | Contrôler les contenus ; produire catalogue, index et liste hors connexion | Règles | Partir dans le navigateur ; dépendre d'Astro |
| **Pages et gabarits** | Assembler la page ; appliquer les réglages | Activités ; hors connexion côté page ; données, pour les réglages et l'état de l'onglet **seulement** | Décider si une réponse est juste ; lire ou écrire la progression |
| **Activités** | Relier l'élève, les règles et les données | Règles, données, hors connexion côté page | Écrire directement dans le stockage |
| **Règles** | Calculer, à partir de ce qu'on leur donne | Rien | Toucher à la page, au stockage, au réseau ou à l'heure |
| **Données** | Lire, contrôler et écrire progression, réglages et état de l'onglet | Règles | Afficher quoi que ce soit |
| **Hors connexion** | Garder les fichiers publics et choisir la version à ouvrir | Seulement des messages entre la page et le service worker | Lire ou effacer la progression |

ESLint vérifie la colonne « Peut appeler ». Une faute de rangement est donc refusée dans la PR.

**Pourquoi des règles isolées ?** On les essaie sans navigateur, très vite. Elles restent aussi valables si Astro
est remplacé un jour.

## Les dossiers

Ils seront créés avec le premier code, jamais vides.

```text
contenu/fr/          lecons/ quiz/ exercices/ parcours/ projets/ glossaire/ ressources/
                     figures/ et catalogue.yaml (DEC-061)
textes/fr/           textes du site : boutons, messages, erreurs
licences/            fiches des éléments repris et textes des licences
outils/              contrôle des contenus, index, liste hors connexion
public/              fichiers copiés tels quels, à une adresse fixe : manifeste, icônes
src/pages/           une page Astro par forme d'adresse
src/gabarits/        page commune, en-tête, menu, panneau Affichage, définition sur place,
                     avis de mise à jour, confirmation, script chargé avant l'affichage
src/activites/       suivi de la leçon, quiz, exercice, association, ordre, terminal, recherche,
                     tableau de bord, sauvegarde (exporter, importer, effacer)
src/regles/          correction, terminal, réussites, points, badges, recherche, format
src/donnees/         progression, réglages, onglet
src/hors-connexion/  service worker, côté page, fichier de secours
src/styles/          couleurs et tailles de DEC-058, une seule fois
essais/              essais dans un navigateur
```

- **Un test de règle est rangé à côté de sa règle.** Les essais dans un navigateur sont dans `essais/`.
- **Un contenu anglais** irait dans `contenu/en/`, avec les mêmes identifiants (DEC-048).
- **`scripts/` garde les contrôles actuels du dépôt.** `outils/` contient seulement la fabrication du site.

**Deux écarts au cahier.**

- **§10.3 :** son exemple range les leçons par niveau. Ici, c'est le parcours qui donne la place d'une leçon. La
  déplacer ne casse rien (DEC-030).
- **§§10.3 et 11 :** ses exemples de dossiers (`features`, `hooks`, `stores`, `labs`) sont remplacés par ceux
  ci-dessus. Certains de ces mots viennent de React, que le projet n'emploie pas (DEC-059).

### Où vont les modules du cahier ?

| Module du cahier §10.2 | Place |
| --- | --- |
| Core, Settings | gabarits, données (réglages), hors connexion |
| Dashboard, Progress Tracking | activité « tableau de bord », règles des réussites, données |
| Learning Paths, Courses, Lessons, Documentation | contenus et pages |
| Quizzes, Exercises, Labs | activités et règles |
| Projects | contenus, pages, activité « exercice » |
| Gamification | règles des points et des badges |
| Authentication | rien au lancement (DEC-001) |

Les règles d'affichage des §§10.7 et 10.8 du cahier sont dans les fiches `UI-001`.

## Les contrats entre les parties

Un contrat dit ce qu'une partie reçoit et rend. Les noms sont indicatifs ; le sens ne l'est pas.

### Les règles

| Demande | Reçoit | Rend |
| --- | --- | --- |
| Corriger un quiz | Le quiz **affiché**, les réponses | Champs à compléter, **ou** score, réussite, questions fausses |
| Vérifier un exercice | Les critères, l'état du terminal ou les réponses | Champs à compléter, bilan par critère, **ou** « vérification impossible » |
| Exécuter une commande simulée | L'état du terminal, la ligne tapée | Le nouvel état et le texte à afficher |
| Trouver les nouveaux acquis | Le catalogue actif, les réussites et badges déjà enregistrés | Ce qu'il faut ajouter : leçons, projets, badges. **Jamais un retrait** |
| Calculer les points | Le barème, les réussites | Le total et son détail. **Jamais enregistrés** |
| Chercher | L'index, les mots tapés | Les résultats, dans l'ordre |

### Les données

| Demande | Ce qu'elle fait |
| --- | --- |
| Lire la progression | Rend les acquis, ou : première visite, illisible, format plus récent, conversion refusée, stockage inaccessible |
| Mettre à jour les acquis | À l'ouverture, **avant d'afficher** : reçoit le catalogue actif, déjà chargé, et ajoute ce qui est dû. Si l'écriture est refusée, les anciens acquis sont affichés et le site réessaie à la prochaine ouverture |
| Noter la dernière leçon ouverte | Écrit la leçon et son parcours, à part des acquis. La même opération contrôle d'abord la progression : si elle est illisible ou d'un format plus récent, rien n'est écrit. Un refus ne montre aucun message |
| Enregistrer un résultat | Quiz : réussi **ou non**. Exercice ou étape de projet : seulement s'il est réussi. Voir les réponses ci-dessous |
| Préparer un import | Contrôle le fichier et rend un résumé, sans rien écrire. Ou la raison du refus, y compris si les données de l'appareil sont illisibles, à convertir, plus récentes ou inaccessibles |
| Confirmer un import | Relit la progression, puis ajoute. Rend : ajouté, avec le gain ; refusé ; conflit ; trop volumineux ; effacé entre-temps ; format plus récent |
| Exporter | Rend la progression, la dernière leçon, la date et la marque du site. Ou : trop volumineux ; échec |
| Effacer | Vide la progression et la dernière leçon, **même illisibles**. Rend : effacé ; échec, rien n'est supprimé ; format plus récent, rien n'est supprimé |
| Télécharger des données illisibles | Les rend telles quelles, sans les réparer |

**L'activité « suivi de la leçon »** démarre avec chaque leçon. Elle met à jour les acquis, affiche « Leçon
terminée » s'il y a lieu, et le lien du projet quand la leçon qu'il suit est terminée. Elle note la dernière leçon
ouverte si la page est ordinaire et si l'élève n'y revient pas par Retour ou Suivant du navigateur. L'état des
leçons et des projets dans un plan vient de l'activité « tableau de bord ».

**« Première visite »** veut dire : ni réussite, ni badge, ni leçon ouverte.

**Un résultat envoyé contient :** un identifiant propre à cet essai, l'identifiant et la version du contenu, la
date, le jour local et le repère d'effacement (expliqué plus bas). Pour un quiz, il contient aussi le score et les
questions fausses. « Réessayer » envoie les mêmes valeurs. L'essai n'est donc jamais compté deux fois.

**Enregistrer rend toujours une de ces sept réponses :**

| Réponse | Ce que l'activité affiche (règles de `USER-001-F02`) |
| --- | --- |
| Enregistré, avec ce qui est nouveau | Réussite, leçon ou projet terminé, points gagnés, badges |
| Déjà acquis ; l'essai de quiz est quand même gardé | « Vous l'aviez déjà réussi. » |
| Quiz non réussi ; l'essai est gardé | Le score. S'il était déjà réussi : « Votre réussite est conservée. » |
| Refusé | « Non enregistré sur cet appareil », avec « Réessayer » |
| Effacé dans un autre onglet | Le message prévu, sans « Réessayer » |
| Format plus récent | « Le site a été mis à jour… », avec « Recharger la page » |
| Données illisibles | « Non enregistré… », avec un lien vers la partie « Sauvegarde » de l'accueil |

### Cinq règles de contrat

- **Des identifiants, jamais des textes.** Un choix est comparé par son identifiant. La traduction par le
  navigateur ou l'ordre d'affichage ne changent rien. Une valeur **tapée** est contrôlée selon les règles de sa
  question.
- **La date vient de l'activité.** Elle est prise une fois, au moment de l'envoi.
- **Le catalogue et le barème sont chargés avant** d'écrire. Rien n'attend le réseau pendant une écriture.
- **Les règles ne lancent pas d'erreur** pour un cas prévu : elles le rendent comme résultat.
- **Une activité reçoit ses données dans un fichier à part,** produit à la fabrication et contrôlé. Elle ne lit
  pas le texte de la page.

## Une activité

Chaque activité suit le même modèle : **un état**, des **règles**, une **fonction qui affiche l'état**.

1. La page contient le titre et la phrase « Cette activité a besoin de JavaScript… ».
2. Le script charge le fichier de données, crée l'état de départ, puis remplace la phrase.
3. Une action appelle une règle, qui rend un nouvel état.
4. L'affichage est refait seulement là où l'état a changé. Le focus suit `UI-001-F02`.
5. Au retour sur une page gardée par le navigateur, l'état de départ est recréé (DEC-010, DEC-011).

**Traduction par le navigateur.** Les commandes, le code et le terminal sont marqués « ne pas traduire ». Un
message est remplacé en entier, jamais mot par mot : la page ne casse pas si l'outil de traduction a changé le
texte.

**Textes du site.** Ils viennent de `textes/fr/`, sous un nom de rôle. Le nombre choisit entre « 0 exercice », « 1
exercice » et « 2 exercices » avec la fonction du navigateur prévue pour cela. La **langue inventée** est
fabriquée à partir du français, pour les essais seulement ; un contrôle la refuse dans les fichiers publiés.

**Laboratoires.** Le terminal est une règle qui transforme un état en mémoire. Il n'exécute rien sur l'ordinateur
et ne parle à aucun serveur. Un laboratoire réel, plus tard, serait un service séparé et isolé (`LAB-003-F05`,
DEC-054).

## Les données sur l'appareil

| Donnée | Où | Contenu |
| --- | --- | --- |
| Progression | IndexedDB, base au nom du projet | **Un seul document :** format, réussites, résultats de quiz, badges |
| Dernière leçon ouverte | Même base, document à part | Identifiants de la leçon et du parcours |
| Repère d'effacement | Même base, document à part | Une valeur au hasard. Aucune donnée personnelle ; jamais exportée |
| Réglages | localStorage, **une entrée par réglage** | Taille du texte, animations |
| « Demande de garder les données déjà faite » | localStorage, entrée à part | Oui ou non. « Rétablir » les réglages n'y touche pas |
| État de l'onglet | sessionStorage et historique | Réglage non enregistré ; origine de la page |
| Note de passage | sessionStorage pour un clic simple ; localStorage pour un nouvel onglet, une entrée par ouverture | Chemin visé, protégée ou non, heure et repère d'effacement (DEC-061). Jamais exportée. Effacée à la lecture, sinon à la prochaine ouverture du site |
| Version du site à ouvrir | Autre base IndexedDB, propre au hors connexion | Version active, version à éviter, version en préparation ; socle, leçons et projets complets |
| Fichiers du site | Cache du navigateur | Pages, images, données des activités |

**Pourquoi un seul document ?** Chaque enregistrement lit le document, le contrôle, ajoute la réussite et le
récrit **dans une seule opération**. Deux onglets passent l'un après l'autre. La même forme sert à l'export. La
progression du lancement reste petite. La taille maximale est de 10 Mo (DEC-061) : elle limite l'export et l'import, mais n'empêche jamais d'enregistrer une réussite.

- **Annoncé seulement après confirmation.** Le site attend la fin de l'opération. Il demande aussi au navigateur
  d'attendre l'écriture sur le disque (mode « strict »). C'est une demande, pas une garantie : elle sera essayée.
- **Changement de format.** Lire, convertir, contrôler et remplacer se font en une opération, à l'ouverture ou
  avant un enregistrement. Si elle est refusée, l'ancien document reste entier. Ses acquis sont affichés et
  « Réessayer » relit le format. Le numéro de format est **dans le document**. Celui de la base ne change pas : un
  ancien onglet ne peut donc pas bloquer la conversion.
- **Effacement.** « Effacer » et « Repartir de zéro » font la même chose, en une seule opération : vider la
  progression et la dernière leçon, puis tirer un **nouveau repère**. Cela marche même si le document est
  illisible. Les notes de passage, qui sont dans un autre rangement, sont retirées juste après.
- **Rôle du repère.** Il est lu au moment où l'élève réussit. Si la lecture échoue, le dernier repère connu sert.
  « Réessayer » le compare dans l'opération. S'il a changé, l'élève a effacé entre-temps : rien n'est ajouté.
- **Repère absent.** Avant le premier effacement, il n'y en a pas, et un enregistrement n'en crée jamais.
  « Absent » se compare comme une valeur. Si la page n'a jamais pu lire le repère, « Réessayer » prend celui qu'il
  trouve : l'élève ne voit pas un faux message d'effacement.
- **Document illisible.** Il n'est ni modifié, ni effacé sans demande.
- **Une nouvelle sorte de données a sa propre base.** Les notes, par exemple, ne touchent jamais à la progression.

**Un stockage partagé.** À l'adresse `github.io`, tous les sites d'un même compte GitHub partagent le stockage du
navigateur. Chaque base, clé et cache porte donc le nom du projet. Le site n'efface jamais tout le stockage : il
retire seulement ce qui est à lui. Un autre site du même compte pourrait quand même lire **ou modifier** ces
données, pages gardées comprises. Seul un nom de domaine propre les sépare vraiment ; ce choix reste ouvert.

## Onglets, hors connexion et versions

Ces règles ont leur document : [Hors connexion et onglets](hors-connexion-et-onglets.md). En bref :

- une leçon relue depuis la recherche ne change pas « Reprendre » ; le lien choisi le dit à la page suivante ;
- la version d'une page ouverte change seulement après l'accord de l'élève ;
- une leçon est « Disponible » quand tous ses fichiers sont gardés et vérifiés ;
- une version défectueuse est évitée, sans rien effacer ;
- si les fichiers gardés sont illisibles ou trop lents, le site s'ouvre avec le réseau.

## Quand quelque chose échoue

| Ce qui échoue | Qui le voit en premier | Ce qui continue de marcher |
| --- | --- | --- |
| Contenu incorrect | Outils de fabrication : la PR est refusée | Le site en ligne |
| Script d'une activité absent ou en erreur | La page garde sa phrase | Le cours |
| Démarrage de la page | Le fichier de secours : message et « Réessayer l'ouverture » | Le texte déjà affiché |
| Fichier de données d'une activité | L'activité : message et « Réessayer » | Le cours et les autres activités |
| Critère impossible à vérifier | Les règles : « vérification impossible » | Le travail de l'élève |
| Écriture refusée | Les données | La correction affichée |
| Progression illisible | Les données ; rien n'est effacé | Les leçons |
| Préparation hors connexion | Le service worker | La page ouverte et l'ancienne version |

- **Aucune erreur cachée.** Un échec prévu devient un résultat, avec son message (`UI-001-F03`).
- **Une activité en panne n'arrête pas les autres.** Chacune démarre séparément.
- **Réponse tardive.** Chaque chargement porte un numéro ; seule la réponse au dernier numéro est affichée.
  « Relancer » apparaît après 30 secondes, pour les lectures publiques seulement.
- **Rien n'est envoyé.** Pas de service de suivi des erreurs. Le détail technique reste dans la console du
  navigateur, sans réponse ni progression.

## Sécurité

Les règles de [DEC-059](choix-des-outils.md) s'appliquent. Dans le code :

- **Un texte reste un texte.** Contenu, saisie, fichier importé et adresse ne sont jamais insérés comme du HTML.
  Un contrôle refuse `innerHTML`, `insertAdjacentHTML` et `set:html`.
- **Contenus.** Un script, ou une balise HTML hors d'un extrait de code, est refusé. La règle vaut pour tous les
  contenus (DEC-059 et DEC-060).
- **Contrôler à chaque entrée :** contenu, progression, réglages, état de l'onglet et de l'historique, note de
  passage, base du hors connexion, `version.json`, liste, fichier importé, texte après `#`, messages reçus **par**
  le service worker et **par** la page. Une valeur inconnue est ignorée ou refusée.
- **Un seul gabarit** écrit la règle du navigateur (CSP).
- **Une seule fonction** prépare les liens externes, y compris ceux d'un texte Markdown (TEST-OPS-001-49).
- **Rien d'autre que le site** n'est chargé. Aucun secret n'existe dans ce code.

## Conventions

- **Noms en français, sans accent,** comme dans les fiches : `reussite`, `lecon`. Les mots imposés par un outil
  restent en anglais.
- **Une règle porte l'ID de sa fiche** dans son test, par exemple `TEST-EDU-002-14`.
- **TypeScript strict.** Les règles sont vérifiées sans accès à la page.
- **Commentaire :** seulement pour dire pourquoi, pas ce que fait la ligne.
- **Ajouter un paquet** demande une raison dans la PR (`OPS-001-F03`). Au lancement, **aucun paquet n'arrive dans
  le navigateur**.

## Fabriquer et mettre en ligne

Les mêmes commandes servent sur son ordinateur et dans GitHub. Une commande les lance toutes, dans cet ordre :

1. installer les versions exactes des paquets, sans lancer leurs scripts ;
2. contrôler les contenus ;
3. vérifier les types et l'écriture, chercher les failles connues (`OPS-001-F03`), puis lancer les tests des
   règles ;
4. fabriquer les pages ;
5. produire l'index et la liste hors connexion, à partir des fichiers finaux ;
6. contrôler ces fichiers et noter leur empreinte ;
7. les essayer dans un navigateur ;
8. comparer leur empreinte, puis les garder.

La mise en ligne envoie **ces mêmes fichiers**, après l'accord du mainteneur (`OPS-001-F02`).

- **Un seul réglage** donne l'adresse du site et son chemin : `/SBLinuxApp/` ou `/`.
- **Crédits et licences.** Chaque élément repris a sa fiche, à côté de son texte de licence. La page est produite
  à partir des fiches (`OSS-001-F01`).

## Évoluer sans tout refaire

| Besoin futur | Ce qui change | Ce qui ne change pas |
| --- | --- | --- |
| Compte et synchronisation (`USER-003`) | Une partie « Compte », seule à parler au service ; la règle du navigateur ; le domaine | Règles, contenus, mode invité |
| Anglais | `contenu/en/`, `textes/en/`, pages `en/` | Identifiants, réussites |
| Éditeur Device Tree | Une activité et ses règles | Les autres activités |
| Laboratoire réel | Un service séparé et isolé | Le terminal simulé |
| Remplacer Astro | Pages et gabarits | Tout le reste |

**Pour un compte :** l'appareil enregistre toujours d'abord. La partie « Compte » passe par les données. Le
service refait ses propres contrôles. Les réponses aux quiz ne sont jamais gardées.

**Aucune préparation vide.** On n'écrit pas de code « au cas où » pour ces besoins.

## Ce que le premier lot doit essayer en plus

Ces points complètent la liste de [« À prouver »](choix-des-outils.md). Ceux du hors connexion et des onglets sont
dans [leur document](hors-connexion-et-onglets.md).

1. Navigateur fermé brutalement après une écriture confirmée, ou pendant une conversion : le document est entier
   (TEST-USER-001-17, 18, 26).
2. Deux onglets : même réussite, effacement, conversion, puis « Réessayer » (TEST-USER-001-22, 23, 31 ;
   TEST-GAME-001-09, 17).

## Choix acceptés (DEC-060)

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Quatre parties dans le navigateur, avec des règles isolées, et le hors connexion à côté | Rôles clairs, tests rapides. | Un dossier par module du cahier. |
| Dossiers rangés par rôle ; **écart aux exemples du cahier §§10.3 et 11** | Chaque chose a une seule place. | Dossiers `features`, `hooks`, `stores` et `labs`. |
| Contenus rangés par nature, pas par niveau ; **écart au cahier §10.3** | Déplacer une leçon dans un parcours ne la touche pas. | Dossiers par niveau. |
| Qui appelle qui, contrôlé par ESLint | Une faute est vue dans la PR. | Une simple consigne. |
| Noms du code en français, sans accent | Mêmes mots que les fiches ; projet francophone. | Anglais, plus courant dans le logiciel libre. |
| Données d'une activité dans un fichier à part | Contrôlées et gardées avec la leçon. Limite : un fichier de plus à charger. | Les écrire dans la page. |
| Progression dans un seul document | Tout est écrit ensemble. Limite : il est récrit en entier à chaque fois. | Un enregistrement par réussite. |
| Une base par sorte de données | Les notes futures ne touchent pas à la progression. | Une seule base. |
| Attendre l'écriture sur le disque avant d'annoncer | Plus sûr en cas de coupure. Limite : un peu plus lent, et non garanti. | Annoncer dès la fin de l'opération. |
| Repère jamais lu : « Réessayer » enregistre quand même ; **écart à `USER-001-F02`** | Une vraie réussite n'est pas perdue. Limite : un effacement fait dans un autre onglet pendant la panne n'est pas vu. | Refuser, au risque de perdre la réussite. |
| Script et HTML refusés dans **tous** les contenus ; **étend DEC-059** | Une seule règle, plus simple à contrôler. | La garder pour les leçons seulement. |
| `outils/`, `src/gabarits/`, `src/hors-connexion/` et réglages de TypeScript ajoutés aux fichiers sensibles ; **étend DEC-043 et DEC-059** | Ils décident de ce qui est contrôlé et de ce qui s'exécute. | Garder la liste actuelle. |
| Aucun paquet dans le navigateur au lancement | Moins de poids et de failles. | L'accepter au cas par cas. |

Sept autres choix sont dans [Hors connexion et onglets](hors-connexion-et-onglets.md).

## Relectures

Avis en lecture seule sur les deux documents. Ils ne valent pas une relecture humaine.

| Profil | Constats principaux | Traitement |
| --- | --- | --- |
| `ela-architecture` | **Bloquant :** « qui appelle qui » incomplet ; points et acquis confondus. Contrats manquants. | Colonne « Peut appeler » ; deux règles séparées ; contrats des données ajoutés ; document coupé en deux. |
| `ela-progression-locale` | **Bloquant :** le repère d'effacement pouvait être perdu avec un document illisible. | Repère à part, tiré au hasard, changé dans la même opération ; sept réponses à l'enregistrement. |
| `ela-pwa` | **Bloquant :** une version défectueuse pouvait revenir ; un service worker en panne pouvait rester. | Version à éviter ; remplacement sans attendre ; fichier de secours. |
| `ela-frontend` | **Bloquant :** l'essai ne prouvait pas les règles d'origine ; cas du menu mal décrit. | Second essai avec les vraies règles ; limites écrites. |
| `ela-exigences` | **Bloquant :** retrait d'une page gardée contraire à la fiche. Exemple et renvois à corriger. | Tableau des réponses revu ; exemple aligné sur `GAME-001-F03`. |
| `ela-securite-plateforme` | Stockage partagé, messages et entrées à mieux contrôler. | Trois règles ajoutées ; fichiers sensibles transmis à `OSS-001-F02`. |

**Contre-relecture du 28 décembre 2026.** Les six profils ont relu les deux documents : plus aucun point bloquant
de fond. Leurs corrections sont reprises : suivi de la leçon, échecs de chaque demande, repère absent, durée
réelle de la note de passage, sortes de liens, message « à éviter », accord donné dans deux onglets. Les
profils navigation, hors connexion et progression ont vérifié ces reprises : avis favorables. Leurs dernières
phrases ont été ajoutées telles que proposées.

## Passation

- **Phase documentaire 5 (données), faite (DEC-061) :** format des leçons, quiz, exercices, catalogue, sauvegarde et liste hors
  connexion. Taille et nombre maximal d'éléments, et ce qui se passe près de la limite. Absence de la marque du
  site dans le téléchargement de données illisibles.
- **Phase documentaire 6 (laboratoires), faite (DEC-061) :** règles du terminal et des visualisations ; limites de la simulation.
  Ligne très longue, grande sortie et grand nombre de fichiers (`LAB-001-F05`).
- **Phase documentaire 8, faite (DEC-062) :** ordre des tâches du premier lot, dans le
  [plan de développement](../08_PLAN_DEVELOPPEMENT/plan-de-developpement.md).
- **Report de DEC-060 :** fait dans les fiches (liste dans l'[audit](../00_PROJECT_AUDIT.md)). Avec le premier
  code, mettre aussi dans `CODEOWNERS` les fichiers sensibles : `outils/`, `src/gabarits/`, `src/hors-connexion/`,
  réglages d'Astro, de TypeScript, d'ESLint et des essais.

## Sources

Consultées le 28 décembre 2026.

- [MDN, opérations IndexedDB](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction) : tout est écrit ou
  rien ; par défaut, la confirmation peut précéder l'écriture sur le disque.
- [MDN, `durability`](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/durability) : le mode strict
  demande d'attendre l'écriture sur le disque.
