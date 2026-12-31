# DEC-003 — Choisir les outils du site

Phase documentaire 4 · **Choix acceptés (DEC-059), rien n'est développé** · Concerne toute la première version
(MVP). [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §10](../Cahier_de_charge.md) ·
[Méthode, §8](../recommandation.md) · [Décisions](../00_PROJECT_AUDIT.md).

**La question.** Le cahier propose React, Vite et d'autres outils, « à valider avant l'implémentation ».
Conviennent-ils au site décrit par nos fiches ?

**La réponse.** Pas tous. Le site est surtout fait de pages à lire, avec quelques parties actives. Un
outil qui **fabrique les pages à l'avance**, [Astro](https://docs.astro.build/), lui convient mieux. On garde
TypeScript, et Vite, qu'Astro contient déjà. **Il n'y a pas de React dans le projet.**

**Ce document fixe les outils.** Le découpage du code, les dossiers et les contrats entre les parties viennent
dans le document suivant.

## Ce que le site exige

| Exigence déjà acceptée | Conséquence pour l'outil |
| --- | --- |
| Chaque page publiée répond « trouvée » (DEC-030) | Un vrai fichier par adresse. Une page unique qui affiche tout ne suffit pas. |
| GitHub Pages, sans serveur à nous (DEC-001) | Seulement des fichiers. |
| Une leçon gardée entière, avec son quiz et son exercice (DEC-032) | Liste exacte des fichiers de chaque leçon. |
| Changer de page remet l'essai au départ, Retour compris (`CORE-001-F01`) | Un vrai changement de page convient. Il faut aussi vider l'essai quand le navigateur ressort une page gardée. |
| Une leçon relue depuis la recherche ne change pas « Reprendre » ; un réglage non enregistré reste appliqué (`CORE-001-F01`, `UI-001-F01`, `USER-001-F04`) | Un petit état **propre à l'onglet**, jamais dans l'adresse ni dans la progression. |
| Contrôles natifs du navigateur (DEC-035) | Pas besoin d'une bibliothèque de composants. |
| Réussite enregistrée une seule fois, même avec deux onglets (`USER-001-F02`, `GAME-001-F02`) | Un stockage avec transactions : tout est écrit, ou rien. |
| « Chargement initial optimisé » (NFR-01) | Peu de code à télécharger. L'appareil et le réseau de mesure restent à fixer. |
| Contenu séparé du code, sans script dans une leçon (cahier §10.3, `OPS-001-F03`) | Du texte et des données vérifiées. |

## L'essai

Le même mini-site a été construit de trois façons, le 28 décembre 2026 : 32 leçons d'exemple et un quiz qui
corrige puis enregistre la réussite. L'essai est jetable et reste hors du dépôt.

- **A. Astro** fabrique chaque page. Le quiz est un petit script TypeScript.
- **B. Vite et React**, une page unique qui affiche tout. C'est la lecture la plus simple du cahier.
- **C. React Router**, qui ajoute à React la fabrication des pages à l'avance.

| Mesure | A. Astro | B. Vite et React | C. React Router |
| --- | --- | --- | --- |
| Réponse à l'adresse d'une leçon | Trouvée (200) | **« Introuvable » (404)**. Avec le contournement habituel, la page s'affiche, mais la réponse reste 404. | Trouvée (200) |
| Texte lisible si les scripts échouent | Oui | **Non** | Oui |
| Scripts d'une leçon, compressés | **0,6 ko** | 80,8 ko | 111,9 ko |
| Total d'une leçon, compressé | 1,5 ko | 81,2 ko | 113,7 ko |
| Quiz : refus, faux, juste, réussite enregistrée | Oui | Oui | Oui |
| Deux fabrications identiques | Oui | Oui | Oui |
| Paquets pour fabriquer, sans le contrôle des types | 305 (360 avec) | **81** | 139 |
| Failles connues (`npm audit`, 28 décembre 2026) | 5, dont 2 élevées ; **0** avec deux corrections imposées | **0** | **0** |

**D'où vient l'écart de poids ?** Surtout de React, pas d'Astro. Une page Astro plus complète, avec l'état de
l'onglet et les réglages, demande 1,6 ko de fichiers de scripts. La même avec Preact, un équivalent léger de
React, en demande 8,4, sans compter un script écrit dans la page.

**Essais faits seulement avec Astro :**

- **Sans réseau.** La leçon ouverte est gardée, le serveur est coupé, puis elle se rouvre et son quiz
  s'enregistre. L'accueil s'ouvre. Une leçon non gardée affiche « Connexion nécessaire ». Cet essai est simple :
  navigateur jamais fermé, une seule version du site, un seul cache, réseau demandé en premier. Il ne prouve pas
  nos règles de mise à jour (DEC-033).
- **Autre adresse de base.** Le site se fabrique pour `/SBLinuxApp/` ou pour `/`, sans trace de l'ancien chemin.
- **Règle du navigateur.** Le quiz marche quand la page n'accepte que les fichiers du site. **Avec Preact, le quiz
  est bloqué** : Astro écrit alors un script dans la page. Il faudrait autoriser ce script par son empreinte. Sans
  la règle, le quiz avec Preact marche.
- **Retour.** Le navigateur ressort la page gardée ; le choix du quiz est bien effacé. Terminal, position et
  focus : pas essayés.
- **Taille du texte.** Une taille gardée pour l'onglet s'applique sans déplacement visible de la page.
- **D'où vient l'élève.** Voir le tableau.
- **Failles connues.** Les cinq viennent d'un outil d'allègement d'images SVG, employé seulement pendant la
  fabrication. En imposant la version corrigée de deux paquets, il n'en reste aucune, et le site produit est
  identique au fichier près.
- **Types.** Aucune erreur avec TypeScript 6.0. L'outil de contrôle d'Astro refuse encore TypeScript 7.
- **Script dans une leçon.** **Astro le laisse passer** : un bouton ou un script écrit dans le texte arrive tel
  quel dans la page. Nos contrôles devront le refuser.

| Comment la leçon est ouverte | L'onglet sait encore d'où vient l'élève ? |
| --- | --- |
| Clic simple, puis rechargement | Oui |
| Lien « nouvel onglet » ordinaire | **Non** |
| Lien « nouvel onglet » relié à l'onglet de départ (`rel="opener"`) | Oui |
| Ctrl + clic | **Non**. La nouvelle page connaît seulement l'adresse de la page précédente. |

Le dernier cas ne dépend pas de l'outil : le navigateur décide. **Un autre moyen l'a résolu
ensuite pour Ctrl + clic, dans Chrome :** une petite note laissée par la page de départ
([DEC-060](hors-connexion-et-onglets.md)). Le menu du navigateur reste une limite acceptée.

**Limites de l'essai.** Un seul ordinateur, sous Windows, avec Chrome et un serveur local qui imite GitHub Pages.
TypeScript 6.0 pour A, 7.1 pour B et C. Leçons courtes, sans image ni terminal : les vraies pages seront plus
lourdes dans les trois cas. **Pas essayés :** Safari, Firefox, un téléphone, une mise à jour du site, le vrai
GitHub Pages, l'attente et l'échec pendant un changement de page. D'autres outils du même genre, comme Eleventy,
n'ont pas été essayés.

## La comparaison

| | A. Astro | B. Vite et React | C. React Router |
| --- | --- | --- | --- |
| **Pour** | Répond à DEC-030 sans contournement. Pages légères. Laisse le choix page par page. | Le plus connu. Peu de paquets. | Vraies pages et React partout. |
| **Contre** | Beaucoup de paquets pour fabriquer. Trois versions majeures entre décembre 2024 et juin 2026. Moins connu que React. | Contredit DEC-030. Rien à lire sans script. | Charge React sur chaque page. Écrit des scripts dans chaque page : notre règle du navigateur les bloquerait. |
| **Si l'outil disparaît** | Refaire l'habillage des pages. Leçons et règles gardées. | Refaire l'interface. | Refaire l'interface. |

**Choix : A.** B est écarté par une règle déjà acceptée. C fonctionne, mais impose React à toutes les pages :
il est écarté, car le mainteneur ne veut pas de React.

**Qui tient Astro ?** Le projet est libre, sous licence MIT. Son équipe a rejoint l'entreprise Cloudflare en
janvier 2026, qui annonce le garder ouvert à tous les hébergeurs. C'est un risque à suivre, pas un blocage.

**Coût.** Tous ces outils sont gratuits. Le vrai coût est l'entretien : les mises à jour, et le code hors
connexion écrit par nous.

## Les outils retenus

| Besoin | Outil retenu | Idée du cahier | Pourquoi |
| --- | --- | --- | --- |
| Fabriquer les pages | Astro 7, en fichiers fixes | Vite | Vite est dedans. |
| Écrire le code | TypeScript 6.0, réglage strict | TypeScript | Version 7 plus tard, quand les outils de contrôle l'acceptent. |
| Quiz, exercices, terminal | TypeScript et contrôles du navigateur, **sans React** | React, bibliothèque de composants | Peu d'écrans actifs ; focus et clavier déjà fixés par nos fiches. |
| Aspect | CSS avec les couleurs et tailles de DEC-058, **sans Tailwind** | Tailwind CSS | Peu de valeurs, écrites une fois. |
| Mouvement | CSS, **sans Motion** | Framer Motion ou Motion | Une seule coche animée. |
| Leçons et textes du site | Markdown pour les leçons ; fichiers de données vérifiés pour le quiz, les exercices et les textes de l'interface ; **sans MDX** | Markdown/MDX | MDX permet du code dans une leçon : plus difficile à relire. |
| Éditeur de code | **Aucun au lancement** | Monaco ou CodeMirror | Les exercices du lancement sont des champs et des choix (DEC-011). À comparer avec l'éditeur Device Tree. |
| Progression | IndexedDB, dans le navigateur | IndexedDB | Permet les transactions. |
| Réglages d'affichage, et note de passage vers un nouvel onglet (DEC-060) | localStorage | LocalStorage | Lus tout de suite, avant le premier affichage. |
| État de l'onglet | sessionStorage, et l'historique du navigateur pour l'origine de chaque page | — | Survit au changement de page et au rechargement. Une recherche retrouvée par Retour garde sa propre origine. À prouver. |
| Hors connexion | Un service worker écrit pour le projet, avec la liste des fichiers de chaque leçon produite à la fabrication | Service workers | Règles par leçon et par version (DEC-032, DEC-033). |
| Installation | Un manifeste écrit pour le projet | PWA | Quelques lignes déjà décrites (DEC-031, DEC-058). Son chemin suit le réglage d'adresse du site. |
| Recherche | Notre index, produit à la fabrication | — | Règles propres au projet (DEC-027). |
| Schémas | SVG faits pour le projet, **sans bibliothèque** | SVG, bibliothèques de diagrammes | Figures fixes (DEC-058). |
| Tests | Vitest pour les règles ; Playwright pour le navigateur, avec axe pour l'accessibilité | Vitest et Playwright | Axe trouve une partie des défauts, pas tous. |
| Règles d'écriture | ESLint et Prettier | — | Mêmes règles pour chaque contributeur. |
| Fabrication | Node 26, et npm avec versions exactes gardées | — | Node 26 est soutenu jusqu'en avril 2029. |
| Contrôles et mise en ligne | GitHub Actions et GitHub Pages | GitHub Actions, GitHub Pages | Déjà acceptés (DEC-001, DEC-046, DEC-056). |
| Failles connues | `npm audit`, et alertes de GitHub entre deux contrôles | Analyse automatisée | Source demandée par `OPS-001-F03`. |

**Quelques mots :** un **service worker** est un petit programme que le navigateur garde pour rouvrir le site sans
réseau. Un **paquet** est un morceau de code fait par d'autres. **MDX** mélange du texte et du code. **Axe**
cherche des défauts d'accessibilité.

**Playwright** essaie Chromium, Firefox et WebKit. WebKit ressemble à Safari, mais ne remplace pas un vrai iPhone.

**Écarts au cahier §10.1 :** React n'est pas retenu. Tailwind, Motion, MDX, la bibliothèque de composants, la
bibliothèque de diagrammes et l'éditeur de code ne le sont pas au lancement. Le plan du cahier « mettre en
place React, TypeScript et Vite » change donc aussi.

### Facile ou difficile à changer ensuite

| Facile | Difficile après le lancement |
| --- | --- |
| Tests, règles d'écriture, version de TypeScript ou de Node, aspect | **Adresse du site et des pages.** Changer de domaine ferait perdre l'accès à la progression, sauf export fait avant. À choisir avant la mise en ligne. |
| Ajouter un petit outil d'affichage sur une page, avec un accord | Forme des données gardées chez l'élève : il faut les convertir. Forme des leçons : 32 fichiers à reprendre. |
| Remplacer Astro : du travail pour nous, mais rien à changer chez l'élève | **Service worker :** une version défectueuse reste chez l'élève. Son adresse ne doit pas changer, et sa réparation doit être essayée. |

### Si un besoin change

- **Une partie active devient trop compliquée.** Simplifier d'abord son code. Si cela ne suffit pas, comparer
  de petits outils d'affichage, sans React, sur cette seule page. Preact ressemble à React, mais c'est un
  autre projet : l'employer demanderait un nouvel accord, avec une règle du navigateur adaptée.
- **Des comptes arrivent.** Les pages et les leçons ne sont pas à refaire. Il faudra ajouter la connexion et la
  synchronisation, un domaine propre (DEC-053) et ce service dans la règle du navigateur. Ses réponses ne seront
  jamais gardées hors connexion.
- **Astro ne convient plus.** Une nouvelle comparaison est faite, sans React. Les règles du quiz, du terminal,
  des points et de la sauvegarde doivent être écrites sans lui. Le contrôle des leçons, l'index et la liste hors
  connexion aussi.

## Règles à respecter

**Dans le code**

- **Chaque partie active** a un état, des règles testées sans navigateur et une fonction qui affiche.
- **Une leçon reste lisible** si les scripts échouent. Une phrase dit que le quiz et le terminal ont besoin de
  scripts.
- **Les réglages** sont lus par un petit fichier chargé avant l'affichage : la page ne change pas de taille sous
  les yeux de l'élève. Un choix non enregistré, gardé dans l'onglet, passe avant l'ancien choix enregistré. Il
  s'efface au rechargement, ou quand un choix plus récent est enregistré dans un autre onglet.
- **Le nom d'un passage** (`#…`) est écrit par l'auteur, pas tiré du titre : corriger un titre ne casse aucun lien
  (DEC-048).
- **Une adresse changée** garde une page à nous qui mène à la nouvelle, au même passage, sans piéger Retour, avec
  un lien visible (DEC-030).
- **Poids :** au plus 60 ko de scripts compressés pour une leçon avec quiz et terminal, scripts communs compris.
  Le service worker, l'index de recherche et tout ce qui est gardé à la première visite sont mesurés à part, sur
  le contenu réel. C'est un repère de départ, **pas une mesure**.

**Pour la sécurité**

- **Un contenu ne contient ni HTML, ni SVG avec script, ni lien autre qu'une adresse `https` ou une page du site**,
  même en brouillon (étendu des leçons à tous les contenus par DEC-060). Le contrôle est essayé avec un exemple faux qui doit être refusé.
- **Une règle en tête de chaque page**, avant tout script ou style, n'accepte que les fichiers du site, sans
  script ni style écrit dans la page :

  ```text
  default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self';
  connect-src 'self'; manifest-src 'self'; worker-src 'self'; object-src 'none';
  base-uri 'none'; form-action 'none'
  ```

  La dernière partie empêche aussi un formulaire d'envoyer les mots cherchés. **Limites :** GitHub Pages ne permet
  pas de choisir les en-têtes ; cette règle, écrite dans la page, n'empêche donc pas un autre site d'afficher le
  nôtre dans un cadre et ne couvre pas le service worker. Elle n'arrête pas un script piégé déjà placé dans nos
  fichiers. Sur `github.io`, les autres sites du même compte partagent le même stockage, et leurs fichiers sont
  acceptés aussi.
- **Liens.** L'origine passe d'une page à l'autre par une petite note, sans `rel="opener"`
  ([DEC-060](hors-connexion-et-onglets.md)). Tout lien vers un autre site porte `rel="noopener noreferrer"` : ce
  site ne reçoit pas l'adresse de la page quittée et n'a pas accès à son onglet (`EDU-001-F03`). Un contrôle
  refuse le contraire. Les mots cherchés restent après `#`, donc hors de l'adresse transmise. Un réglage
  (`same-origin`) donne l'adresse de la page précédente à nos pages seulement.
- **État de l'onglet.** Il ne garde que l'origine protégée, l'identifiant du lien quitté, la note de passage et un
  réglage non enregistré. Jamais de mot cherché, de
  réponse, de commande ni de progression. Une valeur inconnue est ignorée.
- **Versions exactes** dans le dépôt, empreinte de chaque paquet vérifiée. Aucun script lancé pendant
  l'installation (`OPS-001-F03`).
- **Deux corrections imposées**, `domutils` et `css-what`, notées avec leur raison. Essayer de les retirer à
  chaque mise à jour d'Astro.
- **`npm audit` couvre aussi les outils de fabrication.** Une faille élevée, critique ou de gravité inconnue
  bloque la livraison et une PR qui change des paquets, pas les autres PR. Une exception écrite de trois mois au
  plus reste possible (`OPS-001-F03`). Si la liste ne répond pas, le contrôle n'est pas vert.
- **La fabrication est isolée.** Un paquet peut agir pendant la fabrication, même sans script d'installation. Elle
  n'a donc aucun secret et ne peut que lire le dépôt. L'envoi est une étape séparée. Les statistiques d'usage
  d'Astro sont désactivées.

**Pour les licences.** L'outil d'images d'Astro, sharp, contient des parties sous LGPL. L'outil de style
lightningcss est sous MPL, et il est présent dans les trois essais. Ils servent à fabriquer et ne partent pas dans
le navigateur. L'accord donné se limite à cet usage (`OSS-001-F01`).

## À prouver au premier lot de code

Le premier lot se limite à **une leçon complète, avec quiz et terminal**, et à quelques pages d'essai sans vrai
cours : autres leçons, recherche, glossaire, étape de projet. Ces pages ne sont jamais publiées. Le lot doit
montrer ceci **avant** d'écrire les leçons suivantes (**précisé par DEC-062 :** la preuve emploie la leçon 8, et la
leçon témoin en plus) :

| À prouver | Tests | Si cela échoue |
| --- | --- | --- |
| **Mise à jour** avec deux onglets, interrompue, puis choisie, sans mélange de versions | TEST-CORE-001-24, 25, 34, 36 à 41, 45, 48, 52, 54 | Revoir le service worker, puis essayer Workbox. |
| **Leçon gardée**, navigateur fermé, puis rouverte sur un vrai iPhone et un vrai Android, dans l'onglet puis par l'icône | TEST-CORE-001-17, 29 | Même chose. |
| **Réparation** d'une version défectueuse déjà installée | TEST-CORE-001-47, 53, TEST-OSS-001-43 | Revoir le service worker. Pas de lancement tant que la réparation échoue. |
| **Liste des fichiers** d'une leçon, sans oubli | TEST-CORE-001-22, 26, 35 | Corriger la liste. |
| **D'où vient l'élève** : clic, Ctrl + clic, clic du milieu, rechargement, Retour, site installé ; menu du navigateur et stockage refusé dans la limite de DEC-060 | TEST-UI-001-09 à 11, 14 | Demander un accord pour changer la règle. |
| **Retour** : même endroit, focus sur le lien quitté, essai vide | TEST-CORE-001-03 | Rouvrir le choix d'Astro ou la règle. |
| **Réglage** appliqué sans saut, gardé dans l'onglet si l'écriture est refusée, oublié au rechargement | TEST-USER-001-53 | Si tout stockage est refusé, demander un accord sur `USER-001-F04`. |
| **Terminal et association** au clavier, sur la page traduite par le navigateur aussi | `LAB-001`, `EDU-002`, `I18N-001-F01` | Simplifier, puis comparer de petits outils sans React. |
| **Deux onglets** enregistrent la même réussite ; stockage refusé | `USER-001-F02`, `GAME-001-F02` | Revoir le stockage. |
| **Règle du navigateur et liens externes** sous Chrome, Firefox et Safari | TEST-UI-001-14, TEST-EDU-001-10, TEST-OPS-001-49 ; essai de blocage dans chaque navigateur à écrire | Corriger le code. Ne pas élargir la règle sans accord. |
| **Fabrication** sous Linux, dans GitHub Actions, sans script d'installation | `OPS-001-F01` | Revoir le paquet en cause. |
| **Poids** sous le repère | À écrire | Revoir le code, puis le repère. |

**Le vrai GitHub Pages** ne peut pas recevoir de leçon avant l'accord de mise en ligne (DEC-045). Les adresses
profondes et la réponse 404 seront essayées avec des pages neutres, dans le dépôt temporaire déjà prévu par
`OPS-001-F02`. La leçon elle-même est essayée en local. Si une page publiée ne répond pas « trouvée », corriger la
fabrication, puis rouvrir le choix d'Astro si cela ne suffit pas.

## Choix retenus (DEC-059)

Le mainteneur a accepté ces choix le 28 décembre 2026, avec un changement : **pas de React**, ni au
lancement ni comme solution de repli (confirmé avec DEC-060).

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Astro, pages fabriquées à l'avance ; **écart au cahier §10.1** | Vraies pages, légères, lisibles sans script. | React Router ; Vite et React seul, contraire à DEC-030. |
| Pas de React, ni de bibliothèque de composants au lancement ; **écart au cahier §10.1** | Décision du mainteneur. Peu de parties actives. Limite : chaque contrôle est écrit à la main. | React sur les pages actives. |
| TypeScript 6.0 plutôt que 7 | Les outils de contrôle n'acceptent pas encore la 7. | TypeScript 7 sans contrôle des pages. |
| CSS simple, sans Tailwind ni Motion ; **écart au cahier §10.1** | Peu de valeurs, une seule animation. | Tailwind. |
| Markdown et données vérifiées, textes du site compris, sans MDX ; HTML refusé dans une leçon, **ce qui étend DEC-047** ; **écart au cahier §10.1** | Aucun code dans une leçon. | MDX ; ou une courte liste de HTML permis. |
| Schémas SVG sans bibliothèque ; **écart au cahier §10.1** | Figures fixes, faites pour le projet. | Une bibliothèque de diagrammes. |
| Aucun éditeur de code au lancement ; **écart au cahier §10.1** | Aucun exercice du lancement n'en demande. | CodeMirror dès maintenant. |
| Index de recherche écrit pour le projet | Règles déjà fixées par DEC-027. | Une bibliothèque de recherche. |
| Service worker écrit pour le projet | Règles par leçon. Limite : plus de tests à notre charge. | Workbox, entier ou en partie. Écarté en lisant nos règles, **pas par un essai**. |
| IndexedDB pour la progression, localStorage pour les réglages, sessionStorage pour l'onglet | Chacun répond à un besoin différent. | localStorage pour tout. |
| Demander au navigateur de garder les données plus longtemps, après une première réussite enregistrée, jamais à l'arrivée ; **précise `USER-001-F02` et `CORE-001-F03`** | Peut éviter un effacement, sans garantie. Certains navigateurs affichent une question. Un refus ne change rien. | Ne rien demander. |
| Vitest, Playwright, axe, ESLint et Prettier | Outils courants. | Moins d'outils, plus de contrôles à la main. |
| Node 26 et npm ; `npm audit` et alertes de GitHub | Longue durée ; une seule source de failles. | pnpm ; Node 24. |
| Deux paquets corrigés imposés à Astro | Aucune faille signalée au 28 décembre 2026. | Accepter ces failles par écrit. |
| Outils sous LGPL et MPL acceptés, pour la fabrication seulement | Ils n'arrivent pas chez l'élève. | Chercher d'autres outils. |
| Règle du navigateur ci-dessus dans chaque page | Limite les dégâts d'une erreur : script écrit dans la page ou venu d'un autre domaine. | Pas de règle. |
| Phrase affichée si les scripts échouent | L'élève comprend pourquoi le quiz ne répond pas. | Rien. |
| **Remplacé par une note (DEC-060).** Liens « nouvel onglet » du site reliés à l'onglet de départ, pour garder l'origine ; jamais pour un autre site | Seul essai réussi avec un nouvel onglet. Limite : Ctrl + clic n'est pas résolu. | Changer la règle de « Reprendre » (DEC-026 à DEC-028). |
| 60 ko de scripts compressés au plus par leçon ; **précise NFR-01** | Un repère clair dès le début. | Pas de limite. |
| Si Astro échoue aux preuves, nouvelle comparaison sans React | Suite de « pas de React ». Confirmé par DEC-060. | React Router comme repli. |
| Premier lot limité à une leçon complète et à des pages d'essai, pour prouver le tableau ci-dessus | Un mauvais choix se voit avant d'écrire 32 leçons. | Tout construire, puis essayer. |
| Pages neutres pour essayer les adresses et le 404 dans le dépôt temporaire ; **étend DEC-056** | Seul moyen d'essayer le vrai GitHub Pages sans publier de cours. | Attendre le lancement. |
| Fichiers sensibles ajoutés avec le premier code (liste dans la passation) ; **étend DEC-043** | Ils décident du code installé et des protections. | Les relire comme un fichier ordinaire. |

## Relectures

Avis d'agents spécialisés, sans relecture humaine.

| Profil | Constat principal | Traitement |
| --- | --- | --- |
| `ela-architecture` | **Bloquant :** « rien à refaire » avec des comptes est faux. | Corrigé ; tableau « facile ou difficile » ajouté. |
| `ela-frontend` | **Bloquant :** un état doit survivre d'une page à l'autre. Poids dû à React. | Corrigé ; essais de l'onglet et de Preact ajoutés. |
| `ela-pwa` | **Bloquant :** une leçon ne peut pas être essayée sur le vrai GitHub Pages. Réparation oubliée. | Pages neutres ; preuves complétées. |
| `ela-securite-plateforme` | HTML des leçons, règle du navigateur et corrections imposées incomplets. | Essayés ou précisés. |
| `ela-exigences` | **Bloquant :** même constat sur l'état de l'onglet. Renvois et choix manquants ; premier lot trop petit pour ses tests. | Tableaux complétés ; pages d'essai ajoutées. |

Contre-relecture : cinq avis favorables, sans point bloquant. Leurs dernières corrections sont reprises, sans
nouvelle relecture.

## Passation

- **Architecture (document suivant) :** parties du code, dossiers, contrats, erreurs, sécurité et déploiement. Y
  traiter aussi : un service worker installé n'est pas forcément la version affichée ; un cache par version, à un
  nom propre au projet ; « Disponible » seulement après relecture du cache ; le numéro de version en bas de page,
  qui change toutes les pages à chaque livraison ; délais d'attente et résultats tardifs (`UI-001-F03`) ; pluriels
  et langue inventée (`I18N-001-F01`) ; fiches de crédit (`OSS-001-F01`).
- **Phase documentaire 5 (données), faite (DEC-061) :** forme des leçons, du quiz, du catalogue et de la sauvegarde ;
  taille maximale de 10 Mo (`USER-001-F03`). Le paquet `yaml` s'ajoute aux outils de fabrication, jamais au navigateur.
- **Report de DEC-059 :** fait dans les fiches du lancement (liste dans l'[audit](../00_PROJECT_AUDIT.md)).
  Les commandes, le dossier produit et la partie « Lancer le site » viennent avec le premier code
  (`OPS-001-F01`, `OPS-001-F02`, `OSS-001-F03`).
- **Fichiers sensibles à prévoir** avec le premier code : `package.json`, `package-lock.json`, `.npmrc`, les
  réglages d'Astro et des outils de test et d'écriture, le modèle de page qui contient la règle du navigateur, le
  service worker et les contrôles des leçons (`OSS-001-F02`). Leur ajout est accepté (DEC-059) ; la liste est
  dans `OSS-001-F02`.

## Sources

Consultées le 28 décembre 2026. Versions de l'essai : Astro 7.5.3, Vite 8.4.6, React 19.3.1, React Router 8.5.5,
TypeScript 6.0.3 et 7.1.2, `@astrojs/check` 0.9.12, sharp 0.35.6, `domutils` 4.1.2, `css-what` 8.1.0, Node 24.24.0
et 26.15.1.

- [Astro, configuration](https://docs.astro.build/en/reference/configuration-reference/) et
  [GitHub Pages](https://docs.astro.build/en/guides/deploy/github/) : fichiers fixes et adresse de base.
- [Astro rejoint Cloudflare](https://astro.build/blog/joining-cloudflare/) : licence et hébergeurs, annonce de
  l'équipe.
- [npm, versions d'Astro](https://www.npmjs.com/package/astro?activeTab=versions) : 5.0 en décembre 2024, 6.0 en
  mars 2026, 7.0 en juin 2026.
- [Node.js, versions](https://nodejs.org/en/about/previous-releases) et
  [calendrier](https://github.com/nodejs/Release/blob/main/schedule.json) : fin de Node 26 en avril 2029.
- [MDN, IndexedDB](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Basic_Terminology) :
  transactions et onglets.
- [MDN, `localStorage`](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API) : lecture immédiate, qui
  bloque la page pendant ce temps.
