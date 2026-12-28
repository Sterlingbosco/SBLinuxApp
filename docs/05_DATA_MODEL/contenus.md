# Écrire les contenus

Phase documentaire 5 · **Proposition à arbitrer, rien n'est développé** · Complète le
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

Puis il ajoute la leçon à sa place dans `contenu/fr/parcours/introduction-linux.yaml`. **Le nom du fichier est
toujours l'identifiant.**

| Dossier ou fichier | Contenu | Écriture |
| --- | --- | --- |
| `contenu/fr/lecons/` | Une leçon par fichier | Markdown, avec un en-tête |
| `contenu/fr/quiz/`, `exercices/` | Un par fichier | YAML |
| `contenu/fr/parcours/` | Un parcours, ses modules et ses projets | YAML |
| `contenu/fr/projets/<id>/` | `projet.md`, puis un fichier par étape | Markdown et YAML |
| `contenu/fr/glossaire/`, `ressources/` | Une notion ou une ressource par fichier | YAML |
| `contenu/fr/figures/` | Un dessin SVG et sa description, sous le même nom | SVG et YAML |
| `contenu/fr/catalogue.yaml` | Ordre des parcours, points, seuil des quiz, badges | YAML |
| `contenu/identifiants.yaml` | Tous les identifiants déjà employés | YAML |
| `contenu/relectures.yaml` | Qui a relu quoi, et quand | YAML, **fichier sensible** |

Les trois dernières lignes et le dossier `figures/` s'ajoutent aux dossiers de DEC-060.

## Une leçon

```markdown
---
id: intro-chemin-temperature
etat: brouillon
titre: "Du capteur à l'écran : qui fait quoi sous Linux ?"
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
    verifiee: "2026-12-26"
---

## Pourquoi l'écran affiche-t-il 23,5 °C ? {#chemin-mesure}

Le [noyau](notion:noyau) est la partie du système qui gère le matériel…
```

| Champ | Règle |
| --- | --- |
| `id` | Le nom du fichier |
| `etat` | `brouillon` ou `a-publier`. Le quiz et l'exercice suivent l'état de leur leçon |
| `titre` | Du texte simple |
| `niveau` | Un nombre de 0 à 13, comme dans le programme du cahier |
| `duree` | En minutes, de 1 à 120. Indicative |
| `programme` | Les chapitres du cahier traités, par exemple `N0.6` |
| `objectifs` | 1 ou plus, chacun avec `id` et `texte` |
| `avant` | Leçons conseillées avant, ou connaissances écrites. `[]` veut dire « aucun » |
| `quiz`, `exercice` | Un identifiant chacun |
| `resume` | 1 à 5 phrases, affichées après le quiz (DEC-057) |
| `sources` | 1 ou plus. Les autres champs sont ceux d'[EDU-001-F03](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md) |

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
| Placer une figure | `![Chemin de la mesure](figure:chemin-mesure-lm75)`, seule sur sa ligne |
| Signaler un mot étranger | `[boot loader](langue:en)` |

- **Chaque titre a son nom de passage,** écrit par l'auteur. Sans lui, le contrôle refuse : le nom automatique
  changerait avec le titre.
- **Un code ou une sortie dit ce qu'il est,** juste après les trois accents graves : `commande`, `extrait`,
  `schema`, `sortie-inventee` ou `sortie-outil`. Le site affiche la mention qui convient. Pour `sortie-outil`,
  l'outil et sa version suivent : `sortie-outil dtc 1.7.2`.

## Un quiz

```yaml
id: intro-chemin-temperature-quiz
version: 1
questions:
  - id: conversion
    forme: valeur
    objectif: convertir
    texte: "Le programme lit maintenant `8500`. Quelle température afficher ?"
    unite: "°C"
    attendu: "8,5"
    explication: "L'unité est le millième de degré : 8 500 ÷ 1 000 = 8,5 °C."
    relire: lecture-valeur
    erreurs:
      - reponse: "85"
        message: "85 correspond à une division par 100."
```

Un quiz a de 3 à 20 questions. Au lancement, trois formes : `choix`, `valeur` et `association`.

| Champ d'une question | Règle |
| --- | --- |
| `id`, `forme`, `objectif`, `texte` | Obligatoires. L'objectif existe dans la leçon |
| Champs de la réponse | Selon la forme, voir le tableau suivant |
| `explication` | Obligatoire : la bonne réponse et le raisonnement |
| `relire` | Un passage de la leçon |
| `erreurs` | Les erreurs prévues, dans l'ordre où le site les essaie |

### Les six formes de réponse

Les trois dernières servent seulement dans un exercice ou une étape.

| Forme | Ce que l'auteur donne | Une erreur prévue désigne |
| --- | --- | --- |
| `choix` | `choix` : 2 à 6 réponses avec `id` et `texte` ; `bonne` : un identifiant | Chaque mauvais choix a son `message` |
| `valeur` | `attendu` ; `unite` si elle existe ; `ecart` accepté, « 0 » par défaut | `reponse` |
| `association` | `choix` et `paires` ; chaque paire a `id`, `texte` et `bonne` | `paires` : les réponses fausses reconnues |
| `ordre` | `etapes` avec `id` et `texte` ; `avant` : les couples dont l'ordre compte | `inverse` : un couple |
| `lignes` | `lignes` avec `id` et `texte` ; `bonnes` : des identifiants | `oubliee` ou `en-trop` : une ligne |
| `texte` | `acceptes` : toutes les écritures justes | `reponse` |

**Une valeur attendue s'écrit entre guillemets :** `"8,5"`, `"0x48"`. Pour la forme `valeur`, `attendu`, `ecart`
et les réponses des erreurs prévues sont lus selon la règle française, puisque le français est la référence,
**jamais selon la langue de la page**. Les réponses de l'élève suivent la règle de la page ; la comparaison porte
sur les valeurs obtenues.
Ainsi, l'attendu français `"8,5"` reste 8,5 en anglais : `8.5` est juste ; `8,5` est une saisie à corriger, pas une
réponse fausse (`I18N-001-F02`). Une valeur montrée dans une explication traduite est écrite pour cette langue.

**Reconnaître une erreur n'est pas la montrer.** Les identifiants de paires, couples ou lignes servent à choisir
le message, pas à le composer. En exercice, un seul message par critère ; pour une association, seulement le nombre
de paires à revoir, sans les nommer (`EDU-002-F04`). Dans un quiz, chaque paire fausse est nommée.

**Quand augmenter `version` ?** Quand la bonne réponse, la question, un critère ou l'état de départ change de sens.
Pas pour une faute de frappe, une explication plus claire ou une traduction. La première version est 1. En cas de
changement, le contrôle demande : nouvelle version, ou « même sens » écrit dans la PR. Cette règle vaut aussi pour
les exercices et les étapes de projet.

## Un exercice

```yaml
id: commandes-creer-arborescence-exercice
version: 1
type: terminal
objectifs: [creer-arborescence]
consigne: "Créez un répertoire `logs` et, dans un répertoire `config`, un fichier vide `reseau.conf`."
depart:
  utilisateur: eleve
  groupes: [eleve]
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
      - constat: mauvais-emplacement
        message: "`reseau.conf` existe, mais dans `{repertoire}`. La consigne le demande dans `config`."
indices:
  - "Une commande crée un répertoire, une autre un fichier vide. Laquelle pour chaque élément ?"
corrige:
  texte: "Le répertoire `config` doit exister avant le fichier qu'il contient."
  commandes: ["mkdir logs config", "touch config/reseau.conf"]
```

| Champ | Règle |
| --- | --- |
| `type` | `terminal`, `exercice` ou `lecture` |
| `objectifs`, `consigne`, `indices`, `corrige` | Obligatoires pour les trois types |
| `depart` | Obligatoire pour `terminal`. Un fichier a aussi `texte`. `processus` si l'exercice emploie `ps` |
| `criteres` | Obligatoires, sauf pour `lecture` |
| `a-retrouver` | Pour `lecture` : les points que l'élève doit reconnaître dans sa réponse |
| `erreur-probable` | Texte obligatoire pour `lecture`, avec l'erreur la plus probable expliquée. `corrige.texte` donne la réponse type ; le site ne note pas la réponse de l'élève (`EDU-002-F04`) |

**Les critères.** `element` : un fichier ou un répertoire existe. `droits` : les droits sont exacts.
`repertoire-courant` : le terminal est au bon endroit. `reponse` : un champ, avec l'une des six formes ci-dessus. Les
constats sont ceux de [LAB-001-F04](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-verification.md).

**Le contrôle joue le corrigé.** Il exécute `corrige.commandes` dans le terminal simulé, ou envoie les bonnes
réponses. Tous les critères doivent être atteints. Au départ, au moins un ne doit pas l'être.

## Un parcours, un projet et les autres contenus

```yaml
id: introduction-linux
etat: brouillon
titre: "Introduction à Linux"
objectif: "Comprendre qui fait quoi dans un système Linux embarqué."
niveau: 0
modules:
  - id: introduction-linux-module
    titre: "Introduction à Linux"
    lecons: [intro-systeme-embarque, intro-microcontroleur]
projets: []
```

| Contenu | Champs |
| --- | --- |
| **Parcours** | `id`, `etat`, `titre`, `objectif`, `niveau`, `modules`, `projets` avec la leçon que chacun suit (`apres`). La durée est la somme de celles des leçons publiées |
| **Module** | `id`, `titre`, `lecons` dans l'ordre |
| **Projet** (`projet.md`) | `id`, `etat`, `titre`, `objectif`, `lecons` conseillées, `etapes` dans l'ordre, `sources`, `production` : `fiche` ou `fichier`. Le texte décrit la situation et ce qui est simulé |
| **Étape** | Les champs d'un exercice vérifié, plus `titre`, `montre`, `verifie` (la grille) et, s'il y a lieu, `partie` de la production |
| **Notion** | Ceux du [glossaire](../02_FUNCTIONAL_SPECIFICATIONS/EDU-003-glossaire.md) : `id`, `etat`, `nom`, `langue`, `autres-noms`, `definition`, `exemple`, `lecons`, `projets`, `source` |
| **Ressource** | Ceux d'[EDU-001-F03](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md) |
| **Figure** | `id`, `nom`, `role` (`informative` ou `decorative`), `legende`, `description`, `licence` si elle est reprise |
| **Badge** | `id`, `nom`, `langue`, `condition`, `annonce`, `regle` (`lecons-du-module` ou `exercices-du-module`), `module`, `type` d'exercice, `retire` |
| **Points** | Une valeur pour `quiz`, `exercice`, `lecon` et `projet` ; `date` et `raison` du dernier changement |
| **Fiche de licence** | Ceux d'[OSS-001-F01](../02_FUNCTIONAL_SPECIFICATIONS/OSS-001-licence-attribution.md), dans `licences/` |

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
  remplacee-par: autre-lecon
```

- **Un état par langue :** `jamais-publie`, `publie`, `change` ou `retire`.
- **L'adresse n'est pas répétée :** elle se calcule avec la nature, l'identifiant et la langue. Cette liste sert donc
  aussi à fabriquer les renvois et les pages « n'est plus publiée » (`CORE-001-F01`).
- **Un contenu retiré** peut perdre son fichier. Sa ligne garde ce qu'il faut pour l'expliquer. **Un badge retiré**
  garde le sien, car des élèves l'ont obtenu.

## La liste des relectures

Une ligne par contenu et par langue : `nature`, `id`, `langue`, `sorte` (`relecture`, `forme` ou `retrait`),
`empreinte`, `date` et, s'il y a lieu, `nom`, `par-son-auteur`, `ancienne-empreinte` et `raison`. Seul le mainteneur
accepte ces lignes ([OPS-001-F03](../02_FUNCTIONAL_SPECIFICATIONS/OPS-001-contenu-dependances.md)).

## Une autre langue, plus tard

**Le français sert de référence.** Un fichier anglais contient seulement des textes, retrouvés par leur
identifiant. Il ne contient ni bonne réponse, ni critère, ni version, ni ordre. Une traduction ne peut donc pas
changer la correction par erreur. Seule exception : les mots acceptés dans une réponse de forme `texte`.

## Règles d'écriture

1. **Un texte s'écrit entre guillemets droits** `"…"`. Les identifiants peuvent s'en passer.
2. **Droits, versions d'outil, dates, adresses et réponses attendues :** toujours entre guillemets.
   Le numéro `version` d'un quiz, exercice ou étape est au contraire un entier positif représentable exactement
   en JavaScript (au plus 9 007 199 254 740 991), comme dans les exemples.
3. **Un commentaire est seul sur sa ligne.** Un `#` placé après une valeur est refusé : il pourrait couper un texte
   comme `propriété #reg`.
4. **Un champ inconnu est refusé.** Une faute de frappe ne passe donc pas inaperçue.
5. **Pas de raccourcis YAML** (`&`, `*`, `<<`) ni de types spéciaux (`!`).
6. **Dans un champ court,** Markdown se limite au code, à l'important et au passage à la ligne.
7. **Un message d'erreur** peut contenir `{chemin}`, `{repertoire}` ou `{nom}`, rien d'autre.

**Exemple de refus :** « `intro-chemin-temperature-quiz.yaml`, ligne 9 : `attendu` doit être entre guillemets.
Écrivez "8,5". »

## Du dépôt au navigateur

| Fichier produit | Contenu | Chargé quand |
| --- | --- | --- |
| Page | Le cours, déjà mis en forme | L'élève l'ouvre |
| Catalogue | Ordre, titres, identifiants, types d'exercice, badges, points et seuil. Ni cours, ni réponses | Il ouvre l'accueil ou une activité |
| Activités d'une leçon | Quiz et exercice | Il ouvre la leçon |
| Étape d'un projet | L'étape | Il ouvre l'étape |
| Index de recherche, glossaire | Titres, mots, définitions. Ni quiz, ni corrigé | Il cherche ou ouvre une définition |

Un brouillon jamais publié n'est dans aucun de ces fichiers. Les réponses des quiz publiés, elles, arrivent dans le
navigateur : c'est la limite acceptée d'un site sans serveur (DEC-010).

**Les contrôles sont écrits pour le projet,** avec un seul paquet : `yaml`, employé à la fabrication seulement. Les
mêmes petites fonctions contrôlent aussi la progression dans le navigateur, où aucun paquet n'est permis (DEC-060).

## À arbitrer

| Choix proposé | Pourquoi | Alternative |
| --- | --- | --- |
| YAML pour les quiz, exercices et listes ; Markdown pour les cours | Se lit et se relit sans outil. Limite : des pièges, d'où les règles d'écriture. | JSON : plus sûr, mais pénible pour du texte. |
| Paquet `yaml`, à la fabrication ; **complète DEC-059** | Il donne le numéro de ligne des erreurs. | Écrire notre propre lecteur. |
| Guillemets obligatoires et `#` refusé après une valeur | L'essai a perdu un morceau de texte sans erreur. | Faire confiance à la relecture. |
| Liens courts (`notion:`, `figure:`, `langue:`) et `{#passage}` | Pas de HTML ; lisible sur GitHub. | Une extension Markdown plus riche. |
| Nom de passage écrit pour chaque titre | Le lien survit à un changement de titre. | Nom automatique. |
| Nature de chaque code ou sortie obligatoire | Une sortie inventée n'est jamais prise pour une vraie. | Une phrase écrite à la main. |
| Quiz et exercice sans état propre | Une leçon se publie en une fois. | Un état chacun. |
| Quiz de 3 à 20 questions ; **précise DEC-010** | Évite une page trop longue. | Pas de maximum. |
| Traduction limitée aux textes ; **précise DEC-048** | Une traduction ne peut pas changer la correction. | Copier tout le fichier. |
| Une seule liste pour identifiants, renvois et retraits ; **précise DEC-030 et DEC-047** | Un seul endroit à tenir. | Une liste à part pour les adresses. |
| Contrôles écrits pour le projet | Mêmes règles à la fabrication et dans le navigateur. | Zod, déjà employé par Astro, pour la fabrication. |
| `figures/`, `catalogue.yaml` et les deux listes ajoutés ; **complète DEC-060** | Ces contenus n'avaient pas de place. | Les ranger dans `lecons/`. |

## Contrôles à écrire après accord

Dans `OPS-001-F03`, chacun avec un exemple juste et un exemple faux : `#` après une valeur ; droits, version ou
réponse sans guillemets ; champ inconnu ; titre sans nom de passage ; code sans nature ; leçon placée dans deux
modules ; quiz employé par deux leçons ; prérequis en boucle ; identifiant déjà pris par une autre nature ; contenu
changé sans nouvelle version ni « même sens » ; version d'activité entière acceptée, version d'outil numérique
refusée ; attendu `"8,5"` comparé à `8.5` en anglais et à `8,5` en français ; exercice de lecture sans réponse type,
points à retrouver ou erreur probable refusé ; association d'exercice ne révélant pas les paires fausses.

**À essayer au premier lot de code :** la leçon témoin écrite dans ce format, avec le nouveau moteur Markdown
d'Astro 7. Les noms de passage et les liens courts demandent une petite extension ; elle n'a pas été essayée.
