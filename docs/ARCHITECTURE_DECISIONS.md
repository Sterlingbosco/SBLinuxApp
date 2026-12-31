# Décisions d'architecture

Phase documentaire 11 · **Proposé le 31 décembre 2026** · Index des décisions techniques **déjà acceptées**.

Le [registre](00_PROJECT_AUDIT.md) et les documents liés font foi. Ce tableau n'en ajoute aucune. En changer une demande
une nouvelle décision du mainteneur. « Écarté » ne reprend que les alternatives écrites dans les sources.

| Sujet | Décision | Pourquoi | Écarté | Source |
| --- | --- | --- | --- | --- |
| Hébergement | Site statique sur GitHub Pages, sans compte | Ni compte, ni exploitation, ni traitement de données par le projet (GitHub enregistre l'adresse réseau des visiteurs) | Un serveur dès le lancement | DEC-001 |
| Fabrication | Astro 7, pages fabriquées à l'avance, **sans React** | Vraies pages, légères, lisibles sans script ; décision du mainteneur | React Router ; Vite et React seul ; React sur les pages actives | DEC-003, [DEC-059](04_ARCHITECTURE/choix-des-outils.md) |
| Langage et aspect | TypeScript 6.0 strict ; CSS simple | Les outils de contrôle n'acceptent pas encore la 7 ; peu de valeurs, une seule animation | TypeScript 7 sans contrôle des pages ; Tailwind | DEC-059 |
| Contenus | Markdown et YAML ; HTML refusé partout ; sans MDX | Aucun code dans un contenu | MDX ; une courte liste de HTML permis | DEC-059, DEC-060, [DEC-061](05_DATA_MODEL/contenus.md) |
| Découpage | Pages, activités, règles, données, hors connexion | Rôles clairs ; des règles essayées sans navigateur | Un dossier par module du cahier | [DEC-060](04_ARCHITECTURE/architecture-du-code.md) |
| Paquets | Aucun paquet dans le navigateur au lancement | Moins de poids et de failles | L'accepter au cas par cas | DEC-060 |
| Progression | IndexedDB, un seul document versionné | Tout est écrit ensemble | Un enregistrement par réussite ; localStorage pour tout | DEC-059, DEC-060 |
| Acquis | L'identifiant est le seul lien entre contenus et progression ; les points sont recalculés, jamais enregistrés | Un titre ou un barème se corrige sans toucher aux réussites ; les totaux suivent le nouveau barème | — | [DEC-018, DEC-061](05_DATA_MODEL/modele-de-donnees.md) |
| Réglages et onglet | localStorage et sessionStorage | Chacun répond à un besoin différent | localStorage pour tout | DEC-059 |
| Formats | Numéro de format lu en premier ; format plus récent ou inconnu jamais modifié | Ne rien perdre sans le dire | Ignorer un champ inconnu | DEC-018, DEC-061, DEC-064 |
| Hors connexion | Service worker écrit pour le projet ; une liste de fichiers par version, avec empreintes | Règles par leçon et par version | Workbox (écarté sans essai ; repli à essayer si la preuve échoue) | DEC-032, DEC-033, DEC-059, [DEC-060](04_ARCHITECTURE/hors-connexion-et-onglets.md) |
| Changement de version | Version active notée à part du service worker ; aucune page ouverte ne change sans accord ; une version défectueuse est évitée, rien n'est effacé | Une réparation arrive vite sans casser une page | L'effacer ; laisser le navigateur remplacer la version | DEC-033, DEC-060 |
| Sécurité | Règle du navigateur sur chaque page ; rien d'un autre site | Limiter ce qui peut s'exécuter | Pas de règle | DEC-059 |
| Adresses | Identifiants stables ; une page de renvoi pour une adresse changée | Un lien et une réussite survivent | — | DEC-030 |
| Terminal | Simulation : une fonction pure, sans bibliothèque | Dix commandes, données bornées, mêmes règles à la fabrication et dans le navigateur | Système de fichiers virtuel ou shell existant | DEC-016, [DEC-061](06_LABS/terminal-simule.md) |
| Schémas | SVG chargés comme images, sans contenu actif | Figures fixes, sans bibliothèque | Une bibliothèque de diagrammes ; SVG intégré au HTML | DEC-059, [DEC-061](06_LABS/visualisations.md) |
| Essais | Vitest, Playwright, axe ; trois moteurs à chaque PR | Des défauts de WebKit vus tôt | Moins d'outils, plus de contrôles à la main ; Chromium seul à chaque PR | DEC-059, [DEC-063](09_ASSURANCE_QUALITE/strategie-de-test.md) |
| Outils | Node 26, npm, versions exactes | Longue durée ; une seule source de failles | pnpm ; Node 24 | DEC-059 |
| Livraison | Fabriquer une fois après la fusion ; accord du mainteneur à chaque version | Ce qui est contrôlé est ce qui part | — | [DEC-045](02_FUNCTIONAL_SPECIFICATIONS/OSS-001-versions-livraison.md), [DEC-056](02_FUNCTIONAL_SPECIFICATIONS/OPS-001-mise-en-ligne.md) |
| Services distants | Aucun sans les conditions d'ouverture et le départ du mainteneur | Des données réelles sont en jeu | Ouvrir avec le seul mainteneur ; suivre l'accord permanent | [DEC-054](02_FUNCTIONAL_SPECIFICATIONS/OPS-001-exploitation.md) |

## Ce qui sera difficile à changer

L'**adresse du site**, la **forme des données** gardées chez l'élève, la forme des leçons et le **service worker** sont
difficiles à changer après le lancement. Les tests, les règles d'écriture, les versions et l'aspect le sont peu
([détail](04_ARCHITECTURE/choix-des-outils.md#facile-ou-difficile-à-changer-ensuite)).

## Pas encore tranché

- L'adresse du site (domaine propre ou non), à choisir avant la mise en ligne.
- Le [catalogue](02_FUNCTIONAL_SPECIFICATIONS/EDU-001-catalogue.md) et le
  [format de leçon](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md) : le modèle de données changera s'ils changent.
- Qui fusionne les PR de code (choix 6 du [plan](08_PLAN_DEVELOPPEMENT/plan-de-developpement.md)).
