# Lots 0 et 1 : préparer, puis prouver

Phase documentaire 8 · **Accepté le 31 décembre 2026 (DEC-062), rien n'est développé** · Suite du
[plan de développement](plan-de-developpement.md), qui explique les colonnes et la règle « fini ».

**◆** : le fichier est sensible, le mainteneur lit la PR avant la fusion.
**Partielle** : la tâche ne termine pas encore la tâche fonctionnelle ; ses cas de recette complets arrivent plus tard.
**partiels** : ces cas sont joués pour la partie possible, puis terminés par la tâche indiquée.
**P07**, par exemple, renvoie à une preuve numérotée du [contrat du terminal](../06_LABS/terminal-simule.md) ou
des [illustrations](../06_LABS/visualisations.md).

## Lot 0 — Avant d'écrire du code

**Objectif :** lever ce qui bloque le premier fichier de code. Ces points demandent une personne.

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **0.1** Fusionner les contrôles des documents | PR nº 39 lue par le mainteneur, remise à jour, fusionnée ; contrôle « Documents » obligatoire. Rien d'autre dans cette PR. | `scripts/`, `.github/` ◆ | — | M | **Personne** |
| **0.2** Décider du catalogue et du format de leçon | `EDU-001` et `EDU-002-F01` acceptés, ou corrigés. Le code en dépend directement. | les deux fiches | — | S | **Personne** |
| **0.3** Trancher les deux précisions du terminal | **Fait (DEC-062).** Retour à la ligne final d'un collage ; fins de ligne dans la limite d'une sortie. Écrit dans `LAB-001-F02` et `F03`. | les deux fiches | — | S | **Personne** |
| **0.4** Autoriser le début du code | Accord écrit du mainteneur : l'accord permanent (DEC-043) ne couvre que la documentation. Phases documentaires 9 à 11 finies. Dire qui lit les PR de code. | audit | 0.2 | S | **Personne** |
| **0.5** Faire essayer la leçon témoin | Un débutant suit la leçon ; une personne qui connaît Linux la relit. Bloque le lot 5, pas le lot 1. | compte rendu sans donnée personnelle | 0.2 | M | **Personne** |

**Fiches et recette du lot**

| Tâche | Exigences et tâches fonctionnelles | Cas de recette à réussir à la fin de la tâche |
| --- | --- | --- |
| 0.1 | OPS-001-T01, T03 | TEST-OPS-001-01 à 05, 09 à 13, 15 à 17 |
| 0.2 | EDU-001, EDU-002-F01 | Deux lignes d'audit : décision, date, et ce que le mainteneur a changé |
| 0.3 | LAB-001-F02, F03 | Fait : TEST-LAB-001-56 et 57 écrits dans les fiches ; joués en 1.26 et 4.14 |
| 0.4 | DEC-043 | Une ligne d'audit : accord, et règle de fusion des PR de code |
| 0.5 | EDU-002-T20 | Compte rendu du [protocole d'essai](../07_PEDAGOGIE/referentiel-mvp.md) ; corrections notées avant la tâche 5.1 |

## Lot 1 — La preuve

**Objectif :** une vraie leçon avec quiz et terminal, gardée hors connexion et mise à jour sans perte, avant d'en écrire 32.

### A. Fondations

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **1.1** Créer le projet minimal | Une page Astro fabriquée à partir de rien, aux chemins `/SBLinuxApp/` et `/`, avec un seul réglage. Versions exactes, aucun script d'installation. Pas encore de style. | `package.json`, `package-lock.json`, `.npmrc`, réglages d'Astro et de TypeScript, `src/pages/` ◆ | 0.4 | M | Critique |
| **1.2** Vérifier l'écriture et les frontières | ESLint refuse une partie qui en appelle une autre interdite, `innerHTML`, `insertAdjacentHTML` et `set:html`. Prettier et Vitest marchent, avec un exemple faux pour chaque refus. | réglages d'ESLint, Prettier, Vitest ◆ | 1.1 | M | Critique |
| **1.3** Lancer les mêmes contrôles dans GitHub | Une seule commande lance tout, en local et dans GitHub. `npm audit` compris ; aucun secret. | `.github/workflows/`, `.github/CODEOWNERS` ◆ | 1.2, 0.1 | M | Haute |
| **1.4** Poser la page commune | Gabarit, règle du navigateur, en-tête, menu, couleurs et tailles de DEC-058. Lisible à 360 px. Menus sans contenu inventé. | `src/gabarits/` ◆, `src/styles/`, `textes/fr/` | 1.1 | M | Haute |
| **1.5** Essayer dans un navigateur | Playwright ouvre la page dans Chromium, Firefox et WebKit ; axe y cherche des défauts ; un défaut mis exprès est trouvé. | `essais/`, réglage de Playwright ◆ | 1.3, 1.4 | M | Haute |

### B. Lire un contenu

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **1.6** Lire un fichier de contenu | YAML et en-tête Markdown lus sans être exécutés. Une erreur donne fichier, ligne et correction. Champ inconnu et `#` après une valeur refusés. | `outils/` ◆ | 1.2 | M | Critique |
| **1.7** Mettre un cours en page | Passages nommés, liens courts, nature des extraits, « À retenir ». HTML refusé. L'extension Markdown nécessaire n'a pas encore été essayée : commencer par elle. | `outils/`, `src/gabarits/` ◆ | 1.4, 1.6 | L | Critique |
| **1.8** Contrôler leçon, quiz et exercice | Le minimum pour la leçon 8 et la leçon témoin : champs exigés, références, au moins un exemple faux par règle. Le reste vient au lot 2. | `outils/` ◆ | 1.6 | M | Critique |
| **1.9** Écrire les deux leçons d'essai | Leçon 8 complète et leçon témoin, en `brouillon`. Elles servent à essayer le site ; elles ne sont pas publiées. | `contenu/fr/`, `contenu/identifiants.yaml` ◆ | 1.7, 1.8, 0.2 | M | Critique |
| **1.10** Produire les données des activités | Un fichier par leçon, avec son empreinte dans le nom, et un catalogue. Un brouillon n'y entre que pour un essai local. | `outils/` ◆ | 1.8 | M | Critique |

### C. Les règles, sans navigateur

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **1.11** Comprendre une valeur tapée | Nombre français, hexadécimal, mot : même réponse dans un quiz et un exercice. Un champ vide n'est pas une erreur. | `src/regles/` | 1.2 | S | Haute |
| **1.12** Corriger un quiz | Score, réussite, questions fausses et message adapté, pour les trois formes de question. | `src/regles/` | 1.11 | M | Haute |
| **1.13** Représenter les fichiers simulés | Arborescence en mémoire, chemins, droits, groupe principal. Un départ incorrect est refusé, jamais réparé. | `src/regles/` | 1.2 | M | Critique |
| **1.14** Découper une ligne tapée | Commande et arguments, ou refus expliqué. Au plus 4 096 caractères. Aucun effet sur les fichiers. | `src/regles/` | 1.2, 0.3 | M | Critique |
| **1.15** Simuler `pwd`, `cd`, `ls` | Sortie et explication séparées. Une sortie trop longue est refusée, pas coupée. | `src/regles/` | 1.13, 1.14 | M | Critique |
| **1.16** Simuler `mkdir` et `touch` | Plusieurs cibles, droits du répertoire et refus partiels. Rien n'est effacé après un refus. | `src/regles/` | 1.13, 1.14 | M | Critique |
| **1.17** Comparer le résultat aux critères | Bilan par critère, sans regarder les commandes employées. Erreur prévue reconnue. | `src/regles/` | 1.13, 1.11 | M | Critique |
| **1.18** Trouver ce qui est nouveau | Leçon terminée, points, badge. Le même résultat rejoué n'ajoute rien. Jamais de retrait. | `src/regles/` | 1.2 | M | Haute |
| **1.19** Contrôler une progression | Format 1 : champs, nombres, dates, limites. Un format plus récent est reconnu avant tout autre contrôle. | `src/regles/` | 1.2 | M | Haute |

### D. Les données de l'élève

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **1.20** Enregistrer une réussite | Un seul document, une seule opération, une des sept réponses prévues. Essayé avec deux onglets et un stockage refusé. | `src/donnees/` | 1.5, 1.18, 1.19 | L | Critique |
| **1.21** Convertir et effacer | Conversion d'un format d'essai ; effacement avec nouveau repère, même si les données sont illisibles. | `src/regles/`, `src/donnees/` | 1.20 | M | Haute |
| **1.22** Appliquer les réglages avant l'affichage | La taille du texte ne saute pas. Un choix non enregistré reste dans l'onglet. | `src/gabarits/` ◆, `src/donnees/` | 1.4 | M | Normale |

### E. Les activités

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **1.23** Démarrer une activité | Charger ses données, afficher, placer le focus, réessayer. Sans script, le cours reste lisible. | `src/activites/` | 1.5, 1.10 | M | Critique |
| **1.24** Afficher un quiz | Choix et valeurs, envoi, correction, nouvelle tentative, au clavier et au lecteur d'écran. | `src/activites/` | 1.12, 1.23 | M | Haute |
| **1.25** Associer des éléments | Au clavier et au toucher, sans glisser-déposer obligatoire. Marche sur une page traduite par le navigateur. | `src/activites/` | 1.24 | M | Haute |
| **1.26** Afficher le terminal | Saisie, sortie, bilan annoncé une fois, collage refusé expliqué. Aucune commande n'atteint l'ordinateur. La taille du départ (P14) est aussi contrôlée à la fabrication. | `src/activites/`, `outils/` ◆ | 1.15, 1.16, 1.23 | L | Critique |
| **1.27** Rappeler, compléter, aider | Historique de l'essai, noms de commandes, aide. Rien n'est gardé après l'essai. | `src/activites/` | 1.26 | M | Normale |
| **1.28** Vérifier et recommencer un exercice | Bilan, indices, corrigé, confirmation avant d'effacer un travail. À couper : 1.28a vérifier ; 1.28b indices, corrigé, recommencer. | `src/activites/` | 1.17, 1.26 | L | Critique |
| **1.29** Relier l'activité à la progression | Réussite, leçon terminée et points annoncés après l'écriture. En cas de refus, « Réessayer » ne compte pas deux fois. | `src/activites/` | 1.20, 1.24, 1.28 | M | Critique |

### F. Aller d'une page à l'autre

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **1.30** Créer les pages d'essai | Plan de parcours, autres leçons, recherche, glossaire, étape de projet, avec un texte neutre. Refusées dans un site publié. | `essais/` | 1.9 | S | Haute |
| **1.31** Savoir d'où vient l'élève | L'activité « suivi de la leçon » note la dernière leçon ouverte. Notes de passage, repère d'effacement, « Reprendre » inchangé après une aide. Limite connue : le menu du navigateur. | `src/activites/`, `src/donnees/`, `src/gabarits/` ◆ | 1.21, 1.23, 1.30 | L | Haute |
| **1.32** Revenir au même endroit | Retour retrouve la page, le passage et le lien quitté ; l'essai repart de zéro. | `src/gabarits/` ◆ | 1.30 | M | Haute |

### G. Sans réseau et mises à jour

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **1.33** Lister les fichiers à garder | `version.json` et une liste par version, avec numéro de format et empreintes. Un fichier oublié fait échouer la fabrication. | `outils/` ◆ | 1.9, 1.10 | M | Critique |
| **1.34** Garder une leçon | Tout télécharger, vérifier, puis seulement annoncer « Disponible ». Une interruption ne donne jamais une fausse annonce. | `src/hors-connexion/`, `src/gabarits/` ◆ | 1.5, 1.33 | L | Critique |
| **1.35** Répondre sans réseau | Page gardée, page non gardée, adresse inconnue, cache lent ou illisible : chacun sa réponse. | `src/hors-connexion/` ◆ | 1.34 | M | Critique |
| **1.36** Préparer une nouvelle version | À côté de l'ancienne, sans toucher aux pages ouvertes. Reprise après une coupure. | `src/hors-connexion/` ◆ | 1.35 | L | Critique |
| **1.37** Changer de version avec l'accord de l'élève | Deux onglets ouverts, aucun mélange, travail en cours protégé. | `src/hors-connexion/`, `src/gabarits/` ◆ | 1.21, 1.29, 1.31, 1.36 | M | Critique |
| **1.38** Sortir d'une version en panne | Fichier de secours, version à éviter, service worker réparé. Essayé avec un programme en erreur, puis muet. | `src/hors-connexion/` ◆ | 1.37 | L | Critique |
| **1.39** Nettoyer les anciennes versions | Jamais la version active, ni une version peut-être encore ouverte, ni la progression. | `src/hors-connexion/` ◆ | 1.38 | M | Normale |
| **1.40** Déclarer le site installable | Manifeste et icônes déjà acceptés. Pas encore de message qui propose l'ajout. | `public/`, `src/gabarits/` ◆ | 1.4 | S | Haute |

### H. Décider

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **1.41** Essayer sur de vrais appareils | Un iPhone et un Android, leçon rouverte sans réseau, dans l'onglet puis par l'icône ; NVDA, VoiceOver, TalkBack. Moyens déjà fixés par `OPS-001-F02` : câble pour Android, serveur local en `https` pour l'iPhone. | compte rendu | 1.25, 1.31, 1.32, 1.38, 1.40 | L | **Personne** |
| **1.42** Mesurer le poids et la protection | Scripts d'une leçon sous 60 ko compressés, mesure gardée. Un script étranger est bloqué dans les trois navigateurs. | `outils/` ◆, `essais/` | 1.25, 1.27, 1.31, 1.38 | S | Haute |
| **1.43** Essayer le vrai GitHub Pages | Pages neutres seulement, dans un dépôt temporaire : adresses profondes et réponse 404. Aucun cours. Dépôt créé et supprimé par le mainteneur. | dépôt temporaire | 1.3, 1.4 | S | **Personne** |
| **1.44** Écrire le bilan de la preuve | Chaque ligne du tableau « À prouver » a un résultat. Les durées des contrôles sont relevées. Le mainteneur décide : continuer, corriger, ou revoir un choix, et fixe la durée limite et les seuils (DEC-063). | `docs/04_ARCHITECTURE/` | 1.22, 1.25, 1.27, 1.39, 1.41, 1.42, 1.43 | S | **Personne** |

**Fiches et recette du lot**

| Tâche | Exigences et tâches fonctionnelles | Cas de recette à réussir à la fin de la tâche |
| --- | --- | --- |
| 1.1 | CORE-001-T01 | Partielle. Depuis un clone neuf : installer, fabriquer, ouvrir la page aux deux chemins |
| 1.2 | OPS-001-T02 | Partielle. Un exemple interdit par règle → refus nommé ; le corriger → vert ; TEST-OPS-001-58 |
| 1.3 | OPS-001-T02, T07 | TEST-OPS-001-06 à 08, 14 |
| 1.4 | UI-001-T01, T06, OPS-001-T08 | TEST-UI-001-01, 02 ; **partiels :** TEST-UI-001-16, 18 (fin en 1.28) ; TEST-UI-001-17 (fin en 4.1) |
| 1.5 | UI-001-T10 | Partielle. Page juste → vert dans les trois navigateurs ; défaut volontaire → rouge |
| 1.6 | OPS-001-T04 | Partielle. Champ inconnu, valeur coupée par `#`, YAML incorrect → fichier, ligne et correction ; exemple juste → accepté |
| 1.7 | EDU-002-T02, OPS-001-T04 | Partielle. Fichier d'essai avec deux passages, un lien court et un extrait → adresses, lien et nature affichés ; HTML → refus ; TEST-OPS-001-61 |
| 1.8 | EDU-002-T01, T05, T10 | Partielle. Un exemple faux par règle écrite dans cette tâche → refus nommé ; règles couvertes listées dans la PR |
| 1.9 | EDU-002-F01 | Les deux leçons passent la tâche 1.8 ; TEST-EDU-002-06 vérifié en lecture |
| 1.10 | EDU-001-T01 | Partielle. Même contenu fabriqué deux fois → mêmes empreintes ; un mot changé → autre nom de fichier |
| 1.11 | EDU-002-T06, T11 | **partiels :** TEST-EDU-002-08 (fin en 1.12) |
| 1.12 | EDU-002-T06, T18 | TEST-EDU-002-07, 08, 14, 36, 37, 39 ; **partiels :** TEST-EDU-002-38, 43 (fin en 1.28) ; TEST-EDU-002-44 (fin en 4.1) |
| 1.13 | LAB-001-T06, T07, T08, T22 | TEST-LAB-001-03 ; contrat du terminal, P03 ; **partiels :** TEST-LAB-001-04 (fin en 1.15) ; TEST-LAB-001-05, 54 (fin en 1.16) ; contrat du terminal, P01, 14 (fin en 1.26) ; TEST-LAB-001-02, 06, 08 (fin en 1.28) ; TEST-LAB-001-07 (fin en 1.35) |
| 1.14 | LAB-001-T23, T24 | **partiels :** contrat du terminal, P05 (fin en 1.26) ; contrat du terminal, P02 (fin en 4.14) |
| 1.15 | LAB-001-T01, T10 | TEST-LAB-001-01, 04 |
| 1.16 | LAB-001-T09 | Partielle. Déroulé de la leçon 8, sans l'écran ni `cat` ; TEST-LAB-001-05, 54 ; contrat du terminal, P04, 06 ; **partiels :** TEST-LAB-001-10 (fin en 1.26) |
| 1.17 | LAB-001-T15, T16, EDU-002-T11 | TEST-LAB-001-29, 32, 34, 35, 40, 41 ; **partiels :** TEST-LAB-001-30, 33 (fin en 1.28) ; TEST-LAB-001-31, 36 (fin en 4.15) |
| 1.18 | EDU-002-T21, T22, GAME-001-T01, T04, T07 | TEST-EDU-002-47 à 49, 56, 62 ; TEST-GAME-001-02, 03, 08, 10, 20 ; **partiels :** TEST-GAME-001-09, 17, 18, 22 ; TEST-EDU-002-45, 46, 50, 55, 58 (fin en 1.29) ; TEST-GAME-001-01, 11, 19, 21 (fin en 3.2) ; TEST-GAME-001-23 ; TEST-EDU-002-59, 60, 63 (fin en 3.7) ; TEST-GAME-001-12 (fin en 3.8) |
| 1.19 | USER-001-T08, T11 | Partielle. Un fichier juste et un faux par règle du [format de progression](../05_DATA_MODEL/progression.md) |
| 1.20 | USER-001-T05, T06 | TEST-USER-001-18, 20, 54, 56 ; **partiels :** TEST-USER-001-17, 19, 22 à 24 (fin en 1.29) ; TEST-USER-001-21 (fin en 3.2) |
| 1.21 | USER-001-T07, T09 | TEST-USER-001-25 à 27, 31 |
| 1.22 | USER-001-T14, T15 | Partielle. Réglages essayés avec des commandes d'essai, avant le panneau Affichage ; **partiels :** TEST-USER-001-48 à 50, 53 (fin en 3.5) |
| 1.23 | EDU-002-T04, UI-001-T07, T12 | **partiels :** TEST-EDU-002-05 (fin en 4.2) |
| 1.24 | EDU-002-T07, T08, T09 | TEST-EDU-002-09 à 11, 16 ; **partiels :** TEST-EDU-002-13 (fin en 1.35) ; TEST-EDU-002-15 (fin en 1.37) |
| 1.25 | EDU-002-T08, I18N-001-T02 | TEST-EDU-002-12 ; **partiels :** TEST-I18N-001-06 (fin en 2.10) |
| 1.26 | LAB-001-T11, T12, T25 | contrat du terminal, P01, 05, 08, 09, 14 ; TEST-LAB-001-10, 18, 23, 55, 56 ; **partiels :** TEST-LAB-001-28 (fin en 1.27) ; TEST-LAB-001-16 (fin en 4.14) |
| 1.27 | LAB-001-T13, T14 | TEST-LAB-001-19 à 22, 24 à 28 |
| 1.28 | EDU-002-T12, T13, LAB-001-T17, T19, T20, T21, T26 | TEST-UI-001-16, 18 ; TEST-EDU-002-23 à 26, 33, 38, 43, 64 ; TEST-LAB-001-02, 06, 08, 30, 33, 37, 42, 44, 46 à 49, 51, 52 ; contrat du terminal, P10 ; **partiels :** TEST-LAB-001-38, 50 (fin en 1.35) ; TEST-LAB-001-45 ; TEST-EDU-002-32 (fin en 1.37) ; TEST-I18N-001-06 (fin en 2.10) ; TEST-LAB-001-43 (fin en 4.15) |
| 1.29 | EDU-002-T24, GAME-001-T05, UI-001-T13 | TEST-EDU-002-45, 46, 50, 54, 55, 58 ; TEST-GAME-001-09, 13, 15, 17, 18, 22 ; TEST-USER-001-17, 19, 22 à 24 ; TEST-UI-001-35, 38, 39, 42 ; **partiels :** TEST-GAME-001-14 ; TEST-UI-001-41 (fin en 3.7) |
| 1.30 | CORE-001-T01 | Partielle. Chaque page s'ouvre et se recharge à son adresse ; fabrication pour un site publié → refus |
| 1.31 | UI-001-T04, USER-001-T01 | TEST-UI-001-08 à 11 ; **partiels :** TEST-UI-001-14 (fin en 1.41) ; TEST-USER-001-55 (fin en 3.2) |
| 1.32 | CORE-001-T02, UI-001-T02 | TEST-CORE-001-03, 04 ; TEST-UI-001-04 ; **partiels :** TEST-UI-001-03 (fin en 3.5) |
| 1.33 | CORE-001-T10 | Partielle. Fichier retiré → fabrication refusée ; **partiels :** TEST-CORE-001-22, 26 (fin en 1.34) ; TEST-CORE-001-35 (fin en 1.39) |
| 1.34 | CORE-001-T09, T10, T11 | TEST-CORE-001-22, 24 à 26, 28, 32 ; **partiels :** TEST-CORE-001-34 (fin en 1.37) ; TEST-CORE-001-21, 23 (fin en 4.9) |
| 1.35 | CORE-001-T12 | TEST-LAB-001-07, 38, 50 ; TEST-EDU-002-13 ; TEST-CORE-001-27, 30, 31 ; **partiels :** TEST-CORE-001-29 (fin en 1.41) |
| 1.36 | CORE-001-T14 | TEST-CORE-001-37 ; **partiels :** TEST-CORE-001-36 (fin en 1.38) |
| 1.37 | CORE-001-T15, T16 | TEST-EDU-002-15, 32 ; TEST-LAB-001-45 ; TEST-CORE-001-34, 38 à 41, 43 à 45, 50, 52, 55 ; **partiels :** TEST-CORE-001-42 (fin en 3.2) |
| 1.38 | CORE-001-T17 | TEST-CORE-001-36, 47 à 49, 53, 54 ; **partiels :** TEST-OSS-001-43 (fin en 6.6) |
| 1.39 | CORE-001-T13, T18 | TEST-CORE-001-33, 35, 46, 51 |
| 1.40 | CORE-001-T05 | TEST-CORE-001-09, 10 |
| 1.41 | CORE-001-T07, UI-001-T14 | Partielle. Sur chaque téléphone : leçon gardée puis rouverte. Lecteurs d'écran sur les deux leçons → quiz et exercice terminés, chaque bilan lu une fois ; TEST-UI-001-14 ; TEST-CORE-001-29 ; contrat du terminal, P12 ; **partiels :** TEST-CORE-001-17 (fin en 3.11) |
| 1.42 | OPS-001-T08 | Partielle. Un script étranger → bloqué ; scripts de la leçon mesurés après compression, 60 ko au plus ; TEST-OPS-001-56, 57 ; **partiels :** TEST-EDU-001-10 (fin en 4.9) ; TEST-OPS-001-49 (fin en 6.5) |
| 1.43 | CORE-001-T01 | Partielle. Pages neutres seulement ; **partiels :** TEST-CORE-001-01 (fin en 6.10) |
| 1.44 | DEC-059 | Chaque ligne de « Ce que la preuve doit montrer » : réussi, échoué ou non essayé |

## Ce que la preuve doit montrer

Ce tableau reprend « À prouver au premier lot de code » du [choix des outils](../04_ARCHITECTURE/choix-des-outils.md),
qui donne les cas de recette exacts et la marche à suivre après un échec.

| À prouver | Tâches qui l'apportent |
| --- | --- |
| Mise à jour avec deux onglets, interrompue puis choisie | 1.34, 1.36, 1.37, 1.38 |
| Leçon gardée puis rouverte sur un vrai iPhone et un vrai Android | 1.34, 1.35, 1.40, 1.41 |
| Réparation d'une version défectueuse déjà installée | 1.38 |
| Liste complète des fichiers d'une leçon | 1.33, 1.34, 1.39 |
| D'où vient l'élève, selon sa façon d'ouvrir la page | 1.31, 1.41 |
| Retour au même endroit | 1.32 |
| Réglage appliqué sans saut | 1.22 |
| Terminal et association au clavier, page traduite comprise | 1.25, 1.26, 1.28 |
| Deux onglets enregistrent la même réussite ; stockage refusé | 1.20, 1.21, 1.29 |
| Règle du navigateur et liens externes | 1.4, 1.7, 1.31, 1.42 |
| Fabrication sous Linux, dans GitHub, sans script d'installation | 1.1, 1.3 |
| Poids sous le repère | 1.42 |
| Adresses profondes et réponse 404 sur le vrai GitHub Pages | 1.43 |

**Si une ligne échoue :** la tâche 1.44 l'écrit, le lot 2 ne commence pas et le mainteneur choisit la suite. Une ligne
« non essayée » compte comme un manque, jamais comme une réussite.
