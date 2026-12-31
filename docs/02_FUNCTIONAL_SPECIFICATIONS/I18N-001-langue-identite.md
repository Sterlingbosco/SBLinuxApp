# I18N-001-F01 — Changer un texte ou une langue sans perdre sa progression

**Règles acceptées (DEC-048), non développées.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §9.6 et
NFR-11](../Cahier_de_charge.md) · [Adresses](CORE-001-adresses.md) · [Points gagnés une seule
fois](GAME-001-attribution.md) · [Contrôles avant publication](OPS-001-contenu-dependances.md).

**I18N-001-US01.** En tant qu'élève, je veux garder mes réussites et mes liens quand un titre est corrigé ou qu'une
autre langue arrive, pour ne rien refaire, et entendre chaque texte dans sa langue.

**I18N-001-US02.** En tant qu'auteur, je veux écrire et corriger les textes sans toucher aux règles du site, pour
ne rien casser.

**Prérequis.** Des identifiants stables ([EDU-001](EDU-001-catalogue.md), DEC-030). Le format des fichiers est
dans [Les contenus](../05_DATA_MODEL/contenus.md) (DEC-061).
**Déclencheur.** Un texte est écrit, corrigé ou affiché.
**Données.** Identifiants, textes français, langue de chaque texte.

**Périmètre.** Le lancement est **en français seulement** : aucun choix de langue, aucune page anglaise, aucune
promesse à l'écran. Ce lot évite seulement de tout refaire plus tard. La traduction, son contrôle et le passage
d'une langue à l'autre sont dans `I18N-001-F02`, après le lancement.

## Un exemple

La leçon `demarrage-messages-noyau` s'appelle « Lire les messages du noyau ». Awa l'a terminée.

1. Un auteur change le titre en « Comprendre les messages du noyau », après la relecture prévue. L'adresse, la
   réussite et les points d'Awa ne changent pas : ils suivent l'identifiant, pas le titre.
2. Un jour, la leçon existe aussi en anglais : « Reading kernel messages », à l'adresse
   `en/lecons/demarrage-messages-noyau/`. C'est **la même leçon** : pour Awa, elle est déjà terminée.

## Ce qui change avec la langue, et ce qui ne change pas

| Ne change jamais avec la langue | Écrit pour chaque langue |
| --- | --- |
| Identifiants et adresses, sauf `en/` au début | Titres, objectifs, explications, définitions |
| Ordre, prérequis, liens entre contenus | Questions, réponses proposées, indices, corrections |
| Bonne réponse, désignée par son identifiant | Réponses écrites acceptées, si elles sont des mots d'une langue |
| Points, nom et condition des badges, critères de réussite | Phrase qui explique une condition ou un critère |
| Commandes, code, valeurs, noms et contenu des fichiers d'un exercice, sorties reprises d'un vrai outil | Commentaires placés autour ; messages écrits par le site dans le terminal simulé : refus, bilan, aide |
| Notion ou contenu vers lequel mène un résultat de recherche | Noms des notions, petits mots ignorés, règle du pluriel, ordre alphabétique |
| Nom du site installé | Texte d'aide à l'installation |
| Texte d'une licence, citation d'origine | Traduction du projet, crédit |
| Forme d'une figure, repères et liens | Légendes, mots de la figure, description |
| Source : adresse, version, titre d'origine | Phrase « ce qu'elle apporte » |

- **Un contenu garde ses textes avec leur langue.** Un texte sans langue est refusé, même dans un brouillon.
- **Chaque partie qui compte a son identifiant :** question, réponse proposée, étape, critère, erreur prévue et
  passage visé par un lien. Le nom d'un passage est écrit par l'auteur ; il n'est pas fabriqué à partir du titre.
  Il suit l'écriture de DEC-030, évite les noms réservés et reste le même sous `en/`.
- **Un identifiant ne se traduit pas,** même s'il ressemble à un mot français. L'élève le voit dans l'adresse ; il
  ne sert ni de titre, ni de message.
- **L'état « brouillon » ou « à publier » vaut pour une langue.** La leçon française peut être en ligne pendant que
  son texte anglais est un brouillon.
- **Le français sert de référence pour compter.** Une leçon compte dans un module ou un badge dès qu'elle est
  publiée en français, traduite ou non. Sinon, un badge s'obtiendrait avec les seules leçons traduites. Une
  traduction ne se publie pas sans sa version française. Un exercice est vérifié, ou de lecture, dans toutes les
  langues à la fois.

## La progression ne connaît pas la langue

- **Réussites, points, badges et « Reprendre »** gardent des identifiants, jamais un titre ni une langue. Réussir
  la même leçon dans deux langues ne rapporte ses points qu'une fois.
- **Une sauvegarde exportée** se relit de la même façon, quelle que soit la langue d'affichage. Elle ne contient ni
  titre, ni langue, ni réponse.
- **Un quiz ou un exercice a un seul numéro de version,** commun à toutes les langues. Il accompagne chaque
  réussite.
- **Si le contenu n'est pas le même** dans les deux langues, ce n'est pas une traduction : il lui faut un autre
  identifiant.

## Les textes du site

Les boutons, titres de page, messages et textes lus par un lecteur d'écran sont **réunis à part**, avec un nom
chacun. Ils ne sont écrits ni dans les règles du site, ni dans les cours.

| Règle | Exemple |
| --- | --- |
| Une phrase est entière, avec ses valeurs à leur place. Ne pas assembler des morceaux. | « Étape {rang} sur {total} », pas « Étape » + 2 + « sur » + 5 |
| Les formes du nombre sont prévues, zéro compris. | « 0 exercice », « 1 exercice », « 2 exercices » |
| Un même mot employé dans deux sens a deux textes. | « Fermer » un panneau, « Fermer » une session |
| Une valeur insérée reste du texte, jamais du code. | Un titre contenant `<b>` s'affiche tel quel. |
| Dates, nombres et tri suivent la langue de la page. | « 27 décembre 2026 », « 6,12 » pour une mesure, mais « noyau 6.12 » pour une version |

**Un texte du site absent refuse la publication.** Un cours en brouillon peut rester incomplet ; à publier, il est
complet dans sa langue. Si un texte du site manque malgré tout, « Texte indisponible » le remplace, jamais un nom
technique ni un bouton vide. Cette phrase ne dépend pas des autres textes. **Exception :** si un texte manque dans
une confirmation, l'action qui efface ou remplace est indisponible ; le choix sans risque et Échap restent
possibles.

## La langue lue à voix haute

- **Chaque page annonce sa langue :** le français au lancement.
- **Un passage dans une autre langue est signalé** au lecteur d'écran : nom anglais d'une notion, titre d'une
  source, nom de badge. Pour un nom du glossaire, la langue notée dans sa fiche décide, partout où il apparaît
  (DEC-028). Un nom inséré dans une phrase du site garde sa langue. Là où une seule langue est possible, comme le
  titre d'onglet, celle de la page s'applique.
- **Les commandes et le code** ne sont pas traduits, même par l'outil de traduction du navigateur, quand celui-ci
  respecte l'indication.
- **L'élève peut traduire la page avec son navigateur.** Le site ne l'empêche pas. Un choix est jugé par son
  identifiant : traduire la page ne change pas la bonne réponse. Un nombre ou un mot tapé est comparé aux écritures
  acceptées dans la langue du cours.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Navigateur réglé en anglais au lancement | Le site s'affiche en français, sans message ni détection. |
| Adresse `en/…` ouverte au lancement | En ligne, « Cette page n'existe pas. » ; sans réseau, le message de connexion des [adresses](CORE-001-adresses.md). |
| Titre corrigé | Même adresse, mêmes acquis. La recherche emploie le nouveau titre (DEC-027). |
| Titre d'un passage corrigé | Même `#passage` : le lien mène au même endroit. |
| Identifiant d'un passage de leçon changé | Les liens du site sont corrigés dans la même PR. Un ancien lien partagé ouvre le début de la page (DEC-030). |
| Identifiant changé pour « mieux traduire » | Refus sans confirmation écrite, selon [les contrôles](OPS-001-contenu-dependances.md). |
| Texte plus long dans une autre langue, ou caractères agrandis | Le bouton ou le titre passe à la ligne à 360 px ; rien n'est coupé. |
| Hors connexion | Les textes du site, messages d'absence et d'échec compris, font partie du socle commun (DEC-032), dans la même version que les pages. Socle incomplet : jamais annoncé comme prêt. |

## Traçabilité et recette future

`I18N-001` → `I18N-001-F01` → `I18N-001-US01` (T01, T03) et `I18N-001-US02` (T02). Exigence NFR-11, critère de la
WBS : traduire un titre ne change pas la clé de progression. **Aucun de ces essais n'est encore exécuté.**

Pour les essais seulement, dans une version séparée, une **langue inventée** remplace chaque texte du site par une
version plus longue, par exemple « [Çommencer ~~~~] ». Un texte resté normal a été oublié. Les cours restent en
français. Un texte de cette langue dans les fichiers à publier entraîne un refus.

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| I18N-001-T01 : relier les acquis aux identifiants | TEST-I18N-001-01 | Leçon et quiz réussis, une leçon à reprendre → changer tous leurs titres → mêmes points, badges, « Reprendre » et adresses. Importer une sauvegarde faite avant → n'ajoute rien. Titre d'un passage changé → l'ancien lien mène au même endroit ; son identifiant changé → début de la page, sans message. |
| I18N-001-T01 | TEST-I18N-001-02 | Leçon d'essai en deux langues, réussie en français → l'ouvrir, puis la réussir dans l'autre → déjà terminée, aucun point de plus. Export puis import → même résultat, aucune langue ni titre dans les réussites. Réussie dans une langue sur chaque appareil, puis importée → une seule réussite. Module de 6 leçons, 3 traduites → les réussir dans l'autre langue → pas de badge ; réussir les 3 autres → badge donné une fois. `en/lecons/<id>/#<passage>` → même passage. |
| I18N-001-T02 : séparer textes et règles | TEST-I18N-001-03 | Langue inventée → parcourir l'accueil, une leçon, un quiz, un exercice, un projet, une commande refusée dans le terminal, la recherche, le glossaire, la sauvegarde, une confirmation, la page introuvable, l'aide à l'installation, un message hors connexion et les réglages ; relever aussi titres d'onglet et noms des boutons, champs et groupes → tous les textes du site changent ; cours, commandes, code et sorties reprises intacts. |
| I18N-001-T02 | TEST-I18N-001-04 | Texte sans langue, texte du site absent, valeur manquante dans une phrase, réponse, critère ou passage sans identifiant, texte de la langue inventée à publier → contrôler → refus dans chaque cas, endroit nommé. Traduction à publier, français en brouillon ou retiré → refus. Cours incomplet en brouillon → accepté. Texte absent forcé sur un bouton ordinaire → « Texte indisponible », bouton utilisable ; dans la confirmation d'effacement → rien ne peut être effacé, sortie possible. |
| I18N-001-T02 | TEST-I18N-001-05 | 0, 1 et 2 exercices ; une date ; une mesure et une version → afficher → formes françaises justes, version écrite avec un point. Titre contenant `<b>` → affiché comme du texte. |
| I18N-001-T02 | TEST-I18N-001-06 | Ordre des réponses d'un quiz changé et textes traduits par le navigateur → répondre, associer, taper `sshd`, lire la correction, recommencer → même résultat, messages à jour, aucune page blanche. |
| I18N-001-T03 : annoncer la langue | TEST-I18N-001-07 | Lecteur d'écran avec voix française et anglaise, page contenant une notion, une source et un badge anglais → lire → français, puis anglais pour ces passages, « bootloader » et nom du badge dans le message de réussite compris. Noter lecteur d'écran, navigateur et voix ; contrôler aussi la langue indiquée dans la page. Navigateur en anglais → page en français, aucun choix de langue ; ouvrir `en/` → « Cette page n'existe pas. » |
| I18N-001-T03 | TEST-I18N-001-08 | Langue inventée et leçon d'essai aux titres et réponses allongés, 360 px, « Très grande » → parcourir les mêmes pages → aucun texte coupé ni recouvert, navigation utilisable, aucun défilement horizontal de la page ; code et tableaux larges défilent dans leur cadre. |
| I18N-001-T02 | TEST-I18N-001-09 | Socle prêt, réseau coupé → ouvrir une leçon gardée, une page absente, « Réessayer » → tous les messages présents, aucun nom technique. |

## Décisions et hypothèses

**Déjà fixé :** français au lancement et anglais plus tard (audit, WBS) ; adresses et mêmes identifiants sous `en/`
(DEC-030) ; aucun sélecteur de langue ([UI-001-F01](UI-001-navigation.md)) ; récompense unique par identifiant
(DEC-009, DEC-023) ; noms anglais signalés (DEC-028) ; badge désigné par son identifiant (DEC-024).

**Hypothèses :** le navigateur sait écrire dates, nombres et formes du nombre ; seules des langues écrites de
gauche à droite sont prévues.

**Accepté ensuite (DEC-048) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Aucune détection de la langue du navigateur | Une seule langue existe. | Dire que le site n'est qu'en français. |
| Le français sert de référence pour compter leçons et badges ; aucune traduction publiée sans lui | Une traduction partielle ne donne pas un badge trop tôt. | Compter dans la langue affichée. |
| Un seul numéro de version par quiz ou exercice | La fusion de deux sauvegardes reste la même. | Un numéro par langue. |
| Même contenu dans deux langues = une seule réussite | La compétence est la même. | Des points par langue. |
| Noms de rubriques non traduits : `en/lecons/…` | Une seule règle d'adresse. | Des adresses anglaises et une table de correspondance. |
| Identifiant écrit pour chaque question, réponse, critère et passage | Corriger un texte ou un ordre ne casse rien. | Les numéroter selon leur place. |
| Commandes, code et noms de fichiers communs à toutes les langues | L'exercice et sa vérification restent les mêmes. | Adapter les noms de fichiers. |
| Refus d'un texte sans langue, brouillon compris ; publication refusée pour un texte du site absent ou une partie sans identifiant | L'oubli est vu avant l'élève. | Un avertissement. |
| État de publication par langue, **ce qui précise OPS-001-F03** | Une traduction en retard ne retire pas le cours français. | Un seul état pour toutes les langues. |
| Langue inventée pour les essais | Elle montre les textes oubliés sans attendre une traduction. | Une relecture à l'œil. |

## Revue spécialisée

**Consultés :** `ela-localisation`, `ela-exigences`, `ela-accessibilite` et `ela-frontend`.

| Constat | Traitement |
| --- | --- |
| **Bloquant :** une traduction partielle pouvait donner un badge trop tôt | Le français sert de référence (TEST-02). |
| **Bloquant :** nom anglais du glossaire non signalé, contraire à DEC-028 | La fiche de la notion décide (TEST-07). |
| Ancien titre dans la recherche, contraire à DEC-027 | Retiré. |
| Bouton d'effacement au nom absent | Action indisponible (TEST-04). |
| Terminal, recherche, version des quiz et textes hors connexion oubliés | Ajoutés. |
| Règles déjà acceptées rangées à arbitrer | Déplacées. |

Contre-relecture favorable des quatre profils. Dernières retouches reprises de leurs textes, sans nouvelle
relecture.

## Passation

- **Report de DEC-061 :** une traduction ne contient que des textes ; elle ne peut pas changer une correction et ne
  change pas le numéro de version. Seule exception : les mots acceptés dans une réponse de forme
  `texte`. Indices, résumé, sources, points à retrouver et connaissances conseillées sont traduits d'après leur rang.
- **Architecture (DEC-059) :** textes du site dans des fichiers de données. Reste à fixer : comportement d'une
  page traduite par le navigateur, formes du nombre et langue inventée.
- **`OPS-001-F03`, report fait (DEC-048) :** ces refus sont dans le tableau des contrôles ; une relecture et une
  empreinte par langue.
- **`I18N-001-F02` :** choix de la langue, contenu non traduit sans mélanger deux langues, traduction en retard,
  relecture et parité ; langue de « Reprendre » ; nombres tapés (`8,500` vaut 8 500 en anglais, 8,5 en français).

**Suite :** `GAME-002-F01`, niveaux de points, première spécification d'après lancement.

## Sources

Consultées le 27 décembre 2026 :

- W3C, [WCAG 2.2](https://www.w3.org/TR/WCAG22/), critères 3.1.1 (langue de la page) et 3.1.2 (langue d'un
  passage).
- WHATWG, [HTML](https://html.spec.whatwg.org/multipage/dom.html#the-translate-attribute), attribut `translate`.
