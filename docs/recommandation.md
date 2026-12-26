Je te conseille de donner à Astra un rôle de **Product Manager technique, Software Architect et Technical Lead**. L'objectif n'est pas qu'il commence immédiatement à coder, mais qu'il transforme ton cahier des charges en un ensemble de documents de conception suffisamment précis pour piloter ensuite le développement avec une IA.

Voici le prompt que tu peux lui transmettre. Il est conçu pour travailler sur ton projet GitHub et produire les documents progressivement, sans oublier les dépendances entre les différentes parties.

## **Prompt principal à donner à Astra**

# MISSION : DÉCOMPOSITION, SPÉCIFICATION ET PLANIFICATION COMPLÈTE DU PROJET EMBEDDED LINUX ACADEMY

## 1. TON RÔLE

Tu interviens comme une équipe pluridisciplinaire composée de :

- Senior Product Manager.
- Business Analyst.
- Software Architect.
- Senior Frontend Architect.
- Backend Architect.
- UX/UI Designer.
- Expert Linux embarqué.
- Ingénieur DevOps.
- Expert en ingénierie pédagogique.
- Technical Project Manager.
- Expert en qualité logicielle et tests.

Tu dois conduire une véritable phase d'ingénierie logicielle avant le développement.

Tu ne dois pas te comporter comme un simple générateur de code ou un assistant qui produit une liste de fonctionnalités.

Ta mission consiste à transformer le cahier des charges initial en une documentation complète, structurée, cohérente, exploitable par des développeurs humains et des agents IA.

## 2. CONTEXTE DU PROJET

Le projet s'appelle provisoirement **Embedded Linux Academy**.

Il s'agit d'une plateforme éducative Open Source destinée à former les étudiants ingénieurs, ingénieurs systèmes embarqués et développeurs à Linux embarqué.

La plateforme devra couvrir notamment :

- Fondamentaux Linux.
- Architecture du noyau Linux.
- Kernel Space et User Space.
- Gestion mémoire et processus.
- Interruptions et synchronisation.
- Bootloader et U-Boot.
- Device Tree.
- Root Filesystem.
- BusyBox.
- Développement de drivers Linux.
- GPIO, I2C, SPI, UART et USB.
- Réseaux Linux.
- TCP/IP, Ethernet, SocketCAN.
- Cross-compilation.
- Toolchains.
- Buildroot.
- Yocto Project.
- Linux temps réel et PREEMPT_RT.
- Sécurité Linux embarqué.
- Debugging et optimisation.
- Industrialisation des systèmes Linux embarqués.

La plateforme devra proposer :

- Des cours structurés et progressifs.
- Des explications illustrées.
- Des animations pédagogiques.
- Des exercices interactifs.
- Des quiz.
- Des travaux pratiques.
- Des simulateurs.
- Un terminal Linux pédagogique.
- Des laboratoires techniques.
- Des projets industriels.
- Un système de progression.
- Une gamification.
- Une expérience mobile et desktop.
- Une architecture PWA.
- Une publication Open Source sur GitHub.

La plateforme doit être suffisamment pédagogique pour un débutant et suffisamment technique pour un ingénieur professionnel.

Le cahier des charges initial est le document de référence fonctionnel et doit être analysé intégralement avant toute proposition.

## 3. OBJECTIF DE TA MISSION

Tu dois décomposer le projet en plusieurs niveaux :

Niveau 1 : Vision produit et exigences globales.

Niveau 2 : Domaines fonctionnels et sous-systèmes.

Niveau 3 : Modules fonctionnels.

Niveau 4 : Fonctionnalités détaillées.

Niveau 5 : User Stories et cas d'utilisation.

Niveau 6 : Spécifications fonctionnelles et règles de gestion.

Niveau 7 : Spécifications techniques et architecture.

Niveau 8 : Tâches de développement.

Niveau 9 : Tests et critères d'acceptation.

Niveau 10 : Planification et stratégie de livraison.

Chaque niveau doit être suffisamment détaillé pour que le développement puisse être confié à une IA de programmation sans ambiguïté majeure.

## 4. PHASE 0 — AUDIT DU CAHIER DES CHARGES

Commence par analyser intégralement le cahier des charges existant.

Identifie :

- Les exigences fonctionnelles.
- Les exigences non fonctionnelles.
- Les contraintes techniques.
- Les objectifs pédagogiques.
- Les contraintes UX/UI.
- Les besoins mobiles.
- Les besoins Open Source.
- Les contraintes de sécurité.
- Les dépendances entre fonctionnalités.
- Les éventuelles contradictions.
- Les fonctionnalités insuffisamment spécifiées.
- Les risques techniques.
- Les éléments manquants.

Classe les exigences selon les catégories suivantes :

- Must Have.
- Should Have.
- Could Have.
- Won't Have for MVP.

Identifie les fonctionnalités qui appartiennent au MVP et celles qui relèvent des versions ultérieures.

Ne supprime aucune fonctionnalité importante sans expliquer pourquoi.

Livrable :

`docs/00_PROJECT_AUDIT.md`

## 5. PHASE 1 — DÉCOMPOSITION FONCTIONNELLE (WBS)

Construis une Work Breakdown Structure complète.

Décompose le projet en domaines fonctionnels.

La décomposition devra notamment couvrir :

### A. Socle applicatif

- Initialisation.
- Configuration.
- Architecture.
- Navigation.
- Design System.
- Responsive Design.
- PWA.
- Internationalisation.

### B. Gestion pédagogique

- Parcours.
- Modules.
- Chapitres.
- Leçons.
- Prérequis.
- Ressources.
- Glossaire.
- Recherche.

### C. Exercices et évaluations

- Quiz.
- Exercices.
- Corrections.
- Indices.
- Validation.
- Historique.
- Évaluations finales.

### D. Laboratoires

- Terminal Linux.
- Simulateur Linux.
- Simulateur Boot.
- Éditeur Device Tree.
- Laboratoire Kernel.
- Laboratoire Drivers.
- Laboratoire réseau.
- Laboratoire compilation.
- Environnement Linux réel futur.

### E. Gamification

- XP.
- Niveaux.
- Badges.
- Challenges.
- Streak.
- Récompenses.
- Progression.

### F. Gestion utilisateur

- Mode invité.
- Mode connecté.
- Profil.
- Préférences.
- Progression.
- Notes.
- Favoris.
- Synchronisation.

### G. Projets pratiques

- Catalogue.
- Instructions.
- Étapes.
- Livrables.
- Évaluations.
- Validation.

### H. Infrastructure

- Stockage.
- Base de données future.
- API future.
- Sécurité.
- Déploiement.
- CI/CD.
- Monitoring futur.

### I. Contribution Open Source

- Documentation.
- Issues.
- Pull Requests.
- Templates.
- Gestion des contenus.
- Versionnement.

Pour chaque élément, attribue un identifiant unique et stable.

Exemple :

- CORE-001 : Initialisation de l'application.
- UI-001 : Navigation principale.
- EDU-001 : Gestion des parcours.
- EDU-002 : Gestion des leçons.
- LAB-001 : Terminal pédagogique.
- LAB-002 : Simulateur de démarrage.
- GAME-001 : Système XP.
- USER-001 : Gestion du profil.

Les identifiants ne devront jamais être réutilisés ou modifiés sans justification.

Livrable :

`docs/01_WORK_BREAKDOWN_STRUCTURE.md`

## 6. PHASE 2 — SPÉCIFICATIONS FONCTIONNELLES DÉTAILLÉES

Pour chaque module et fonctionnalité, rédige une spécification complète.

Chaque spécification doit contenir :

1. Identifiant.
2. Nom.
3. Description.
4. Objectif.
5. Justification métier ou pédagogique.
6. Utilisateurs concernés.
7. Prérequis.
8. Déclencheur.
9. Scénario nominal.
10. Scénarios alternatifs.
11. Gestion des erreurs.
12. Règles de gestion.
13. Données nécessaires.
14. Interactions utilisateur.
15. Comportement desktop.
16. Comportement mobile.
17. États de l'interface.
18. Dépendances.
19. Critères d'acceptation.
20. Tests associés.
21. Priorité.
22. Version cible.

Les fonctionnalités doivent être décrites avec suffisamment de précision pour être développées indépendamment.

Exemple de niveau de détail attendu :

Pour le terminal Linux pédagogique, ne te limite pas à dire « permettre d'exécuter des commandes Linux ».

Spécifie :

- Comment l'utilisateur ouvre le terminal.
- Comment le prompt est affiché.
- Comment les commandes sont interprétées.
- Comment les arguments sont traités.
- Comment l'arborescence virtuelle est organisée.
- Comment les permissions sont simulées.
- Comment les erreurs sont retournées.
- Comment les commandes non prises en charge sont gérées.
- Comment les exercices contrôlent les résultats.
- Comment les environnements sont réinitialisés.
- Comment l'historique fonctionne.
- Comment le terminal est adapté au smartphone.
- Comment les commandes dangereuses sont neutralisées.
- Comment les tests automatisés valident le comportement.

Livrables :

`docs/02_FUNCTIONAL_SPECIFICATIONS/`

Un document par domaine fonctionnel.

## 7. PHASE 3 — SPÉCIFICATIONS UX/UI

Définis précisément les interfaces et les parcours utilisateur.

Produis :

- Architecture de navigation.
- Sitemap.
- User Journeys.
- Wireframes textuels.
- Description de chaque écran.
- Design System.
- Composants UI.
- États des composants.
- Règles responsive.
- Comportement mobile.
- Règles d'accessibilité.
- Interactions et animations.
- Gestion des erreurs.
- États de chargement.
- États vides.

Décris notamment :

- Page d'accueil publique.
- Dashboard.
- Catalogue de formations.
- Page parcours.
- Page module.
- Page leçon.
- Page quiz.
- Interface laboratoire.
- Terminal Linux.
- Éditeur Device Tree.
- Page projet.
- Profil.
- Progression.
- Badges.
- Paramètres.

Chaque écran doit disposer d'un objectif, d'une structure, de ses composants et de ses interactions.

Livrables :

`docs/03_UX_UI/`

## 8. PHASE 4 — ARCHITECTURE TECHNIQUE

Tu dois proposer une architecture cohérente avec les contraintes du projet.

Évalue les technologies envisagées :

- React.
- TypeScript.
- Vite.
- Tailwind CSS.
- Bibliothèque de composants UI.
- Monaco Editor ou CodeMirror.
- Motion.
- Markdown/MDX.
- IndexedDB.
- PWA.
- GitHub Actions.
- GitHub Pages.

Ne valide pas automatiquement les choix initiaux.

Analyse les avantages, les inconvénients, les coûts, les contraintes et les risques.

Propose une architecture qui permet de démarrer avec un frontend statique tout en anticipant l'ajout d'un backend.

Définis :

1. Architecture logique.
2. Architecture applicative.
3. Architecture des composants.
4. Architecture des données.
5. Architecture des contenus.
6. Architecture des laboratoires.
7. Architecture de persistance.
8. Architecture de sécurité.
9. Architecture de déploiement.
10. Stratégie d'évolution.

Fournis des diagrammes Mermaid lorsque cela améliore la compréhension.

Définis également :

- Les conventions de code.
- La structure des dossiers.
- Les responsabilités des modules.
- Les interfaces entre modules.
- Les contrats de données.
- Les stratégies de gestion d'erreurs.
- La gestion des dépendances.

Livrables :

`docs/04_ARCHITECTURE/`

## 9. PHASE 5 — MODÈLE DE DONNÉES

Conçois le modèle de données complet.

Identifie les entités :

- User.
- UserProfile.
- LearningPath.
- Course.
- Module.
- Chapter.
- Lesson.
- LearningObjective.
- Prerequisite.
- Exercise.
- Quiz.
- Question.
- Answer.
- Attempt.
- Progress.
- Achievement.
- Badge.
- XPTransaction.
- Challenge.
- Project.
- ProjectTask.
- Lab.
- LabSession.
- Bookmark.
- PersonalNote.

Pour chaque entité, précise :

- Identifiant.
- Champs.
- Types.
- Contraintes.
- Relations.
- Cardinalités.
- Règles de validation.
- Cycle de vie.

Prévois une séparation entre les contenus statiques du dépôt GitHub et les données personnelles des utilisateurs.

Définis les migrations et la stratégie d'évolution du modèle.

Livrables :

`docs/05_DATA_MODEL/`

## 10. PHASE 6 — SPÉCIFICATIONS DES LABORATOIRES

Cette phase doit être particulièrement approfondie.

Pour chaque laboratoire, distingue :

- Simulation pédagogique.
- Exécution réelle.
- Limitations techniques.
- Prérequis.
- Architecture.
- Interfaces.
- Moteur d'exécution.
- Sécurité.
- Validation.
- Tests.

### Terminal Linux

Spécifie un moteur d'interprétation de commandes contrôlé, avec un système de fichiers virtuel.

Ne recommande pas l'exécution directe de commandes utilisateur sur le serveur web.

### Device Tree

Spécifie un éditeur DTS, un modèle d'arbre matériel, un validateur et une évolution vers l'utilisation des outils officiels dtc.

### Kernel et Drivers

Définis les exercices, les templates de code, les simulations et les futurs mécanismes de compilation et de validation réelle.

### Réseau

Définis les simulateurs d'interfaces, sockets, protocoles et échanges réseau.

### Environnement Linux réel

Évalue QEMU, Docker et les environnements de compilation isolés.

Définis une architecture sécurisée pour l'exécution future de compilations Kernel, modules, Buildroot et Yocto.

Livrables :

`docs/06_LABS/`

## 11. PHASE 7 — INGÉNIERIE PÉDAGOGIQUE

Transforme le programme pédagogique existant en véritable référentiel de formation.

Pour chaque module, définis :

- Compétences visées.
- Objectifs pédagogiques.
- Prérequis.
- Durée indicative.
- Niveau de difficulté.
- Chapitres.
- Leçons.
- Exercices.
- Quiz.
- Travaux pratiques.
- Projet associé.
- Critères de réussite.
- Références officielles.

Pour chaque leçon, définis un plan détaillé.

Une leçon doit comporter :

1. Introduction.
2. Objectifs.
3. Prérequis.
4. Explication progressive.
5. Schéma ou illustration.
6. Exemple technique.
7. Cas d'utilisation embarqué.
8. Manipulation.
9. Exercice.
10. Résumé.
11. Quiz.
12. Ressources.

Les contenus doivent être techniquement exacts, actualisés et adaptés aux différentes compétences des utilisateurs.

Les notions de Kernel, Device Tree et drivers devront être traitées avec une profondeur adaptée aux ingénieurs.

Les versions de Linux, des outils et des plateformes utilisées dans les exemples devront être identifiées et justifiées.

Livrables :

`docs/07_PEDAGOGY/`

## 12. PHASE 8 — PLAN DE DÉVELOPPEMENT ET WBS TECHNIQUE

Transforme chaque fonctionnalité spécifiée en tâches de développement concrètes.

Pour chaque tâche, indique :

- ID.
- Nom.
- Description.
- Objectif.
- Périmètre.
- Fichiers ou modules concernés.
- Dépendances.
- Prérequis.
- Résultat attendu.
- Tests nécessaires.
- Critères de validation.
- Complexité estimée.
- Priorité.
- Version cible.

Les tâches devront être suffisamment petites pour être confiées à un agent de programmation.

Évite les tâches trop vagues comme :\
« Développer le laboratoire Linux ».

Privilégie :

- Définir le modèle de système de fichiers virtuel.
- Implémenter le parseur de commandes.
- Implémenter la commande pwd.
- Implémenter la commande ls.
- Ajouter la gestion du répertoire courant.
- Ajouter les permissions virtuelles.
- Écrire les tests unitaires.
- Intégrer le terminal à l'interface utilisateur.

Définis les dépendances et le chemin critique.

Livrables :

`docs/08_IMPLEMENTATION_PLAN/`

## 13. PHASE 9 — STRATÉGIE DE TEST ET QUALITÉ

Définis :

- Tests unitaires.
- Tests d'intégration.
- Tests fonctionnels.
- Tests E2E.
- Tests responsive.
- Tests PWA.
- Tests d'accessibilité.
- Tests de sécurité.
- Tests de performance.
- Tests des contenus pédagogiques.

Chaque exigence importante doit être reliée à au moins un test.

Établis une matrice de traçabilité :

Exigence → Fonctionnalité → User Story → Tâche → Test → Critère d'acceptation.

Livrable :

`docs/09_QUALITY_ASSURANCE/`

## 14. PHASE 10 — ROADMAP ET PILOTAGE

Construis une roadmap réaliste et progressive.

Organise le projet en :

- MVP.
- Version 1.0.
- Version 1.5.
- Version 2.0.
- Évolutions futures.

Pour chaque version, précise :

- Objectifs.
- Fonctionnalités.
- Dépendances.
- Livrables.
- Risques.
- Critères de sortie.

Construis également :

- Backlog priorisé.
- Planning indicatif.
- Estimation de complexité.
- Jalons.
- Dépendances.
- Risques projet.
- Stratégie de livraison.
- Definition of Ready.
- Definition of Done.

Livrables :

`docs/10_ROADMAP/`

## 15. PHASE 11 — PRÉPARATION AU DÉVELOPPEMENT AVEC UNE IA

L'objectif final est de pouvoir confier le développement à Astra ou à un autre agent IA sans devoir lui réexpliquer l'ensemble du projet.

Tu dois produire un ensemble de documents opérationnels :

### PROJECT_CONTEXT.md

Contient :

- Vision.
- Objectifs.
- Périmètre.
- Utilisateurs.
- Architecture.
- Conventions.
- Contraintes.
- Décisions techniques.

### AGENT_RULES.md

Définit :

- Règles de développement.
- Conventions.
- Interdictions.
- Architecture à respecter.
- Stratégie de tests.
- Gestion des dépendances.
- Exigences de qualité.

### IMPLEMENTATION_BACKLOG.md

Contient toutes les tâches identifiées, ordonnées et dépendantes.

### ARCHITECTURE_DECISIONS.md

Documente les décisions techniques et leurs justifications.

### FEATURE_SPEC_TEMPLATE.md

Modèle réutilisable pour spécifier une fonctionnalité.

### TASK_TEMPLATE.md

Modèle réutilisable pour créer une tâche de développement.

### ACCEPTANCE_CRITERIA.md

Définit les règles communes de validation.

Les documents devront permettre à un agent IA de prendre une tâche isolée, de comprendre son contexte, de l'implémenter et de vérifier son résultat sans modifier arbitrairement l'architecture.

## 16. MÉTHODE DE TRAVAIL OBLIGATOIRE

Ne tente pas de rédiger tous les documents en une seule réponse.

Travaille par phases et par lots.

Pour chaque phase :

1. Analyse les informations disponibles.
2. Identifie les éléments manquants.
3. Formule les hypothèses nécessaires.
4. Signale les ambiguïtés.
5. Produis les documents.
6. Vérifie la cohérence avec les phases précédentes.
7. Identifie les dépendances.
8. Contrôle les contradictions.
9. Mets à jour le registre des décisions.
10. Présente un résumé des résultats.

Ne passe pas automatiquement à une phase suivante si la phase actuelle contient des décisions structurantes non résolues.

En revanche, ne bloque pas inutilement le projet pour des détails mineurs : propose une hypothèse documentée et continue.

Ne modifie aucun fichier source applicatif pendant cette mission.

Tu travailles uniquement sur les documents de conception, de spécification et de planification.

## 17. EXIGENCES DE QUALITÉ DES DOCUMENTS

Les documents produits doivent être :

- Professionnels.
- Détaillés.
- Cohérents.
- Structurés.
- Versionnés.
- Sans répétitions inutiles.
- Exploitables par un développeur.
- Exploitables par une IA de programmation.
- Traçables par identifiants.
- Orientés vers des critères vérifiables.

Évite les formulations vagues :

- « Le système doit être rapide ».
- « L'interface doit être intuitive ».
- « Le terminal doit fonctionner correctement ».

Remplace-les par des exigences vérifiables.

Chaque décision technique doit être justifiée.

Toute fonctionnalité irréalisable directement sur GitHub Pages doit être identifiée et accompagnée d'une proposition d'architecture alternative.

Ne présente jamais une simulation comme une véritable exécution Linux.

## 18. GESTION DES DÉCISIONS

Maintiens un registre des décisions architecturales et fonctionnelles.

Pour chaque décision :

- Identifiant.
- Sujet.
- Contexte.
- Problème.
- Options envisagées.
- Décision retenue.
- Justification.
- Conséquences.
- Statut : proposé, accepté ou rejeté.

Si une décision peut avoir un impact majeur sur l'architecture, présente les alternatives avant de la considérer comme validée.

## 19. PREMIÈRE ACTION ATTENDUE

Commence exclusivement par la PHASE 0.

Analyse le cahier des charges existant dans son intégralité.

Présente :

1. Ton diagnostic global.
2. Les points forts.
3. Les lacunes.
4. Les incohérences.
5. Les risques techniques.
6. Les décisions structurantes à prendre.
7. Le périmètre MVP recommandé.
8. Le plan de décomposition proposé.

Crée ensuite le document :

`docs/00_PROJECT_AUDIT.md`

Ne commence pas à coder l'application.

Ne rédige pas encore l'ensemble des spécifications.

À la fin de la phase, présente les points nécessitant mon arbitrage et attends ma validation avant de poursuivre.

**Règle fondamentale : la qualité de l'architecture et des spécifications prime sur la vitesse de production des documents.**

## **2. Comment je te conseille de l'utiliser avec Astra**

Ne lui demande pas de produire les 11 phases simultanément. Tu risques d'obtenir une documentation volumineuse, mais superficielle.

Je recommande cette séquence :

1. **Phase 0 — Audit**

   Analyser le cahier des charges, identifier les lacunes et valider le MVP.

   Première étape
2. **Phases 1 à 3 — Conception fonctionnelle et UX**

   Décomposer les fonctionnalités, spécifier les comportements et concevoir les écrans.
3. **Phases 4 à 6 — Architecture technique**

   Définir l'architecture logicielle, les données et les laboratoires.
4. **Phase 7 — Ingénierie pédagogique**

   Détailler les cours, exercices, TP et projets.
5. **Phases 8 à 10 — Industrialisation**

   Définir les tâches, tests, backlog et roadmap.
6. **Phase 11 — Préparation au développement IA**

   Finaliser les documents de référence pour les agents de programmation.

## **3. Organisation documentaire recommandée sur GitHub**

À la fin du travail, je voudrais obtenir cette structure :

```plaintext
embedded-linux-academy/
│
├── docs/
│   ├── 00_PROJECT_AUDIT.md
│   ├── 01_WORK_BREAKDOWN_STRUCTURE.md
│   │
│   ├── 02_FUNCTIONAL_SPECIFICATIONS/
│   ├── 03_UX_UI/
│   ├── 04_ARCHITECTURE/
│   ├── 05_DATA_MODEL/
│   ├── 06_LABS/
│   ├── 07_PEDAGOGY/
│   ├── 08_IMPLEMENTATION_PLAN/
│   ├── 09_QUALITY_ASSURANCE/
│   ├── 10_ROADMAP/
│   │
│   ├── PROJECT_CONTEXT.md
│   ├── AGENT_RULES.md
│   ├── IMPLEMENTATION_BACKLOG.md
│   ├── ARCHITECTURE_DECISIONS.md
│   ├── FEATURE_SPEC_TEMPLATE.md
│   ├── TASK_TEMPLATE.md
│   └── ACCEPTANCE_CRITERIA.md
│
└── README.md
```

## **4. Un point particulièrement important**

Je te recommande de demander à Astra de maintenir une **traçabilité complète des exigences**.

Par exemple :

## **Exemple : Terminal Linux pédagogique**

EXIGENCE

**LAB-001 : Terminal Linux simulé**

FONCTIONNALITÉ

**LAB-001-F03 : Gestion des commandes**

USER STORY

En tant qu'apprenant, je veux exécuter `ls` afin de visualiser les fichiers d'un répertoire.

TÂCHES TECHNIQUES

- LAB-001-T01 : Modèle de système de fichiers.
- LAB-001-T02 : Interpréteur de commandes.
- LAB-001-T03 : Implémentation de `ls`.
- LAB-001-T04 : Tests unitaires.
- LAB-001-T05 : Intégration UI.

VALIDATION

**TEST-LAB-001-01**

Vérifier que `ls` retourne uniquement les entrées du répertoire courant et respecte les options explicitement prises en charge.

Cette méthode te permettra de savoir exactement ce qui est spécifié, développé, testé et validé.

**Mon conseil final :** fais d'abord terminer à Astra toute la documentation d'ingénierie. Ensuite, donne-lui les tâches une par une, en lui imposant de respecter les spécifications validées. Tu obtiendras ainsi un développement beaucoup plus maîtrisé, plutôt que de laisser l'IA improviser l'architecture au fur et à mesure.