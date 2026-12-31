# Écrire les contenus

Phase documentaire 5 · **Accepté le 31 décembre 2026 (DEC-061), rien n'est développé** · Complète le
[modèle de données](modele-de-donnees.md).

**À qui sert ce document ?** À l'auteur d'un cours. Il montre quels fichiers écrire et ce que le contrôle refusera.
Les règles pédagogiques restent dans les fiches `EDU-002`.

## Les fichiers d'une leçon

Les exemples de cette page sont des extraits de format, pas des fichiers prêts à publier.
Le contrôle vérifie les références et les nombres de questions sur les fichiers complets.

Pour la leçon `intro-chemin-temperature`, l'auteur écrit trois fichiers :

```text
contenu/fr/lecons/intro-chemin-temperature.md
contenu/fr/quiz/intro-chemin-temperature-quiz.yaml
contenu/fr/exercices/intro-chemin-temperature-exercice.yaml
```

Puis il ajoute la leçon à sa place dans `contenu/fr/parcours/introduction-linux.yaml`. Si elles n'existent pas
encore, il crée aussi les notions, les ressources et les figures que la leçon emploie. Enfin, il ajoute une ligne par
nouveau contenu dans `contenu/identifiants.yaml`. **Le nom du fichier est toujours l'identifiant.**

**Quatre mots utiles.** *YAML* : un fichier texte où chaque ligne donne un nom, deux-points et une valeur ; le
décalage à gauche compte. *SVG* : un dessin enregistré sous forme de texte. *PR* : une proposition de modification,
relue avant d'être acceptée. *`main`* : la version commune du projet.

| Dossier ou fichier | Contenu | Écriture |
| --- | --- | --- |
| `contenu/fr/lecons/` | Une leçon par fichier | Markdown, avec un en-tête |
| `contenu/fr/quiz/`, `exercices/` | Un par fichier | YAML |
| `contenu/fr/parcours/` | Un parcours, ses modules et ses projets | YAML |
| `contenu/fr/projets/<id>/` | `projet.md`, puis un fichier par étape | Markdown et YAML |
| `contenu/fr/glossaire/`, `ressources/` | Une notion ou une ressource par fichier | YAML |
| `contenu/fr/figures/` | Un dessin SVG et sa description, sous le même nom | SVG et YAML |
| `contenu/fr/catalogue.yaml` | Ordre des parcours, points, seuil des quiz, badges, commandes | YAML |
| `contenu/identifiants.yaml` | Tous les identifiants déjà employés | YAML |
| `contenu/relectures.yaml` | Qui a relu quoi, et quand | YAML, **fichier sensible** |

Les trois dernières lignes et le dossier `figures/` s'ajoutent aux dossiers de DEC-060.

## Une leçon

```markdown
---
id: intro-chemin-temperature
etat: brouillon
titre: "Du capteur à l'écran : qui fait quoi sous Linux ?"
phrase: "Suivre une température, du capteur jusqu'à l'écran."
niveau: 0
duree: 10
programme: [N0.6]
objectifs:
  - id: attribuer-roles
    texte: "Attribuer son rôle à chaque acteur d'une lecture de température."
  - id: convertir
    texte: "Convertir en degrés Celsius la valeur lue."
avant: []
quiz: intro-chemin-temperature-quiz
exercice: intro-chemin-temperature-exercice
resume:
  - "Le capteur mesure, le pilote expose la valeur, l'application l'affiche."
sources:
  - ressource: noyau-linux
    titre: "Naming and data format standards for sysfs files"
    adresse: "https://docs.kernel.org/6.12/hwmon/sysfs-interface.html"
    version: "6.12"
    apport: "L'unité des températures."
    verifiee: "2027-01-15"
    titre-constate: "Naming and data format standards for sysfs files"
    adresse-constatee: "https://docs.kernel.org/6.12/hwmon/sysfs-interface.html"
---

## Pourquoi l'écran affiche-t-il 23,5 °C ? {#chemin-mesure}

Le [noyau](notion:noyau) est la partie du système qui gère le matériel…
```

| Champ | Règle |
| --- | --- |
| `id` | Le nom du fichier |
| `etat` | `brouillon` ou `a-publier`. Le quiz et l'exercice suivent l'état de leur leçon |
| `titre` | Du texte simple |
| `phrase` | Une phrase affichée dans la recherche |
| `niveau` | Un nombre de 0 à 13, comme dans le programme du cahier |
| `duree` | En minutes, de 1 à 120. Indicative |
| `programme` | Les chapitres du cahier traités, par exemple `N0.6` |
| `objectifs` | 1 ou plus, chacun avec `id` et `texte` |
| `avant` | Une liste. `lecon: identifiant` pour une leçon conseillée, `texte: "…"` pour une connaissance. `[]` veut dire « aucun » |
| `quiz`, `exercice` | Un identifiant chacun |
| `resume` | 1 à 5 phrases, affichées après le quiz (DEC-057) |
| `sources` | 1 ou plus, voir ci-dessous |

**Une source** reprend le tableau d'[EDU-001-F03](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md) :
`ressource`, `titre`, `adresse`, `apport`, `version` ou `consultee`, `verifiee`, `titre-constate`,
`adresse-constatee` ; s'il y a lieu, `autre-version` (la raison), `acces` et `suivi` : `a-relire` ou `a-remplacer`.
La date de l'exemple est inventée : seule une personne qui a ouvert la page peut l'écrire.

**Pas de chapitre à choisir.** Un module contient directement ses leçons. `programme` cite les chapitres du cahier,
pour suivre la couverture ; l'élève ne les voit pas.

Le site place lui-même l'exercice, le quiz, le résumé, les sources et la suite après le cours. L'auteur ne les écrit
pas dans le texte.

### Écrire le texte

Le cours est en Markdown, sans HTML (DEC-060). Quelques liens courts remplacent ce que Markdown ne sait pas faire :

| Besoin | À écrire |
| --- | --- |
| Nommer un passage | `## Titre {#nom-du-passage}` |
| Ouvrir une définition | `[noyau](notion:noyau)` |
| Aller à une leçon, un projet ou une ressource | `[la leçon 3](lecon:identifiant)`, `projet:`, `ressource:` |
| Aller à un passage de la même leçon | `[le schéma](#chemin-mesure)` |
| Placer une figure | `![Chemin de la mesure](figure:chemin-mesure-lm75)`, seule sur sa ligne. Le texte entre crochets aide le relecteur ; le site affiche le `nom` de la figure |
| Signaler un mot étranger | `[boot loader](langue:en)` |
| Mettre un point important en encadré | `> **À retenir :** …` |

- **Chaque titre a son nom de passage,** écrit par l'auteur. Sans lui, le contrôle refuse : le nom automatique
  changerait avec le titre.
- **Un code ou une sortie dit ce qu'il est,** juste après les trois accents graves : `commande`, `extrait`,
  `schema`, `sortie-inventee` ou `sortie-outil`. Le site affiche la mention qui convient. Pour `sortie-outil`,
  l'outil et sa version suivent : `sortie-outil dtc 1.7.2`.
- **Un schéma simple peut s'écrire en texte,** avec `schema`. Le paragraphe suivant commence alors par « **Le schéma en
  mots :** » et dit tout ce que montre le dessin. Un dessin SVG n'est pas obligatoire.
- **Ce que le contrôle vérifie :** un encadré « À retenir », et une figure ou un schéma avec sa description. La
  situation embarquée et l'exemple concret, eux, sont vérifiés par la personne qui relit.

## Un quiz

Voici les trois formes du lancement, avec les questions de la leçon témoin.

```yaml
id: intro-chemin-temperature-quiz
version: 1
questions:
  - id: conversion
    forme: valeur
    objectif: convertir
    texte: "Dans la même unité, le programme lit maintenant `8500`. Quelle température afficher ?"
    unite: "°C"
    attendu: "8,5"
    explication: "L'unité est le millième de degré : 8 500 ÷ 1 000 = 8,5 °C."
    relire: exercice
    erreurs:
      - id: division-par-cent
        reponse: "85"
        message: "85 correspond à une division par 100."
      - id: sans-conversion
        reponse: "8500"
        message: "8 500 est la valeur brute, en millièmes de degré."
  - id: roles
    forme: association
    objectif: attribuer-roles
    texte: "Qui fait quoi ?"
    choix:
      - { id: capteur, texte: "Capteur" }
      - { id: pilote, texte: "Pilote" }
      - { id: application, texte: "Application" }
    paires:
      - { id: bus, texte: "Fait partie du noyau et dialogue avec le composant sur le bus I²C.", bonne: pilote }
      - { id: lecture, texte: "Tourne en espace utilisateur et lit le fichier sous `/sys`.", bonne: application }
      - { id: chaleur, texte: "Réagit à la chaleur de l'armoire.", bonne: capteur }
    explication: "Le pilote est dans le noyau, l'application en espace utilisateur, le capteur est un composant."
    relire: chemin-mesure
    erreurs:
      - id: roles-inverses
        paires: { bus: application, lecture: pilote }
        message: "Les deux rôles sont inversés : seul le pilote est dans le noyau."
  - id: changement
    forme: choix
    objectif: attribuer-roles
    texte: "On veut afficher « 23,5 degrés » au lieu de « 23,5 °C ». Que faut-il modifier ?"
    choix:
      - { id: application, texte: "L'application" }
      - { id: pilote, texte: "Le pilote", message: "Changer le pilote toucherait la couche qui fournit la valeur." }
      - { id: capteur, texte: "Le capteur", message: "Remplacer le capteur changerait le dispositif qui mesure." }
    bonne: application
    explication: "Seule la présentation change, et c'est l'application qui affiche."
    relire: chemin-mesure
```

Un quiz a de 3 à 20 questions. **Une question supprimée** laisse son identifiant dans `questions-retirees`, une
liste du quiz : le réutiliser ferait conseiller la mauvaise révision. Au lancement, trois formes : `choix`, `valeur`
et `association`.

| Champ d'une question | Règle |
| --- | --- |
| `id`, `forme`, `objectif`, `texte` | Obligatoires. L'objectif existe dans la leçon |
| Champs de la réponse | Selon la forme, voir le tableau suivant |
| `explication` | Obligatoire : la bonne réponse et le raisonnement |
| `relire` | Obligatoire : un passage de la leçon, ou `exercice` pour renvoyer à l'exercice. Aucun titre du cours ne peut prendre ce nom |
| `erreurs` | Les erreurs prévues, dans l'ordre où le site les essaie. Chacune a un `id`. Au moins une pour `valeur` et `association` dans un quiz (DEC-012). Pour `choix`, le `message` de chaque mauvais choix en tient lieu |
| `documents` | Facultatif : un tableau ou un extrait à lire pour répondre. Mêmes règles que dans un exercice, voir plus bas |

### Les six formes de réponse

Les trois dernières servent seulement dans un exercice ou une étape.

| Forme | Ce que l'auteur donne | Une erreur prévue désigne |
| --- | --- | --- |
| `choix` | `choix` : 2 à 6 réponses avec `id` et `texte` ; `bonne` : un identifiant | Chaque mauvais choix a son `message`, obligatoire dans un quiz |
| `valeur` | `attendu` ; `unite` si elle existe ; `ecart` accepté, « 0 » par défaut | `reponse` |
| `association` | `choix` et `paires` ; chaque paire a `id`, `texte` et `bonne` | `paires` : les réponses fausses reconnues |
| `ordre` | `etapes` avec `id` et `texte`, **dans l'ordre affiché au départ** ; `avant` : les couples dont l'ordre compte, c'est-à-dire la solution | `inverse` : un couple |
| `lignes` | `lignes` avec `id` et `texte`, `contexte` si l'élève doit savoir où elle se trouve ; `bonnes` : des identifiants. `numerotees: true` affiche les numéros ; `{ vide: true }` est une ligne vide, numérotée mais sans case | `oubliee` ou `en-trop` : une ligne |
| `texte` | `acceptes` : toutes les écritures justes | `reponse` |

`reponse` accepte une valeur ou une liste, quand plusieurs réponses fausses méritent le même message.

**Dans une association,** un même choix peut servir à plusieurs paires, ou à aucune. Une erreur prévue est reconnue si
**toutes** les paires qu'elle cite ont ces réponses. Les autres paires ne comptent pas.

**Une valeur attendue s'écrit entre guillemets :** `"8,5"`, `"0x48"`. Pour la forme `valeur`, `attendu`, `ecart`
et les réponses des erreurs prévues sont lus selon la règle française, puisque le français est la référence,
**jamais selon la langue de la page**. Les réponses de l'élève suivent la règle de la page ; la comparaison porte
sur les valeurs obtenues.
Ainsi, l'attendu français `"8,5"` reste 8,5 en anglais : `8.5` est juste ; `8,5` est une saisie à corriger, pas une
réponse fausse (`I18N-001-F02`). Une valeur montrée dans une explication traduite est écrite pour cette langue.

**Reconnaître une erreur n'est pas la montrer.** Les identifiants de paires, couples ou lignes servent à choisir
le message, pas à le composer. En exercice, un seul message par critère ; pour une association, seulement le nombre
de paires à revoir, sans les nommer (`EDU-002-F04`). Dans un quiz, chaque paire fausse est nommée.

**Quand augmenter `version` ?** Quand une question est ajoutée ou retirée. Aussi quand une question, une réponse
proposée ou acceptée, un écart, un critère ou l'état de départ change de sens (DEC-055).
Pas pour une faute de frappe, une explication plus claire ou une traduction. La première version est 1. En cas de
changement, le contrôle demande : nouvelle version, ou une ligne « même sens » dans la
liste des relectures. Cette règle vaut aussi pour
les exercices et les étapes de projet.

## Un exercice

```yaml
id: commandes-creer-arborescence-exercice
version: 1
type: terminal
titre: "À vous : préparer les répertoires"
en-bref: "Créer deux répertoires et un fichier vide dans le terminal simulé."
objectifs: [creer-arborescence]
consigne: "Créez un répertoire `logs` et, dans un répertoire `config`, un fichier vide `reseau.conf`."
depart:
  utilisateur: eleve
  groupes: [eleve]
  groupe-principal: eleve
  repertoire: "/projet"
  entrees:
    - { chemin: "/", type: repertoire, proprietaire: root, groupe: root, droits: "755" }
    - { chemin: "/projet", type: repertoire, proprietaire: eleve, groupe: eleve, droits: "755" }
criteres:
  - id: logs
    controle: element
    chemin: "/projet/logs"
    type: repertoire
    rappel: "Un répertoire `logs` est demandé dans `/projet`."
    relire: creer-repertoire
  - id: reseau
    controle: element
    chemin: "/projet/config/reseau.conf"
    type: fichier-vide
    rappel: "Un fichier vide `reseau.conf` est demandé dans `config`."
    relire: creer-fichier
    erreurs:
      - id: mal-place
        constat: mauvais-emplacement
        message: "`reseau.conf` existe, mais dans `{repertoire}`. La consigne le demande dans `config`."
indices:
  - "Une commande crée un répertoire, une autre un fichier vide. Laquelle pour chaque élément ?"
corrige:
  texte: "Le répertoire `config` doit exister avant son fichier. Créer les répertoires un par un donne le même résultat."
  commandes: ["mkdir logs config", "touch config/reseau.conf"]
essais:
  - sorte: autre-demarche
    commandes: ["mkdir config", "cd config", "touch reseau.conf", "cd ..", "mkdir logs"]
  - sorte: erreur
    critere: reseau
    erreur: mal-place
    commandes: ["mkdir logs config", "touch reseau.conf"]
```

| Champ | Règle |
| --- | --- |
| `type` | `terminal`, `exercice` ou `lecture` |
| `titre`, `objectifs`, `consigne`, `indices`, `corrige` | Obligatoires pour les trois types |
| `en-bref` | Obligatoire dans une leçon : l'exercice en une phrase, sans la réponse, pour la recherche |
| `documents` | Ce que l'élève doit lire pour répondre : fiche, tableau, extrait. Voir ci-dessous |
| `extrait` | Facultatif. Un texte à trous, rempli pendant la saisie. À ne pas confondre avec la nature `extrait` d'un document |
| `essais` | Obligatoires s'il existe une autre démarche juste dans le terminal, ou une erreur prévue avec un `constat` |
| `depart` | Obligatoire pour `terminal`. `groupe-principal` est celui des fichiers créés ; il figure dans `groupes`. Un fichier a aussi `texte`. `processus`, si l'exercice emploie `ps`, est une liste de `pid` et `commande` |
| `criteres` | Obligatoires, sauf pour `lecture` |
| `a-retrouver` | Une liste, obligatoire pour `lecture` : les points que l'élève doit reconnaître dans sa réponse |
| `erreur-probable` | Texte obligatoire pour `lecture`, avec l'erreur la plus probable expliquée. `corrige.texte` donne la réponse type ; le site ne note pas la réponse de l'élève (`EDU-002-F04`) |

**Un exercice de lecture,** celui de la leçon témoin :

```yaml
id: intro-chemin-temperature-exercice
version: 1
type: lecture
titre: "À vous : interpréter une lecture"
en-bref: "Convertir une valeur lue et dire qui fait quoi."
objectifs: [attribuer-roles, convertir]
documents:
  - id: fiche-lecture
    titre: "Fiche de lecture (exemple inventé)"
    nature: texte
    texte: |
      | Élément | Valeur illustrative |
      | --- | --- |
      | Fichier lu | `/sys/class/hwmon/hwmon0/temp1_input` |
      | Texte lu | `23500` |
      | Unité | millièmes de degré Celsius |
consigne: "Quelle température afficheriez-vous ? Puis associez *mesurer*, *exposer la valeur* et *afficher* aux trois acteurs."
indices:
  - "1 °C correspond à 1 000 millièmes de degré. Quel composant est en contact avec son environnement ?"
corrige:
  texte: "23 500 ÷ 1 000 = 23,5 °C. Le LM75 mesure, le pilote expose la valeur, l'application l'affiche."
a-retrouver:
  - "Une division par 1 000."
  - "Le capteur mesure, le pilote expose la valeur, l'application l'affiche."
erreur-probable: "Répondre 23 500 °C revient à oublier l'unité de la fiche."
```

### Ce que l'élève doit lire

Un exercice de leçon, une étape de projet ou une question de quiz peut montrer des documents avant la consigne :

```yaml
documents:
  - id: cablage
    titre: "Fiche de câblage du boîtier 07"
    nature: texte
    texte: |
      | Élément | Branchement |
      | --- | --- |
      | Capteur LM75 | Bus I²C, adresse `0x48` sur 7 bits |
  - id: carte
    titre: "`carte.dtsi`, à lire seulement"
    nature: extrait
    replie: true
    texte: |
      soc {
        #address-cells = <1>;
      };
extrait: |
  gpios = <{champ:controleur} {champ:ligne} {champ:polarite}>;
```

- **`nature`** : `texte` suit les règles d'écriture d'un cours ; les autres sont celles d'un code : `extrait`,
  `sortie-inventee`, `"sortie-outil dtc 1.8.1"`…
- **`blocs`** remplace `texte` pour un long fichier. Chaque bloc a `titre`, `texte` et, s'il y a lieu, `replie`. Le site
  ajoute « Afficher tout le fichier ».
- **`replie: true`** ferme le document au départ. L'élève peut l'ouvrir.
- **`presentation`**, facultatif, dit en une phrase ce que contient un extrait et où il se place.
- **`place: apres-terminal`**, facultatif, affiche le document après le terminal au lieu d'avant la consigne.
  Il ne sert pas dans un quiz.
- **`extrait`** montre un texte qui se remplit pendant la saisie. `{champ:ligne}` prend la réponse du critère `ligne`.
  Pour un choix, c'est son texte, sans mise en forme. Un champ vide affiche « à compléter ».
- **Le signe `|`** annonce un texte de plusieurs lignes, sans guillemets. Il garde `#` et `"` tels quels.
  Chaque ligne est décalée de deux espaces par rapport au nom du champ. Le texte finit à la première ligne qui ne
  l'est plus. **Si la première ligne du texte commence elle-même par des espaces,** écrire `|2` : sans ce `2`, un relevé
  aligné à droite est refusé.

### Les critères

| `controle` | Champs |
| --- | --- |
| `element` | `chemin`, `type` : `repertoire`, `fichier` ou `fichier-vide` |
| `droits` | `chemin`, `droits` : les neuf droits demandés, par exemple `"640"` |
| `repertoire-courant` | `chemin` |
| `reponse` | `forme`, `texte` (la question) et les champs de l'une des six formes |

Tous ont aussi `id`, `rappel` (ce que demande la consigne, sans la solution), `relire` et, s'il y a lieu, `erreurs`.
Dans une étape, `relire` s'écrit aussi pour chaque critère.

**Les erreurs prévues.** Pour `reponse`, elles s'écrivent comme dans un quiz. Pour les autres critères, chaque erreur
nomme un constat de [LAB-001-F04](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-verification.md) :

| `constat` | Précision à ajouter |
| --- | --- |
| `chemin-bloque` | `cas` : `fichier-a-la-place` ou `repertoire-a-la-place`. Sans cette ligne, le site emploie son texte commun |
| `majuscules`, `mauvais-emplacement`, `mauvais-repertoire` | Aucune |
| `droit-en-trop`, `droit-manquant` | `classe` : `proprietaire`, `groupe` ou `autres` ; `droit` : `r`, `w` ou `x`. Sans `droit`, n'importe lequel des trois |

**Exemple.** Dans la leçon 10, `650` donne au groupe un droit d'exécution en trop. Le message « Le groupe peut encore
modifier ce fichier » serait faux : l'auteur l'écrit donc avec `droit: w`.

### Le contrôle rejoue l'exercice

Il part chaque fois d'une copie neuve du départ, envoie les commandes **et** une réponse à chaque champ (DEC-014) :

| Essai | Résultat exigé |
| --- | --- |
| Corrigé | Tous les critères atteints, aucune commande refusée |
| Autre démarche juste | Tous les critères atteints |
| Erreur prévue | Son message s'affiche sur ce critère ; l'exercice n'est pas réussi |
| Départ sans rien faire, ajouté par le contrôle | L'exercice n'est pas réussi |

L'auteur n'écrit que les essais du terminal. Pour les champs, le contrôle les fabrique avec `attendu`, `acceptes` et
`erreurs` : il joue les commandes du corrigé, met une réponse fausse dans un champ et de bonnes réponses dans les
autres. Un essai du terminal peut donner ses propres réponses avec `reponses` ; sinon, les bonnes sont envoyées.

**Un essai d'erreur cite l'`id` de l'erreur.** Dans la leçon 10, `660` et `777` donnent tous deux un droit en trop. Le
contrôle doit savoir lequel des deux messages attendre.

## Un parcours, un projet et les autres contenus

```yaml
id: introduction-linux
etat: brouillon
titre: "Introduction à Linux"
phrase: "Découvrir les parties d'un système Linux embarqué."
objectif: "Comprendre qui fait quoi dans un système Linux embarqué."
niveaux: [0]
avant: []
modules:
  - id: introduction-linux-module
    titre: "Introduction à Linux"
    phrase: "Reconnaître un système embarqué et ses composants."
    lecons: [intro-systeme-embarque, intro-microcontroleur]
projets: []
```

| Contenu | Champs |
| --- | --- |
| **Parcours** | `id`, `etat`, `titre`, `phrase`, `objectif`, `niveaux` (3 et 4 pour « Bootloader et Device Tree »), `avant` (comme une leçon), `modules`, `projets` avec la leçon que chacun suit (`apres`). La durée est la somme de celles des leçons publiées |
| **Module** | `id`, `titre`, `phrase`, `lecons` dans l'ordre |
| **Projet** (`projet.md`) | `id`, `etat`, `titre`, `phrase`, `objectif`, `duree`, `lecons` conseillées, `etapes` dans l'ordre, `sources`, `production`, `depart` et `documents` si plusieurs étapes les partagent. Le texte a trois passages obligatoires : `contexte`, `architecture` et `simulation` |
| **Étape** (un fichier YAML) | Les champs d'un exercice vérifié, sans `objectifs`, plus `montre` et `verifie` (la grille) et, s'il y a lieu, `partie`. Elle suit l'état de son projet. `depart: projet` reprend le système commun |
| **Notion** | Ceux du [glossaire](../02_FUNCTIONAL_SPECIFICATIONS/EDU-003-glossaire.md) : `id`, `etat`, `nom`, `langue`, `autres-noms`, `definition`, `exemple`, `lecons`, `projets`, `source` |
| **Ressource** | Ceux d'[EDU-001-F03](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md) : `id`, `etat`, `titre`, `organisme`, `officielle`, `sujet`, `langue`, `acces`, `version`, `adresse`, `derniere-version`, `famille`, `verifiee`, `titre-constate`, `adresse-constatee`, `suivi`. `a-remplacer` retire le lien du site ; `adresse` devient alors facultative |
| **Figure** | `id`, `nom`, `role` (`informative` ou `decorative`), `legende`, `description`, `sources` pour un schéma technique, `licence` si elle est reprise |
| **Badge** | `id`, `nom`, `langue`, `condition`, `annonce`, `regle` (`lecons-du-module` ou `exercices-du-module`), `module`, `type` d'exercice, `retire` |
| **Commande** | `nom`, `phrase` à l'infinitif, `lecon` principale et `passage` qui l'explique, pour la recherche |
| **Points** | Une valeur pour `quiz`, `exercice`, `lecon` et `projet` ; `date` et `raison` du dernier changement |
| **Fiche de licence** | Ceux d'[OSS-001-F01](../02_FUNCTIONAL_SPECIFICATIONS/OSS-001-licence-attribution.md), dans `licences/` |

**Relire, dans une étape.** Une étape n'a pas de cours. `relire` y est une liste de leçons, avec un passage si besoin :
`relire: [{ lecon: identifiant, passage: nom-du-passage }]`.

### La production d'un projet

Le projet dit ce que l'élève obtient à la fin. Chaque étape dit ce qu'elle y ajoute.

```yaml
# Dans l'en-tête de projet.md
production:
  sorte: fichier
  nom: "boitier-07.dts"
  note: "Ce fichier a besoin de `carte.dtsi` et de `gpio.h` ; il décrit une carte inventée."
  modele: |
    &uart0 {
      status = "okay";
    };

    {partie:port}

# Dans le fichier de l'étape 3
partie:
  id: port
  nom: "Port de service"
  a-completer: "/* Étape 3 : port de service, à compléter */"
  texte: |
    &uart1 {
      status = "okay";
    };
```

- **`sorte`** : `fichier`, un texte complété à des endroits précis, avec `modele` ; ou `fiche`, une rubrique par étape,
  dans l'ordre des étapes, sans `modele`.
- **`{partie:port}`** est seul sur sa ligne. Le site le remplace par `texte` si l'étape est réussie, sinon par
  `a-completer`. Le décalage du repère s'ajoute à chaque ligne non vide, et le retour à la ligne final est ignoré.
  Une fiche affiche « À compléter » sans que l'auteur l'écrive.
- **`partie`** peut aussi avoir une `figure`. Son `nom` est lu dans le message de réussite.
- **Le contrôle** exige une étape pour chaque `{partie:…}` du modèle, et l'inverse.
- Le corrigé de l'étape affiche aussi sa partie.
- **`montre-production: true`,** dans une étape, affiche les parties déjà remplies des autres étapes. Celle de
  l'étape en cours reste cachée avant la réussite ou le corrigé.

**Un document partagé.** `documents` peut aussi être écrit dans `projet.md`, par exemple pour une fiche de câblage. Il
apparaît dans les ressources du projet. Une étape le reprend avec `- { projet: cablage }`, et peut changer `replie`.
Les fichiers de départ d'un projet ne sont pas recopiés : `- { production: depart }` montre le modèle avec ses
lignes `a-completer`.

**Placer un projet dans un parcours :** `projets: [{ id: decouvrir-systeme, apres: lire-journal }]`. Ces deux
identifiants sont inventés.

**Textes du site.** `textes/fr/` a un fichier YAML par partie. Chaque texte a un nom de rôle. Un texte qui dépend d'un
nombre a deux formes, `un` et `autres`.

## La liste des identifiants

Une ligne par contenu entré dans `main`. Elle ne disparaît jamais.

```yaml
- { nature: lecon, id: intro-chemin-temperature, fr: jamais-publie }
- { nature: lecon, id: ancien-nom, fr: change, vers: nouveau-nom }
- nature: lecon
  id: lecon-retiree
  fr: retire
  titre: "Son dernier titre"
  raison: "Remplacée par une leçon plus claire."
  dans: introduction-linux
  remplacee-par: autre-lecon
```

- **Chaque étape de projet a sa ligne.** Retirer une étape : `retire` dans cette liste, et l'ôter de `etapes`.
- **Un état par langue :** `jamais-publie`, `publie`, `change` ou `retire`.
- **`dans`** nomme le projet d'une étape, ou le parcours d'une leçon, d'un module ou d'un projet. Obligatoire quand
  l'un de ces quatre contenus est retiré. Obligatoire aussi pour `change`, si c'est une étape ou un module : leur
  adresse en dépend.
- **Un quiz, un exercice ou une étape retirés** gardent leur dernière `version`. S'ils reviennent, elle ne diminue pas.
  La ligne d'un quiz retiré garde aussi ses `questions-retirees`.
- **`change`** renvoie vers la nouvelle adresse. Il ne transfère aucune réussite (`CORE-001-F01`).
- **L'adresse n'est pas répétée :** elle se calcule avec la nature, l'identifiant, `dans` et la langue. Cette liste
  sert donc aussi à fabriquer les renvois et les pages « n'est plus publiée » (`CORE-001-F01`).
- **Un contenu retiré** peut perdre son fichier. Sa ligne garde ce qu'il faut pour l'expliquer. **Un badge retiré**
  garde le sien, car des élèves l'ont obtenu.

## La liste des relectures

Pour chaque contenu et chaque langue : une relecture, plus une exception `forme` ou `retrait` au maximum. `meme-sens`
est une ligne à part : elle garde la version, mais ne remplace jamais une relecture. Champs :
`nature`, `id`, `langue`, `sorte` (`relecture`, `forme`, `retrait` ou `meme-sens`), `empreinte`, `date` et, s'il y a
lieu, `nom`, `par-son-auteur`, `ancienne-empreinte` et `raison`. La relecture d'une traduction ajoute
`empreinte-francais`, celle du texte comparé. Seul le mainteneur
accepte ces lignes ([OPS-001-F03](../02_FUNCTIONAL_SPECIFICATIONS/OPS-001-contenu-dependances.md)).

## Une autre langue, plus tard

**Le français sert de référence.** Un fichier anglais contient seulement des textes, retrouvés par leur
identifiant. Il ne contient ni bonne réponse, ni critère, ni version, ni ordre. Une traduction ne peut donc pas
changer la correction par erreur. Seule exception : les mots acceptés dans une réponse de forme `texte`.

Les indices, les phrases du résumé, les points `a-retrouver`, les connaissances d'`avant` et les sources n'ont pas
d'identifiant : leur rang sert de repère. Le contrôle exige le même nombre dans les deux langues. Il ne voit pas deux
indices inversés : changer un ordre en français demande donc de relire la traduction.

## Règles d'écriture

1. **Un texte s'écrit entre guillemets droits** `"…"`, ou après `|` s'il a plusieurs lignes. Les identifiants peuvent
   s'en passer. À l'intérieur des guillemets, `"` s'écrit `\"` et `\` s'écrit `\\`. Pour du code, préférer `|`.
2. **Droits, versions d'outil, dates, adresses et réponses attendues :** toujours entre guillemets.
   Seule exception : le numéro `version` d'un quiz, d'un exercice ou d'une étape est un nombre entier sans guillemets :
   1, puis 2, puis 3.
3. **Un commentaire est seul sur sa ligne.** Un `#` placé après une valeur est refusé : il pourrait couper un texte
   comme `propriété #reg`. Dans un texte entre guillemets ou après `|`, `#` est permis.
4. **Un champ inconnu est refusé.** Une faute de frappe ne passe donc pas inaperçue. Un champ obligatoire peut manquer
   dans un brouillon ; il est exigé pour passer à `a-publier`.
5. **Pas de raccourcis YAML** (`&`, `*`, `<<`) ni de types spéciaux (`!`).
6. **Dans un champ court,** Markdown se limite au code, à l'important et au passage à la ligne. Tous les champs sont
   courts, sauf le cours, le texte de `projet.md`, les documents de nature `texte` et
   les parties d'une fiche.
7. **Le code n'est jamais du Markdown.** `modele`, `extrait`, `a-completer`, les parties d'un fichier, les documents de
   code et les fichiers du départ sont affichés tels quels. Une ligne à cocher l'est aussi avec `numerotees: true`.
8. **Un message d'erreur** peut contenir `{chemin}`, `{repertoire}` ou `{nom}`, rien d'autre.

**Exemple de refus :** « `intro-chemin-temperature-quiz.yaml`, ligne 9 : `attendu` doit être entre guillemets.
Écrivez "8,5". »

## Du dépôt au navigateur

| Fichier produit | Contenu | Chargé quand |
| --- | --- | --- |
| Page | Le cours, déjà mis en forme | L'élève l'ouvre |
| Catalogue | Ordre, titres, identifiants, types d'exercice, badges, points et seuil ; titre et parcours des contenus retirés. Ni cours, ni réponses | Il ouvre l'accueil ou une activité |
| Activités d'une leçon | Quiz et exercice | Il ouvre la leçon |
| Étape d'un projet | L'étape | Il ouvre l'étape |
| Index de recherche, glossaire | Titres, mots, définitions. Ni quiz, ni corrigé | Il cherche ou ouvre une définition |

Un brouillon jamais publié n'est dans aucun de ces fichiers. Les réponses des quiz publiés, elles, arrivent dans le
navigateur : c'est la limite acceptée d'un site sans serveur (DEC-010).

**Les contrôles sont écrits pour le projet,** avec un seul paquet : `yaml`, employé à la fabrication seulement. Les
mêmes petites fonctions contrôlent aussi la progression dans le navigateur, où aucun paquet n'est permis (DEC-060).

## Choix acceptés (DEC-061)

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| YAML pour les quiz, exercices et listes ; Markdown pour les cours | Se lit et se relit sans outil. Limite : des pièges, d'où les règles d'écriture. | JSON : plus sûr, mais pénible pour du texte. |
| Paquet `yaml`, à la fabrication ; **complète DEC-059** | Il donne le numéro de ligne des erreurs. | Écrire notre propre lecteur. |
| Guillemets obligatoires et `#` refusé après une valeur | L'essai a perdu un morceau de texte sans erreur. | Faire confiance à la relecture. |
| Liens courts (`notion:`, `figure:`, `langue:`) et `{#passage}` | Pas de HTML ; lisible sur GitHub. | Une extension Markdown plus riche. |
| Nom de passage écrit pour chaque titre | Le lien survit à un changement de titre. | Nom automatique. |
| Nature de chaque code ou sortie obligatoire | Une sortie inventée n'est jamais prise pour une vraie. | Une phrase écrite à la main. |
| Quiz et exercice sans état propre | Une leçon se publie en une fois. | Un état chacun. |
| `documents` et `extrait` dans l'exercice, en YAML | Une seule façon de faire pour une leçon et une étape. | Un fichier Markdown à part. |
| Système et documents communs écrits dans le projet | Une seule copie à corriger. | Les recopier dans chaque étape. |
| Tableau ou extrait permis dans une question de quiz | Lire un relevé est un but de plusieurs leçons. | Tout décrire en phrases. |
| Parties de la production écrites dans les étapes | Chaque étape porte ce qu'elle ajoute. | Tout écrire dans le projet. |
| Groupe principal écrit dans le départ | Un élève peut avoir plusieurs groupes. | Prendre le premier de la liste. |
| Indices, résumé et sources traduits d'après leur rang | Pas d'identifiant de plus à écrire. | Un identifiant pour chacun. |
| Quiz de 3 à 20 questions ; **précise DEC-010** | Évite une page trop longue. | Pas de maximum. |
| Traduction limitée aux textes ; **précise DEC-048** | Une traduction ne peut pas changer la correction. | Copier tout le fichier. |
| Une seule liste pour identifiants, renvois et retraits ; **précise DEC-030 et DEC-047** | Un seul endroit à tenir. | Une liste à part pour les adresses. |
| Contrôles écrits pour le projet | Mêmes règles à la fabrication et dans le navigateur. | Zod, déjà employé par Astro, pour la fabrication. |
| `figures/`, `catalogue.yaml` et les deux listes ajoutés ; **complète DEC-060** | Ces contenus n'avaient pas de place. | Les ranger dans `lecons/`. |

## Contrôles à écrire

TEST-OPS-001-52 à 55 (`OPS-001-F03`) en reprennent l'essentiel. Chacun de ces points est à écrire avec un exemple juste et un exemple faux : `#` après une valeur ; droits, version d'outil ou réponse sans guillemets ; champ inconnu ; titre sans nom de passage ; code sans nature ; leçon placée dans deux
modules ; quiz employé par deux leçons ; prérequis en boucle ; identifiant déjà pris par une autre nature ; contenu
changé sans nouvelle version ni « même sens » ; version d'activité entière, au plus 9 007 199 254 740 991, acceptée,
version d'outil numérique refusée ; attendu `"8,5"` comparé à `8.5` en anglais et à `8,5` en français ; exercice de
lecture sans réponse type, points à retrouver ou erreur probable refusé ; association d'exercice ne révélant pas les
paires fausses ; exercice vérifié sans erreur prévue ; erreur prévue du terminal sans essai ; corrigé dont une
commande est refusée ; `{champ:…}` ou `{partie:…}` sans correspondance ; projet sans l'un de ses trois passages ;
contenu à publier sans parent, ou avec deux ; projet placé après une leçon d'un autre parcours ; question retirée
réutilisée ; version qui diminue ; deux erreurs du même critère ou de la même question
sous le même `id` ; étape, leçon, module ou projet
retiré sans `dans` ; question de quiz `valeur` ou `association` sans erreur prévue ;
leçon sans « À retenir » ou schéma sans description ; figure SVG avec contenu actif, ressource ou
référence extérieure (TEST-OPS-001-60) ; traduction avec un indice de moins.

**À essayer au premier lot de code :** la leçon témoin écrite dans ce format, avec le nouveau moteur Markdown
d'Astro 7. Les noms de passage et les liens courts demandent une petite extension ; elle n'a pas été essayée.

**À arbitrer, signalé à la relecture de ce modèle, pas décidé :** l'en-tête contrôlé et celui que la page emploie
viendraient de la même lecture ; sinon le contrôle pourrait accepter ce que le site lit autrement.
