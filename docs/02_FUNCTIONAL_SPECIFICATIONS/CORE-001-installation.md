# CORE-001-F02 — Retrouver le site depuis son appareil

**Règles acceptées, non développées · MVP · Must.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §9.5](../Cahier_de_charge.md) ·
[Décisions](../00_PROJECT_AUDIT.md) · [Adresses](CORE-001-adresses.md).

**CORE-001-US02.** En tant qu'apprenant, je veux ajouter le site à mon téléphone ou à mon
ordinateur pour le retrouver facilement, sans perdre mes acquis ni être obligé de l'installer.

**Objectif pédagogique.** Revenir à sa formation sans confondre une icône, une sauvegarde
de progression et des cours disponibles sans réseau. L'installation n'est pas une réussite
de cours et ne rapporte aucun point.

**Périmètre.** Ajout par le navigateur, identité et présentation du site installé, ouverture
depuis l'icône et aide en cas d'échec. Le choix des pages gardées relève de `CORE-001-F03` ;
leur remplacement et la récupération après mise à jour, de `F04`. Aucun manifeste, icône,
service worker ni code applicatif n'est créé dans ce lot documentaire.

**Entrée.** L'élève ouvre volontairement l'aide « Installer le site ». Aucun compte ni acquis
préalable. Pour un ajout neuf, le réseau et un navigateur qui propose cette fonction peuvent
être nécessaires. L'aide reste lisible quand sa page est déjà disponible hors connexion.
Le stockage indisponible n'interdit pas la lecture ni l'accès à cette aide.

Le mainteneur a validé les adresses sous DEC-030 et les choix de ce lot sous DEC-031.
Le domaine et l'architecture restent à décider. Les alternatives écartées sont conservées
en fin de document ; cette validation n'est pas une recette sur le produit.

## Ce que l'élève lit avant l'ajout

> Vous pouvez ajouter le site à votre appareil pour le retrouver depuis une icône.
> Vous pouvez aussi continuer dans votre navigateur, sans rien installer.
>
> L'icône ne garantit pas que les cours sont disponibles sans connexion.
> Selon votre navigateur, l'application et l'onglet peuvent avoir des progressions et
> des cours enregistrés séparément.
>
> Avant d'aller à l'accueil, terminez votre quiz ou exercice : quitter la page remet
> l'essai au départ.
>
> Si vous avez déjà des acquis et que l'export est proposé, exportez votre sauvegarde depuis
> « Sauvegarde » sur l'accueil, dans la fenêtre où ils sont visibles. Après l'ajout, ouvrez l'icône et
> importez ce fichier si vos acquis n'y figurent pas. Rien n'est transféré automatiquement.

Le texte précède toute action d'installation et toute procédure manuelle. L'élève peut
continuer sans exporter. L'export et l'import suivent
[USER-001-F03](USER-001-export-import.md), notamment le résumé et la confirmation avant ajout.
Un fichier d'export ne contient ni les leçons hors ligne, ni les préférences, ni le travail
d'un quiz ou exercice en cours.
L'aide ne fait pas quitter la page : aller ensuite à l'accueil reste une navigation ordinaire,
qui remet un essai au départ. Aucun départ n'est provoqué pour imposer un export.
Le volet n'ajoute pas de lien vers l'accueil ni de commande d'export : les commandes
habituelles du site restent disponibles après lecture de l'avertissement.

## Ajouter sans interrompre la leçon

**Accès retenu.** En bas de chaque page, un volet repliable « Installer le site », sans page
ni adresse supplémentaires. Il s'ouvre dans la page, sans changer l'adresse ou l'historique,
ni effacer les réponses, commandes ou champs de recherche. Il reste fermé tant que l'élève
ne l'ouvre pas : pas de bannière répétée, de fenêtre automatique ou d'invitation après un score.

| Situation | Dans le volet |
| --- | --- |
| Le navigateur rend une demande d'installation disponible | Bouton « Installer avec ce navigateur », seulement tant que l'action peut être demandée. Un appui déclenche sa demande native, jamais un téléchargement fourni par le site. |
| Demande non disponible ou état inconnu | Pas de bouton inactif ni de faux refus. Les procédures manuelles restent lisibles : « L'ajout dépend de votre navigateur et de votre appareil. » |
| Site ouvert dans une fenêtre d'application reconnue | « Vous utilisez le site dans une fenêtre d'application. » L'aide et les conseils de sauvegarde restent présents ; pas d'affirmation sur les autres navigateurs ou profils. |
| Demande annulée ou refusée | Retour à la page intacte, sans reproche ni nouvelle demande automatique. L'aide manuelle reste disponible. |
| La demande échoue ou n'est plus disponible après l'affichage du bouton | « L'ajout n'a pas pu être demandé. Utilisez le menu de votre navigateur ou continuez ici. » Aucun acquis modifié. |
| Le navigateur confirme l'ajout | « Ajout confirmé par le navigateur. Ouvrez l'icône sur votre appareil pour vérifier. » Le site ne prétend pas avoir vérifié l'ouverture ou le cache. |
| Le site ne peut pas observer l'issue, notamment par le menu du navigateur | « Suivez les étapes de votre navigateur, puis ouvrez l'icône pour vérifier. » Pas de message « installé » déduit d'un simple appui. |

L'absence d'une action ou d'un signal ne prouve ni un refus ni une installation existante.
L'apparition tardive d'une action ne déplace pas le focus et n'est pas annoncée automatiquement.
Après annulation, une nouvelle demande n'est possible que sur un nouvel appui et si le
navigateur la rend à nouveau disponible. Le site ne garde aucun historique d'installation.

### Procédures manuelles

L'élève choisit une rubrique ; aucun appareil n'est déduit de façon obligatoire.
Les explications sont originales, en français, lisibles sans ouvrir un site externe.
Les noms de menus ci-dessous sont des repères à vérifier sur les versions essayées.

| Rubrique | Ce que l'aide explique |
| --- | --- |
| Android, Chrome | Ouvrir le menu du navigateur, chercher l'ajout ou l'installation, puis confirmer. Distinguer « Installer » d'un simple raccourci qui rouvre un onglet. |
| iPhone ou iPad, Safari | Ouvrir le menu de partage, choisir l'ajout sur l'écran d'accueil ; activer « Ouvrir comme app web » si cette option est proposée, puis ajouter. |
| Ordinateur | Chercher l'action d'installation dans le menu ou la barre d'adresse de Chrome ou Edge, ou l'ajout au Dock dans Safari quand il est proposé. |
| Aucune commande disponible, navigateur intégré à une autre application, appareil administré | Continuer sur le site, utiliser un favori ou ouvrir l'adresse dans un navigateur habituel. Ne pas demander d'extension, de fichier à installer, de changement de réglage de sécurité ni de contournement d'une restriction. |

Les détails changent avec les navigateurs : la version essayée et la date de vérification
accompagnent chaque procédure avant publication. Un favori reste une solution valable,
mais n'est pas annoncé comme une installation. L'aide ne demande aucune permission de
notification, de localisation, de caméra ou d'accès étendu aux fichiers.

## Identité et données publiques du manifeste

Ces informations décrivent le site, pas l'élève. Toutes les pages publiées renvoient au
même manifeste et aux mêmes icônes du projet. Les adresses sont construites à partir du
chemin de publication unique, sans recopier le chemin de la leçon qui lance l'ajout.

| Information | Choix retenu et résultat attendu |
| --- | --- |
| Nom et nom court | « Embedded Linux Academy » et « Linux Academy », en français pour la langue déclarée de l'interface. Le nom court reste reconnaissable si le système le tronque. |
| Identité (`id`) | Une identité explicite, distincte des identifiants de cours, dont l'URL résolue est la racine configurée du site, avec barre finale : par exemple `https://sterlingbosco.github.io/SBLinuxApp/`. Elle ne dépend ni d'une leçon ni d'un numéro de version. Ne pas utiliser une valeur relative qui se résoudrait à la racine du compte par erreur. |
| Ouverture déclarée (`start_url`) | L'accueil dans ce même chemin, sans recherche, passage, identifiant personnel ou marque de suivi. « Reprendre » y suit USER-001-F01. |
| Périmètre de navigation (`scope`) | Le chemin du site avec sa barre finale : `/SBLinuxApp/` sur Pages, `/` sur un domaine consacré au projet. Il ne couvre pas les autres dépôts du compte. Ce périmètre ne sépare pas le stockage entre sites de même origine et n'est pas une protection d'accès. |
| Présentation | Fenêtre autonome (`standalone`) si le navigateur la prend en charge ; sinon, son repli normal. Pas de plein écran imposé ni de verrouillage d'orientation. Navigation interne utilisable sans barre d'adresse. |
| Icônes | Images originales ou réutilisables avec droits connus, servies par le site, dont des PNG de 192 et 512 pixels. Symbole reconnaissable sur fond clair ou sombre, sans texte de cours ni information personnelle. Pas de déclaration d'icône adaptée au recadrage sans l'avoir conçue et vérifiée ainsi. |
| Couleurs et langue | Cohérentes avec l'interface en français ; fond d'ouverture blanc, barre de l'application bleue et signe du site selon l'[identité visuelle](../03_UX_UI/identite-visuelle.md) (DEC-058). Elles ne portent pas seules une information. |

Le manifeste, ses icônes et l'accueil doivent se charger sous `https` sur l'hébergement réel.
Les essais locaux autorisés par les navigateurs ne remplacent pas ce contrôle.
Une publication est refusée si ces données sont invalides, si une ressource manque, si
l'ouverture sort du chemin prévu, si l'identité change sans migration documentée ou si une
adresse contient des données propres à l'élève. Corriger le titre ou l'icône ne change pas
l'identité. La mise à jour effective de ces éléments dépend aussi du navigateur.
L'identité du déploiement publié est conservée dans le dépôt comme valeur de référence
pour le contrôle des changements.

## Ouvrir l'icône et retrouver ses acquis

| Situation | Résultat attendu |
| --- | --- |
| Nouvelle ouverture qui suit l'adresse de démarrage déclarée | Accueil du site, images et liens corrects dans le chemin publié ; ni racine du compte ni leçon utilisée lors de l'ajout par erreur. |
| Le système restaure une fenêtre ou transmet une adresse de leçon | Ne pas forcer un détour par l'accueil. Appliquer F01 à l'adresse reçue. L'état d'un essai rechargé suit EDU-002 ; sa présence avant fermeture ne garantit pas sa conservation. |
| Même stockage que le navigateur d'origine | Acquis et préférences déjà enregistrés restent visibles ; l'installation ne les réécrit pas et n'ajoute ni point ni badge. |
| Stockage distinct | Première visite normale, avec le lien d'import prévu par USER-001-F01. L'aide explique qu'il faut revenir à la fenêtre d'origine pour exporter ; elle ne prétend pas retrouver ou détecter cet autre stockage. |
| Lecture ou écriture du stockage refusée, données illisibles ou format plus récent | Messages et protections de USER-001-F02 inchangés. Installer ou réinstaller n'est jamais proposé comme moyen de réparer la progression. |
| Cours non gardé dans ce contexte, réseau coupé | Besoin de connexion expliqué si la page d'accueil ou d'erreur est disponible ; sinon, erreur du navigateur. Pas de promesse « prêt hors ligne » fondée sur l'icône. |
| Pages gardées dans le contexte de l'application | Elles suivent F03 et F04, comme dans un onglet : contenu absent, retrait connu et reprise après mise à jour compris. |
| Lien externe ou « nouvel onglet » de recherche, glossaire ou projet | Le navigateur peut ouvrir une autre fenêtre. Garder les règles d'origine et de « Reprendre » de ces lots ; ne pas remplacer une ouverture protégée par un départ de l'essai courant. |

**Pas de synchronisation implicite.** Si deux contextes ne partagent pas le stockage, une
réussite dans l'un ne met pas l'autre à jour. Exporter puis importer réunit les acquis sans
les retirer ; refaire la manipulation en sens inverse si nécessaire. Le cours hors ligne doit
être gardé dans le contexte où il sera lu. Les préférences peuvent aussi être à régler à nouveau.

**Retirer l'icône.** La suppression passe par le navigateur ou le système, pas par un bouton
du site. L'aide conseille d'exporter avant toute désinstallation ou suppression de données :
elles peuvent effacer la progression et les cours gardés. Une réinstallation ne garantit pas
leur retour. Le site ne les efface pas lui-même à cette occasion.

**Changer d'adresse.** Selon F01, un changement de domaine exige un export avant de perdre
l'accès à l'ancien, puis une nouvelle installation et un import. Un changement de chemin sur
la même origine peut casser l'ouverture et le cache sans supprimer les acquis du stockage
partagé : ne pas affirmer qu'ils ont disparu. Une migration d'installation doit être décrite
et essayée avant le déplacement ; aucune bascule automatique n'est promise ici.
Avec l'identité retenue, changer le chemin change aussi l'identité résolue : le navigateur
peut donc proposer une autre application, et non la mise à jour de celle déjà présente.

## Clavier, lecteur d'écran et petit écran

- Le volet a un nom et un état ouvert/fermé perceptibles. Entrée ou Espace l'ouvre ; Tab
  permet d'atteindre ses commandes et d'en sortir. Pas de fenêtre modale ni de piège de focus.
- L'ouvrir ou le fermer garde le focus sur sa commande et ne lit pas automatiquement tout
  le guide. Si une commande intérieure doit disparaître, replacer d'abord le focus sur la
  commande du volet ; sinon, ne pas le déplacer lors d'un changement d'état.
- Une issue observable est écrite et annoncée une fois. Après fermeture du dialogue natif,
  le focus revient au bouton qui l'a demandé s'il existe encore, sinon à la commande du volet.
  Les interfaces du navigateur et du système sont vérifiées sur appareil, pas simulées par le site.
- À 360 px et en taille « Très grande », procédures et actions passent à la ligne sans
  défilement horizontal de page. Aucun pictogramme, survol ou geste n'est l'unique explication.

## Recette future

`CORE-001` → `CORE-001-F02` → `CORE-001-US02`. Critère de la WBS et de l'audit :
retrouver une leçon et ses acquis après fermeture, puis sans réseau après sa mise en cache.
La partie hors ligne se termine avec F03 ; une icône seule ne satisfait pas ce critère.
**Aucun cas ci-dessous n'est développé ni exécuté sur le produit.**

Pour chaque essai réel, noter appareil, système, navigateur et versions, date, adresse,
contexte d'ouverture, état du stockage et du cache. Matrice retenue avant publication :
Chrome sur Android ; Safari sur iPhone et iPad ; Edge sur Windows ; Safari sur macOS ;
un navigateur sans action d'installation disponible pour vérifier le repli, par exemple
Firefox selon la version essayée. Les émulations servent à préparer, pas à valider l'ajout
au système. Cette liste est un minimum de recette retenu, pas une compatibilité déjà prouvée.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| CORE-001-T05 : déclarer l'installation | TEST-CORE-001-09 | Site d'essai sous `/SBLinuxApp/`, puis à la racine d'un domaine d'essai → lire le manifeste depuis l'accueil et une leçon profonde → dans chaque déploiement, même identité résolue depuis les deux pages ; les identités des deux origines sont distinctes. Accueil dans le bon chemin, périmètre et icônes corrects, aucune donnée d'élève dans ces adresses. Refaire sur le déploiement réel avant lancement. |
| CORE-001-T05 | TEST-CORE-001-10 | Un défaut à la fois : manifeste invalide, icône absente, accueil hors périmètre, identité modifiée sans migration documentée, donnée personnelle dans l'adresse de démarrage → contrôler la publication → refus qui nomme le défaut. Manifeste valide sans demande native disponible → pas de faux message d'échec d'installation. |
| CORE-001-T06 : proposer l'ajout sans interruption | TEST-CORE-001-11 | Leçon et exercice commencés → ouvrir puis fermer le volet, sans installer → même adresse, historique, réponses et commandes. L'avertissement de remise au départ en quittant la page est visible dans l'aide avant toute action d'installation ou procédure manuelle ; aucun lien vers l'accueil ne provoque de départ depuis ce volet. Aucun écran d'installation avant un appui volontaire. Demande disponible après ouverture de la page → action utilisable sans rechargement, sans déplacement de focus ni annonce automatique. |
| CORE-001-T06 | TEST-CORE-001-12 | Demande native disponible → l'ouvrir, annuler ; nouvelle disponibilité, refuser ou provoquer son échec → page et acquis intacts, focus restauré, aucune relance automatique, aide encore lisible. Action devenue indisponible → message utile, pas de bouton mensonger. |
| CORE-001-T06 | TEST-CORE-001-13 | Chaque navigateur de la matrice → suivre sa procédure, puis ouvrir l'icône → noter application ou simple raccourci et comportement obtenu. Confirmation non observable → aucun « installé » inventé. Sans commande, en navigation privée ou sous restriction administrative → continuer par le site ou un favori, sans contournement demandé. |
| CORE-001-T07 : ouvrir le site installé | TEST-CORE-001-14 | Ajout lancé depuis une leçon → nouvelle ouverture suivant le démarrage déclaré → accueil du projet et liens corrects, pas racine du compte. Si le système restaure une page ou fournit une adresse directe → page demandée, sans détour forcé ; navigation interne possible sans barre d'adresse. |
| CORE-001-T07 | TEST-CORE-001-15 | 7 leçons acquises → installation dans un environnement à stockage partagé, puis dans un environnement à stockage distinct → avertissement visible avant les deux procédures ; dans le premier, 7 acquis ; dans le second, première visite sans fausse perte annoncée. Exporter dans le contexte d'origine puis importer dans l'application → 7 acquis, sans doublon au réimport, contexte d'origine inchangé. Nouvelle réussite dans un stockage distinct → aucun changement dans l'autre sans transfert inverse. |
| CORE-001-T07 | TEST-CORE-001-16 | Réussite enregistrée, puis lecture ou écriture refusée ; autre essai, format plus récent → ouvrir par l'icône → protections USER-001-F02, aucun écrasement et aucune demande de réinstallation pour réparer. |
| CORE-001-T08 : distinguer installation et hors-ligne | TEST-CORE-001-17 | À exécuter avec F03. Icône présente, aucune leçon gardée dans ce contexte, réseau coupé → pas de promesse de cours disponible. Garder ensuite l'accueil nécessaire au démarrage et une leçon dans ce contexte, fermer et couper le réseau → ouverture par l'icône, accueil, leçon et acquis accessibles. Stockage distinct : un cache présent dans l'onglet seul ne suffit pas. |
| CORE-001-T07 | TEST-CORE-001-18 | Application avec acquis → exporter avant de la retirer, la réinstaller avec puis sans données locales conservées → pas de promesse de restauration automatique ; si nécessaire, import du fichier et aucun acquis ajouté deux fois. Corriger seulement nom ou icône → identité inchangée, aucune réinstallation imposée par le site ; noter le délai d'affichage propre au navigateur. |
| CORE-001-T07 | TEST-CORE-001-19 | Deux origines d'essai : exporter sur l'ancienne, ajouter la nouvelle et importer → acquis réunis sans transfert automatique ni copie du cache. Déplacement de chemin à origine inchangée → nouvelle identité résolue avec la règle retenue ; constater l'ancienne ouverture cassée ou redirigée selon migration documentée, sans conclure que les acquis du stockage partagé ont disparu. |
| CORE-001-T06 | TEST-CORE-001-20 | Clavier et lecteur d'écran, 360 px, taille « Très grande » → ouvrir/fermer le volet, parcourir chaque guide, lancer puis annuler le dialogue natif → commandes nommées, sortie possible, focus restauré, annonce unique et page non élargie. Depuis un exercice dans l'application, ouvrir recherche ou glossaire en nouvel onglet → essai intact au retour et « Reprendre » inchangé selon ces lots. |

## Décisions et arbitrages

**Déjà fixé :** MVP invité et statique (DEC-001), progression locale et export/import sans
synchronisation automatique (DEC-018 et DEC-019), conditions des réussites et des récompenses.
L'installation et le hors-ligne sont demandés par le cahier ; les choix d'installation
ci-dessous sont acceptés sous DEC-031. Le cycle de cache relève de F03.
DEC-003 reste ouverte : aucun framework, stockage ou outil PWA n'est choisi ici.

| Choix retenu (DEC-031) | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Ajout facultatif, volet discret en bas de page | Ne pas interrompre une leçon et ne pas créer une page de plus. | Page dédiée ou invitation dès l'accueil. |
| Demande native seulement sur appui et si disponible ; guide manuel sinon | Ne pas annoncer une capacité absente. | Guide manuel seul, sans bouton d'installation du site. |
| Accueil comme démarrage déclaré | Même entrée depuis toutes les leçons ; « Reprendre » reste explicite. | Déclarer la leçon depuis laquelle l'ajout est lancé. |
| Identité explicite stable, périmètre limité au chemin du site | Ne pas créer une application par leçon ou couvrir d'autres projets. | Laisser le navigateur déduire ces valeurs. |
| Fenêtre autonome, avec repli du navigateur | Garder une navigation utilisable sans imposer le plein écran. | Ouvrir toujours dans un onglet ordinaire. |
| Avertissement avant ajout et transfert manuel si stockages distincts | Ne pas faire croire à une perte ou à une synchronisation. | N'expliquer le transfert qu'au premier écran vide. |
| Noms et matrice de recette ci-dessus | Rendre le livrable vérifiable avant publication. | Autres noms et périmètre de compatibilité, à déclarer. |

## Revue et passation

Profils consultés en lecture seule : `ela-pwa`, `ela-progression-locale`,
`ela-accessibilite`, `ela-ci-pages`, `ela-securite-plateforme` et `ela-exigences`.
La revue a fait préciser l'avertissement avant de quitter un essai, l'identité propre à
chaque déploiement, sa valeur de référence et l'accueil nécessaire au démarrage hors ligne.
Ces avis ne valent pas recette. La validation du mainteneur sous DEC-031 ne remplace pas
les essais sur appareils.

- **`CORE-001-F03` :** décrire ce qui est disponible après la première visite dans chaque
  contexte ; rendre aussi l'accueil de démarrage accessible hors ligne, pas seulement la
  leçon. Vérifier les leçons hors ligne et les retraits connus. Exécuter le cas 17.
- **`CORE-001-F04` :** mise à jour sans effacement, ancienne application avec nouveau format,
  démarrage après déplacement d'adresse ; pas de désinstallation comme remède.
- **`USER-001` :** conserver les messages et l'import de première visite ; une application à
  stockage distinct est un contexte supplémentaire, pas une synchronisation.
- **`UI-001` :** volet, noms, icônes, navigation sans commandes du navigateur et focus.
- **`OPS-001` et DEC-003 :** vérifier manifeste et ressources dans les fichiers publiés,
  puis l'installation sous l'adresse réelle. Prouver aussi les ouvertures en nouvel onglet
  sans perdre l'origine de consultation prévue par recherche, glossaire et projets.

**Suite :** `CORE-001-F03`, cycle de cache.

## Références de conception

Documentation consultée le 27 décembre 2026, pas essais du produit. Les aides de navigateurs
évoluent : noter leurs versions réelles à la recette. Les explications ci-dessus sont originales ;
ces liens ne changent pas la liste des ressources pédagogiques du catalogue.

- [W3C, Web Application Manifest](https://www.w3.org/TR/appmanifest/) :
  identité, démarrage et périmètre ; [MDN, installation](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable)
  et [résolution de l'identité](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/id).
- [Google, Chrome sur Android](https://support.google.com/chrome/answer/9658361?co=GENIE.Platform%3DAndroid&hl=fr),
  [Microsoft, installation dans Edge](https://support.microsoft.com/fr-fr/edge/install-manage-or-uninstall-apps-in-microsoft-edge),
  [Apple, iPhone](https://support.apple.com/fr-fr/guide/iphone/iphea86e5236/ios) et
  [iPad](https://support.apple.com/fr-fr/guide/ipad/ipad8f1f7a29/ipados).
- [WebKit, applications ajoutées au Dock dans Safari 17](https://webkit.org/blog/14205/news-from-wwdc23-webkit-features-in-safari-17-beta/) :
  les autres stockages locaux ne sont pas copiés depuis Safari ; [isolation des applications
  d'écran d'accueil](https://webkit.org/tracking-prevention/), rubrique « Home Screen Web Application
  Domain Exempt From ITP ». Ne pas extrapoler ces comportements à tous les navigateurs et versions.
