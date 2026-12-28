# CORE-001-F01 — Ouvrir chaque page par son adresse

**Règles acceptées, non développées · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §10](../Cahier_de_charge.md) · [Catalogue](EDU-001-catalogue.md) ·
[Recherche](EDU-003-recherche.md) · [Sauvegarde](USER-001-sauvegarde-locale.md).

**CORE-001-US01.** En tant que formateur, je veux envoyer l'adresse d'une leçon à mes élèves, pour
qu'ils arrivent directement dessus, puissent la recharger et la retrouver plus tard.

**Périmètre.** Ce lot fixe les adresses des pages, ce qui se passe quand on les ouvre, recharge ou
quitte, et le réglage du chemin où le site est publié. L'installation relève de `CORE-001-F02`, le
cache de `F03`, la mise à jour de `F04`. L'aspect de la navigation relève de `UI-001`.

## Exemple

Une formatrice copie l'adresse de la leçon « Du capteur à l'écran » :

> `https://sterlingbosco.github.io/SBLinuxApp/lecons/intro-chemin-temperature/`

Un élève l'ouvre sur son téléphone, sans être passé par l'accueil. La leçon s'affiche. Il la recharge :
même page. Six mois plus tard, le titre a changé et la leçon est dans un autre module. L'adresse mène
toujours à elle.

## Les adresses du lancement

Elles s'ajoutent toutes à l'adresse du site, appelée ici « racine ».

| Page | Adresse après la racine |
| --- | --- |
| Accueil, ou sa partie « Sauvegarde » | rien, `#sauvegarde` |
| Parcours | `parcours/` |
| Plan d'un parcours, ou d'un de ses modules | `parcours/<id>/`, `parcours/<id>/#<id du module>` |
| Leçon, ou un de ses passages | `lecons/<id>/`, `lecons/<id>/#<passage>` |
| Projet et ses étapes | `projets/<id>/`, `projets/<id>/<id de l'étape>/` |
| Recherche | `recherche/`, les mots cherchés étant placés après `#` |
| Glossaire, ou une notion | `glossaire/`, `glossaire/#<id>` |
| Ressources, ou une fiche | `ressources/`, `ressources/#<id>` |
| « Comment gagner des points ? » | `points/` |

- **L'identifiant, pas le titre.** L'adresse vient de l'identifiant stable. Corriger un titre ne la
  change pas.
- **La leçon n'est pas rangée sous son parcours.** La déplacer ne casse donc aucun lien.
- **Écriture.** Lettres minuscules sans accent, chiffres et tirets, 60 caractères au plus par
  identifiant. L'hébergeur distingue majuscules et minuscules.
- **Barre finale.** Avec ou sans elle, la même page s'ouvre.
- **Passages du site.** Le quiz, l'exercice, la production d'un projet et les lettres du glossaire ont
  un nom réservé. Aucun passage d'auteur ni aucune notion ne peut le prendre.
- **Page de recherche.** Ce qui suit `#` y est réservé aux mots cherchés. Aucun lien interne à cette
  page ne les remplace.
- **Rien de personnel.** Une adresse ne contient ni réponse, ni score, ni progression, et ne dit pas
  d'où vient l'élève. Seuls les mots d'une recherche y figurent, après `#`, partie que le navigateur
  n'envoie pas à l'hébergeur (DEC-027). L'hébergeur voit la page demandée et l'adresse réseau.
- **Texte reçu dans une adresse.** Après `#`, il sert seulement à trouver un passage, une notion, une
  fiche ou une recherche connus de la page. Il n'est jamais interprété comme du code et ne choisit
  jamais un site ou un fichier à ouvrir. Seuls les mots d'une recherche sont affichés, comme du texte
  (DEC-027).
- **Ajouts d'autres services.** Une messagerie ajoute parfois du texte après `?`. La page s'ouvre
  quand même. Ce texte n'est ni affiché, ni enregistré par le site, ni repris dans ses liens.
- **Langue.** Les pages françaises n'ont pas de préfixe. Une version anglaise aurait ses adresses sous
  `en/`, avec les mêmes identifiants.

## Ouvrir, recharger, revenir

| Action | Résultat |
| --- | --- |
| Ouvrir une adresse, sans être passé par l'accueil | La page demandée, avec son en-tête et, pour une leçon, le lien vers son parcours. |
| Recharger | La même page, au même passage si l'adresse en désigne un. L'essai en cours est effacé (DEC-011). |
| Ouvrir un passage inconnu d'une page qui existe | Le début de la page, sans message. Exceptions : le [glossaire](EDU-003-glossaire.md), les [ressources](EDU-001-ressources.md) et le lien illisible de la [recherche](EDU-003-recherche.md) gardent leur message. |
| Suivre un lien, puis Retour | La page précédente, à l'endroit quitté. Un exercice, un quiz ou une étape y repart du début, même si le navigateur avait gardé la page (DEC-010, DEC-011, DEC-016). Suivant suit la même règle. |
| Retour, une confirmation étant ouverte | Elle se ferme sans rien effacer et le focus revient au bouton qui l'avait ouverte. La page ne change pas (DEC-016, DEC-018). |
| Faire deux recherches, puis Retour | La première recherche et ses résultats, refaits dans le navigateur. |
| Suivre un lien vers un passage de la même page | Le passage ; s'il est dans une partie repliée, elle s'ouvre. L'essai en cours est intact. Retour ramène au point de départ. |
| Ouvrir un lien dans un nouvel onglet | La même page qu'avec un clic simple. L'essai du premier onglet est intact. |
| Mettre une page en favori | Son nom est celui de l'onglet. |

Ouvrir une page n'enregistre aucune réussite. Une leçon ouverte par son adresse devient la « dernière
leçon ouverte », sauf dans les cas déjà fixés (DEC-026 à DEC-028). La recharger dans l'un de ces cas
ne change toujours pas « Reprendre ». Y revenir par Retour ou Suivant ne le change pas non plus (DEC-060).
L'origine passe par une petite note, valable dix secondes, puis reste dans l'historique de l'onglet : elle
n'est ni dans l'adresse, ni dans la progression, ni dans l'export. La même adresse, copiée puis ouverte ailleurs,
suit donc la règle habituelle.

## Quand la page n'existe pas

Dès que le site peut répondre, il affiche une page à lui, avec son en-tête, un titre clair et deux
liens : « Rechercher » et « Voir les parcours ». À une première visite sans réseau, ou si l'hébergeur
ne répond pas, c'est le navigateur qui affiche son erreur.

| Situation | Titre et explication |
| --- | --- |
| Adresse inconnue ou contenu jamais publié | « Cette page n'existe pas. » « Vérifiez l'adresse, ou cherchez le sujet. » |
| Leçon, projet, étape ou parcours retiré, ou repassé en brouillon | « Cette leçon n'est plus publiée. », adapté à chaque type. Si un contenu le remplace, son lien vient en premier. « Votre progression est conservée. » |
| Adresse changée | La nouvelle page s'ouvre aussitôt, au même passage. Un lien est montré si l'ouverture automatique échoue. Retour ne ramène pas sur l'ancienne adresse. |
| Sans réseau, page connue mais absente du cache | « Une connexion est nécessaire pour ouvrir cette page. », avec « Réessayer ». |
| Sans réseau, adresse inconnue du catalogue en cache | Même titre. « Elle n'est pas enregistrée sur cet appareil. Vérifiez aussi l'adresse. » Jamais « n'existe pas » : la page a pu être publiée depuis. |
| Site déjà affiché ou en cache, page qui ne se charge pas malgré le réseau | Si le site charge lui-même ses pages : « Cette page n'a pas pu être chargée. », avec « Réessayer ». Si c'est le navigateur, son propre message. Jamais de page blanche. |

- **Une adresse publiée est un engagement.** Il couvre les pages, les notions et les fiches. Leur
  adresse n'est jamais donnée à un autre contenu. Si elle doit changer, l'ancienne mène à la
  nouvelle. Si le contenu est retiré ou repassé en brouillon, l'ancienne dit qu'il n'est plus publié.
- **Changer une adresse, c'est changer un identifiant.** La confirmation de DEC-023 s'applique, et le
  renvoi ne transfère aucune réussite.
- **Renvois.** Ils sont écrits dans le dépôt, jamais lus dans l'adresse, et mènent toujours à une page
  publiée de ce site.
- **Réponse de l'hébergeur.** Une page publiée répond « trouvée » ; une adresse inconnue ou un
  contenu jamais publié, « introuvable ». Une adresse changée ou retirée répond aussi « trouvée » : la
  documentation GitHub consultée ne décrit aucun moyen de déclarer un renvoi, le site y publie donc
  une page.
- **Page d'erreur.** L'adresse demandée n'est reprise ni dans le texte, ni dans l'onglet, ni dans les
  liens.
- **Sans réseau,** le site applique les changements et retraits connus du catalogue en cache. Si ce
  catalogue est ancien, une leçon gardée s'ouvre encore à son ancienne adresse. Les liens
  « Rechercher » et « Voir les parcours » ne sont proposés que si leur page est en cache.
- **Brouillons.** Le site n'annonce pas un contenu non publié. Le dépôt, public, permet pourtant de le
  lire : un brouillon n'est pas un secret.

## Où le site est publié

Aujourd'hui, l'adresse prévue comprend le nom du dépôt : `/SBLinuxApp/`. Un domaine propre au projet
supprimerait cette partie.

- **Un seul réglage** donne l'adresse du site. Aucun lien, image ou fichier ne suppose un autre
  chemin.
- **Deux essais.** Le site est construit et contrôlé sous `/SBLinuxApp/` et à la racine d'un domaine,
  avant la première publication et quand ce réglage change.
- **Ce qui est contrôlé est ce qui est publié.** À chaque publication, les fichiers contrôlés sous
  l'adresse réelle sont exactement ceux qui sont mis en ligne. L'autre version ne sert qu'à l'essai.
- **Hors de ce chemin, le site n'est pas maître.** `github.io/sblinuxapp/`, en minuscules, affiche la
  page d'erreur de GitHub, pas la nôtre.

**À décider avant la mise en ligne, par le mainteneur.** Changer de domaine après le lancement ferait
perdre l'accès aux progressions, sauf export fait **avant** le changement. Le site installé, son
cache et les favoris resteraient liés à l'ancienne adresse : il faudrait réinstaller. Renommer le
dépôt sans changer de domaine garde la progression, mais casse les liens et l'installation.

| Possibilité | Pour | Contre |
| --- | --- | --- |
| Domaine propre (recommandé) | Progression séparée des autres sites du compte. Adresse indépendante du nom du dépôt et de l'hébergeur ; c'est aussi le [conseil de GitHub](https://docs.github.com/en/repositories/creating-and-managing-repositories/renaming-a-repository) si le dépôt peut changer de nom. | Un coût annuel et un renouvellement à ne pas oublier. Qui reprend le domaine peut publier à notre place et lire les progressions. |
| `github.io` | Gratuit, rien à gérer. | Les autres sites du compte peuvent lire et modifier la progression. Ne plus renommer ni déplacer le dépôt, ni renommer le compte : l'ancien nom de compte [peut être repris](https://docs.github.com/en/account-and-profile/concepts/username-changes). |

**Si un domaine propre est choisi :**

- renouvellement automatique, double authentification, accès connu de deux personnes ;
- domaine [vérifié auprès de
  GitHub](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages)
  avant de le relier au dépôt, contre une prise de contrôle par un tiers ;
- `https` [imposé](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https)
  et essayé, une seule forme avec ou sans `www`, réglage du chemin changé en même temps ;
- si le site quitte GitHub Pages, réglage du domaine retiré chez son gestionnaire **avant** de
  fermer le site.

Ce choix ne bloque ni cette spécification ni la suite de la conception.

### Contrôler avant publication

La liste des adresses publiées, notions et fiches comprises, est gardée dans le dépôt, sans la racine.
Une personne la complète dans la PR qui en ajoute, change ou retire une ; aucun compte automatique ne
l'écrit. Le contrôle la compare aux pages construites et à la liste de la branche principale : une ligne peut
changer d'état, jamais disparaître.

La publication est refusée, en nommant la page ou le contenu, si :

- deux contenus ont la même adresse, ou un identifiant ne respecte pas l'écriture ci-dessus ;
- un passage porte un nom réservé, ou un nom déjà pris dans la page ;
- un lien interne, une image ou un fichier du site mène à une page ou à un passage absent ;
- un lien interne sort du chemin du site ou suppose qu'il est à la racine d'un domaine ;
- une page, une notion ou une fiche construite manque dans la liste, ou une adresse de la liste ne
  mène plus à rien ;
- une ligne de la liste a été supprimée ;
- une adresse retirée ou changée est donnée à un autre contenu ;
- une adresse changée, ou le remplaçant d'un contenu retiré, mène à une page absente, à un autre site,
  ou à son point de départ après un ou plusieurs renvois ;
- un contenu jamais publié, son titre ou son adresse figure dans les fichiers du site, ou le texte
  d'un contenu retiré. L'adresse d'un contenu retiré, son titre et son parcours restent permis dans
  le catalogue, sur la page qui l'explique et sous « Autres réussites ». Même règle s'il est repassé
  en brouillon.

### Clavier, lecteur d'écran et petit écran

Ces règles valent pour toutes les pages, sauf si une page en fixe une plus précise : recherche
(`EDU-003-F01`), glossaire (`EDU-003-F02`), ressources (`EDU-001-F03`), accueil (`USER-001-F01`) et
projets (`PROJ-001-F03`).

- **Ouvrir une adresse, la recharger ou suivre un lien.** Même focus : au titre de niveau 1, lu une
  fois, ou au titre du passage demandé. Passage inconnu : titre de la page.
- **Onglet.** Il reprend le titre de niveau 1, puis « Embedded Linux Academy ». Étape :
  « Étape 1 : Où sont les fichiers ? — Découvrir un système ». Page absente ou en échec : son
  message.
- **Retour.** Le focus revient au lien utilisé, à l'endroit quitté. Si ce lien n'existe plus, il va au
  titre de la page, qui devient visible ; dans la recherche, au titre des résultats.
- **Attente.** Si le site charge lui-même la page et que l'attente se prolonge, « Chargement de la
  page… » est affiché et annoncé une fois, sans déplacer le focus. Page prête : focus sur son titre.
  Échec : focus sur le titre du message.
- **Page absente ou en échec.** Le focus va à son titre, lu une fois. « Réessayer » : réussite, focus
  sur le titre de la page ; nouvel échec, focus sur le bouton, erreur annoncée une fois.
- **À 360 px,** en « Très grande » : aucune adresse n'est affichée dans la page ; les liens passent à
  la ligne. La page ne s'élargit jamais.

## Comportement constaté de l'hébergeur

Essais du 27 décembre 2026 sur un site GitHub Pages public, publié lui aussi sous le nom d'un dépôt :

| Adresse demandée | Réponse |
| --- | --- |
| Page avec barre finale | Trouvée. |
| Même page sans barre finale | Renvoi vers l'adresse avec barre. |
| Même page, une lettre en majuscule | Introuvable, page d'erreur du site. |
| Adresse inconnue, à plusieurs niveaux | Introuvable, page d'erreur du site. |
| Nom du dépôt avec une majuscule changée | Introuvable, hors du site. |
| `http` | Renvoi vers `https`. |
| Texte ajouté après `?` | Trouvée. |

GitHub documente la [page d'erreur propre à un
site](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-custom-404-page-for-your-github-pages-site).
Ces essais ne portent pas sur notre site, qui n'existe pas encore ; ils seront refaits dessus.

## Recette future

`CORE-001` → `CORE-001-F01` → `CORE-001-US01`. Critère de l'audit (§4) : tester l'ouverture directe
sous le chemin du dépôt. Aucun de ces cas n'est encore développé ni exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| CORE-001-T01 : donner une adresse à chaque page | TEST-CORE-001-01 | Navigateur neuf, serveur d'essai sous `/SBLinuxApp/` → ouvrir directement chaque forme du tableau, y compris avec `#`, puis recharger, ouvrir dans un nouvel onglet et mettre en favori → même page, bon titre d'onglet, repris par le favori, images et liens corrects. Mêmes essais à la racine d'un domaine, puis sur le site réel → mêmes résultats. |
| CORE-001-T01 | TEST-CORE-001-02 | Adresse d'une leçon sans barre finale, avec `?x=1`, puis avec `?x=1#<passage>` → la leçon, au passage demandé dans le dernier cas. Corriger son titre et la changer de module → même adresse. Passage inconnu, `#<b>essai</b>`, texte mal encodé → début de la leçon, rien d'exécuté ni affiché. Notion ou fiche inconnue, lien de recherche illisible → le message de chaque page. `recherche/?q=noyau` → aucune recherche lancée. |
| CORE-001-T02 : naviguer sans se perdre | TEST-CORE-001-03 | **Retour.** Milieu d'un plan de parcours → ouvrir une leçon, Retour → même endroit, focus sur le lien. Lien disparu → titre de la page ; résultat de recherche disparu → titre des résultats. Deux recherches, un résultat ouvert, Retour deux fois → résultats de la seconde, puis de la première.<br>**Essai.** Exercice commencé → lien vers un passage de la même page, puis Retour → travail intact. Ouvrir une autre leçon, Retour, Suivant, Retour → essai au départ à chaque fois. Confirmation ouverte, Retour → fermée, travail intact, focus sur le bouton qui l'avait ouverte. Recharger → essai effacé, aucune réussite ajoutée.<br>**Reprendre.** Leçon 10 ouverte, puis leçon 9 ouverte depuis une étape de projet et rechargée → « Reprendre » vise la leçon 10. Copier l'adresse de la leçon 9 dans un navigateur neuf → « Reprendre » vise la leçon 9. |
| CORE-001-T02 | TEST-CORE-001-04 | Clavier, lecteur d'écran, 360 px, « Très grande » → ouvrir une page par son adresse, la recharger, en changer → focus sur le titre, lu une fois, onglet à jour. Lien vers un passage → focus sur son titre ; passage inconnu → titre de la page. Recherche partagée → règle de la recherche. Si le site charge lui-même ses pages, attente prolongée → annoncée une fois, focus inchangé. La page ne s'élargit jamais. |
| CORE-001-T03 : expliquer une page absente | TEST-CORE-001-05 | **Absente.** Adresse inconnue à un, puis trois niveaux, avec une majuscule, contenant `<b>essai</b>` ; brouillon jamais publié → « Cette page n'existe pas », même texte, réponse « introuvable », adresse non réaffichée, onglet identique, images et mise en forme correctes, sous `/SBLinuxApp/` puis à la racine d'un domaine. Focus sur le titre ; Tab → les deux liens, dans l'ordre.<br>**Retirée.** Leçon, projet, étape et parcours retirés, avec puis sans remplaçant → explication adaptée, réponse « trouvée », progression intacte. Leçon publiée puis repassée en brouillon → même résultat.<br>**Changée.** Ancienne adresse avec un passage → nouvelle page, au même passage. Retour → page d'avant, sans boucle. |
| CORE-001-T03 | TEST-CORE-001-06 | Si le site charge lui-même ses pages : chargement en échec malgré le réseau → message et « Réessayer », focus sur le titre. Nouvel échec → focus sur le bouton, annoncé une fois. Réussite → page demandée, focus sur son titre, onglet à jour. Sinon → message du navigateur, jamais de page blanche du site. |
| CORE-001-T04 : contrôler les adresses | TEST-CORE-001-07 | Un défaut à la fois → demander la publication → refus nommant la page ou le contenu.<br>**Identifiants :** adresse en double, majuscule, accent, 61 caractères, passage en double ou au nom réservé.<br>**Liens :** page, passage ou image absents, lien hors du chemin du site, lien qui commence à la racine du domaine.<br>**Liste :** page construite absente de la liste, adresse sans page, ligne supprimée, notion supprimée sans être déclarée retirée, adresse retirée réutilisée.<br>**Renvois :** page d'arrivée absente, remplaçante absente, autre site, deux adresses qui se renvoient l'une à l'autre.<br>**Brouillon jamais publié :** son titre présent dans un fichier du site.<br>À l'inverse, titre d'une leçon retirée gardé dans le catalogue → publication acceptée. |
| CORE-001-T03 | TEST-CORE-001-08 | À exécuter avec `CORE-001-F03`. Leçon A en cache, B absente, réseau coupé → adresse de A sans barre finale, puis avec `?x=1` → A. B → connexion nécessaire et « Réessayer ». Adresse inventée → même titre, sans « n'existe pas ». Ancienne adresse de A → A. Réseau rétabli, « Réessayer » → B. Navigateur neuf sans réseau → erreur du navigateur. |

## Décisions et hypothèses

**Déjà fixé :** site statique sur GitHub Pages (DEC-001) ; identifiants stables et accès direct aux
leçons (`EDU-001`) ; essai remis au départ quand on quitte ou recharge la page (DEC-010, DEC-011,
DEC-016) ; changement d'identifiant confirmé (DEC-023) ; « Reprendre » (DEC-026 à DEC-028) ; mots
cherchés non envoyés (DEC-027). Astro fabrique un fichier par page, sans React (DEC-059, [choix des
outils](../04_ARCHITECTURE/choix-des-outils.md)).

**Accepté ensuite (DEC-030) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Adresses en français, tirées de l'identifiant | Lisibles et stables. | Un numéro, ou le titre du moment. |
| Identifiants de 60 caractères au plus : minuscules sans accent, chiffres, tirets | Se copient et se dictent sans erreur. | Longueur libre. |
| Leçon hors de l'adresse de son parcours | Une leçon déplacée garde son adresse. | `parcours/…/lecons/…`, plus parlant mais fragile. |
| Pas de préfixe pour le français, `en/` pour l'anglais | Adresses courtes ; rien à changer plus tard. | `fr/` dès le lancement. |
| Adresse publiée jamais réutilisée ; ancienne adresse suivie ou expliquée, ce qui étend DEC-023 aux adresses | Les liens envoyés par un formateur restent bons. | Page d'erreur simple. |
| Contenu retiré : page d'explication avec le lien du remplaçant, réponse « trouvée » | L'élève comprend et choisit. | Ouvrir le remplaçant sans prévenir. |
| Passage inconnu : début de la page, sans message | La page demandée est bien là. | Un message à chaque fois. |
| Chaque page publiée répond « trouvée » | Liens vérifiables. Limite les techniques possibles ; respecté par DEC-059. | Une seule page d'entrée qui fait tout, avec une réponse « introuvable » de l'hébergeur. |
| Même message pour une adresse inconnue et un contenu jamais publié | Le site n'annonce pas un contenu non prêt. | Dire « bientôt disponible ». |
| Liste des adresses publiées gardée dans le dépôt, complétée par une personne | Chaque ajout ou retrait est relu dans sa PR. | Relever les adresses du site en ligne. |
| Publication refusée si une adresse disparaît sans explication | L'oubli est vu avant l'élève. | Un simple avertissement. |

Le choix du domaine reste séparé : il est à prendre avant la mise en ligne.

## Revue spécialisée

Profils consultés en lecture seule : `ela-frontend`, `ela-ci-pages`, `ela-exigences`,
`ela-accessibilite`, `ela-pwa`, `ela-securite-plateforme`. Leurs avis ne valent pas validation
humaine.

- **Contradictions corrigées avec des règles acceptées :** « Sauvegarde » est une partie de
  l'accueil, pas une page ; Retour remet l'essai au départ ; recharger une leçon ouverte depuis un
  projet ne change pas « Reprendre ».
- **Ajouts :** ouverture sans réseau, texte reçu dans une adresse, renvois, liste des adresses,
  risques de chaque choix de domaine, `TEST-CORE-001-08`.
- **Contre-relecture des six profils, sans point bloquant :** contenu repassé en brouillon distingué
  d'un contenu jamais publié ; notions et fiches ajoutées à la liste ; titre d'une leçon retirée
  permis dans le catalogue.
- **Technique laissée ouverte :** réglée ensuite par DEC-059 : un vrai changement de page.

## Passation

- **`CORE-001-F02` :** le site installé s'ouvre dans son chemin. Dire l'effet d'un changement
  d'adresse sur l'installation.
- **`CORE-001-F03` :** ne gérer que les pages de ce chemin, dans des caches au nom propre au site ; ne
  lire et n'effacer que ceux-là. Définir les pages gardées dès la première visite. Barre finale et `?`
  acceptés sans réseau. Exécuter `TEST-CORE-001-08`.
- **`CORE-001-F04` :** page ouverte avant une mise à jour, qui demande un fichier disparu ; adresse
  changée ou retirée avec un ancien cache.
- **`EDU-001` :** identifiants selon l'écriture fixée ici ; contenus retirés gardés avec leur
  remplaçant éventuel.
- **`UI-001` :** en-tête, « Aller au contenu », page d'erreur et titres d'onglet.
- **`I18N-001` :** mêmes identifiants sous `en/`.
- **`OPS-001` :** contrôles ci-dessus ; essais refaits sur le site réel, environ dix minutes après la
  mise en ligne : l'hébergeur essayé laisse garder ses pages dix minutes.
- **Architecture (DEC-059) :** une réponse « trouvée » pour chaque page publiée ; un seul réglage de chemin ;
  mots cherchés après `#` ; focus au titre à l'arrivée. Le chargement ordinaire est retenu ; Retour, position
  et focus sont à prouver au premier lot de code.

**Suite :** `CORE-001-F02`, installer le site sur son appareil.
