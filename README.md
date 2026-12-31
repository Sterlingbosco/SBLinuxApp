# Embedded Linux Academy

Plateforme francophone d'apprentissage du Linux embarqué. Le parcours visé
va de la première commande à la compréhension d'un système complet.
Le MVP fonctionne en invité : cours, exercices, terminal **simulé** et
progression sur l'appareil. GitHub Pages hébergera des fichiers statiques,
pas un noyau Linux ni un service de compilation.

**État : conception.** Le périmètre du MVP et la licence MIT sont validés.
Le dépôt contient l'audit, la décomposition fonctionnelle et les outils de
contribution. Il n'existe pas encore de site à lancer, de paquet à installer
ni de déploiement Pages.

| Pour… | Lire |
| --- | --- |
| Comprendre le produit et le programme des 14 niveaux | [Cahier des charges](docs/Cahier_de_charge.md) |
| Connaître les limites du MVP et les décisions | [Audit de phase 0](docs/00_PROJECT_AUDIT.md) |
| Choisir un lot ou retrouver une exigence | [WBS de phase 1](docs/01_WORK_BREAKDOWN_STRUCTURE.md) |
| Relire l'entrée dans le parcours | [Ouvrir une première leçon](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-001-catalogue.md) |
| Voir quelles leçons sont prévues au lancement | [32 leçons, chapitres couverts et reportés](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-001-couverture-mvp.md) |
| Examiner le format d'une leçon sur un cas concret | [Spécification](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md) · [Du capteur à l'écran : activité et quiz corrigés](docs/02_FUNCTIONAL_SPECIFICATIONS/exemples/lecture-temperature.md) |
| Comprendre quand un quiz est réussi et comment recommencer | [Règles du quiz](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-002-quiz.md) |
| Savoir comment un exercice est vérifié et quand un indice apparaît | [Règles de l'exercice](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-002-exercice.md) |
| Écrire une correction qui explique l'erreur | [Règles et exemples de correction](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-002-correction.md) |
| Savoir quand une leçon est terminée et ce qui reste acquis | [Règles de réussite](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-002-reussite.md) |
| Comprendre le terminal simulé des huit leçons concernées | [Fichiers de l'exercice](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-001-systeme-fichiers.md) · [Commandes proposées et leurs limites](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-001-commandes.md) · [Invite, historique et aide](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-001-aide-historique.md) · [Vérification du résultat](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-001-verification.md) · [Recommencer](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-001-reinitialisation.md) |
| Comprendre la page d'accueil et la reprise d'une leçon | [Tableau de bord](docs/02_FUNCTIONAL_SPECIFICATIONS/USER-001-tableau-de-bord.md) · [Sauvegarde sur l'appareil](docs/02_FUNCTIONAL_SPECIFICATIONS/USER-001-sauvegarde-locale.md) · [Export et import](docs/02_FUNCTIONAL_SPECIFICATIONS/USER-001-export-import.md) · [Réglages d'affichage](docs/02_FUNCTIONAL_SPECIFICATIONS/USER-001-preferences.md) |
| Savoir ce qui rapporte des points | [Barème](docs/02_FUNCTIONAL_SPECIFICATIONS/GAME-001-bareme.md) · [Gagner ses points une seule fois](docs/02_FUNCTIONAL_SPECIFICATIONS/GAME-001-attribution.md) · [Badges](docs/02_FUNCTIONAL_SPECIFICATIONS/GAME-001-badges.md) |
| Voir ce qui est prévu après le lancement | [Niveaux](docs/02_FUNCTIONAL_SPECIFICATIONS/GAME-002-niveaux.md) · [Défis](docs/02_FUNCTIONAL_SPECIFICATIONS/GAME-002-defis.md) · [Régularité](docs/02_FUNCTIONAL_SPECIFICATIONS/GAME-003-regularite.md) · [Notes et favoris](docs/02_FUNCTIONAL_SPECIFICATIONS/USER-002-notes-favoris.md) · [Révisions](docs/02_FUNCTIONAL_SPECIFICATIONS/USER-002-historique-revisions.md) · [Progression détaillée](docs/02_FUNCTIONAL_SPECIFICATIONS/USER-002-progression-detaillee.md) |
| Voir les laboratoires avancés prévus | [Noyau](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-003-noyau.md) · [Pilotes](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-003-pilotes.md) · [Réseau](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-003-reseau.md) · [Où pratiquer ?](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-003-comparaison.md) · [Compilation réelle](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-003-compilation.md) |
| Voir ce qu'un service distant demanderait | [Compte](docs/02_FUNCTIONAL_SPECIFICATIONS/USER-003-compte.md) · [Synchronisation](docs/02_FUNCTIONAL_SPECIFICATIONS/USER-003-synchronisation.md) · [Exploitation](docs/02_FUNCTIONAL_SPECIFICATIONS/OPS-001-exploitation.md) |
| Découvrir les projets guidés | [Projet 1 : découvrir un système Linux embarqué](docs/02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-decouverte-systeme.md) · [Projet 2 : décrire le matériel d'un boîtier](docs/02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-device-tree.md) · [Règles communes](docs/02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-regles-communes.md) |
| Chercher un cours ou comprendre un mot | [Règles de la recherche](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-003-recherche.md) · [Règles du glossaire](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-003-glossaire.md) · [Les 59 notions](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-003-notions.md) |
| Trouver la documentation officielle, dans la bonne version | [Ressources et versions](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md) |
| Savoir quelle adresse aura chaque page du site | [Adresses des pages](docs/02_FUNCTIONAL_SPECIFICATIONS/CORE-001-adresses.md) |
| Relire l'ajout du site sur un téléphone ou un ordinateur | [Installation et limites de la reprise](docs/02_FUNCTIONAL_SPECIFICATIONS/CORE-001-installation.md) |
| Savoir quels cours seront utilisables sans réseau | [Préparation et disponibilité hors ligne](docs/02_FUNCTIONAL_SPECIFICATIONS/CORE-001-cache.md) |
| Comprendre comment le site se mettra à jour | [Rechargement choisi et récupération après échec](docs/02_FUNCTIONAL_SPECIFICATIONS/CORE-001-mise-a-jour.md) |
| Relire les déplacements sur ordinateur et téléphone | [Navigation et conservation du contexte](docs/02_FUNCTIONAL_SPECIFICATIONS/UI-001-navigation.md) |
| Voir à quoi ressemblera chaque page | [Maquettes des écrans](docs/03_UX_UI/maquettes.md) |
| Voir les couleurs, la police et les dessins du site | [Identité visuelle](docs/03_UX_UI/identite-visuelle.md) |
| Relire les commandes, panneaux et déplacements du focus | [Composants, clavier et lisibilité](docs/02_FUNCTIONAL_SPECIFICATIONS/UI-001-composants-focus.md) |
| Comprendre les attentes, états vides et possibilités de reprise | [États, erreurs et réessais](docs/02_FUNCTIONAL_SPECIFICATIONS/UI-001-etats-erreurs.md) |
| Relire les schémas et les alternatives sans mouvement | [Illustrations et mouvement réduit](docs/02_FUNCTIONAL_SPECIFICATIONS/UI-001-illustrations-mouvement.md) |
| Distinguer les acteurs du démarrage sans lancer de carte | [Séquence de démarrage illustrée](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-002-demarrage.md) |
| Lire la parenté et les propriétés d'un DTS sans le compiler | [Nœuds et propriétés illustrés](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-002-noeuds-proprietes.md) |
| Suivre le lien entre un matériel, son pilote et un programme | [Du matériel au noyau](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-002-materiel-noyau.md) |
| Retrouver la méthode et la vision d'origine | [Méthode](docs/recommandation.md) · [Recommandations complémentaires](docs/autres_recommandations.md) |
| Savoir ce que l'on peut reprendre et comment le créditer | [Licence, crédits, citations et marques](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-licence-attribution.md) |
| Signaler une erreur ou proposer une modification | [Issues, PR et revue](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-issues-pr-revue.md) |
| Comprendre comment le guide de contribution est construit | [Première contribution, sans ou avec installation](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-guide-contribution.md) |
| Savoir comment une version sera publiée | [Versions et notes de livraison](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-versions-livraison.md) |
| Savoir ce que chaque PR doit réussir | [Contrôles d'une PR](docs/02_FUNCTIONAL_SPECIFICATIONS/OPS-001-controles-pr.md) |
| Savoir ce qui est contrôlé avant une publication | [Contenu et bibliothèques](docs/02_FUNCTIONAL_SPECIFICATIONS/OPS-001-contenu-dependances.md) |
| Voir comment le site sera mis en ligne | [Mise en ligne](docs/02_FUNCTIONAL_SPECIFICATIONS/OPS-001-mise-en-ligne.md) |
| Comprendre ce qui préparera une autre langue | [Langue et identifiants](docs/02_FUNCTIONAL_SPECIFICATIONS/I18N-001-langue-identite.md) · [Traduction](docs/02_FUNCTIONAL_SPECIFICATIONS/I18N-001-traduction.md) |
| Travailler sur le dépôt | [Contribution](CONTRIBUTING.md) · [Règles partagées](AGENTS.md) · [Sécurité](SECURITY.md) |
| Comprendre le choix des outils du site | [Comparaison et essai](docs/04_ARCHITECTURE/choix-des-outils.md) |
| Savoir où ranger chaque partie du code | [Architecture du code](docs/04_ARCHITECTURE/architecture-du-code.md) · [Hors connexion et onglets](docs/04_ARCHITECTURE/hors-connexion-et-onglets.md) |
| Savoir quelles données existent et comment les écrire | [Modèle de données](docs/05_DATA_MODEL/modele-de-donnees.md) · [Écrire les contenus](docs/05_DATA_MODEL/contenus.md) · [Progression](docs/05_DATA_MODEL/progression.md) |
| Relire le fonctionnement technique du terminal, avant son code | [Contrat technique](docs/06_LABS/terminal-simule.md) |
| Relire les illustrations du démarrage, du Device Tree et du noyau | [Contrat technique](docs/06_LABS/visualisations.md) |
| Distinguer simulations futures, TP locaux et service distant | [Frontières des laboratoires](docs/06_LABS/laboratoires-futurs.md) |
| Relier objectifs, exercices et critères des 32 leçons prévues | [Référentiel pédagogique proposé](docs/07_PEDAGOGIE/referentiel-mvp.md) |
| Préparer les six leçons Introduction, sans les publier | [Plans détaillés proposés](docs/07_PEDAGOGIE/plans-introduction.md) |
| Préparer les huit leçons Commandes Linux, sans les publier | [Plans détaillés proposés](docs/07_PEDAGOGIE/plans-commandes.md) |
| Préparer les sept leçons Architecture Kernel, sans les publier | [Plans détaillés proposés](docs/07_PEDAGOGIE/plans-kernel.md) |
| Préparer les six leçons Démarrage, sans les publier | [Plans détaillés proposés](docs/07_PEDAGOGIE/plans-demarrage.md) |
| Préparer les cinq leçons Device Tree, sans les publier | [Plans détaillés proposés](docs/07_PEDAGOGIE/plans-device-tree.md) |
| Savoir dans quel ordre le site sera programmé | [Plan de développement](docs/08_PLAN_DEVELOPPEMENT/plan-de-developpement.md) · [Lots 0 et 1](docs/08_PLAN_DEVELOPPEMENT/premier-lot.md) · [Lots 2 à 6](docs/08_PLAN_DEVELOPPEMENT/lots-suivants.md) |
| Savoir comment le site sera essayé | [Stratégie de test](docs/09_ASSURANCE_QUALITE/strategie-de-test.md) · [Exigences, fonctionnalités et cas de recette](docs/09_ASSURANCE_QUALITE/matrice-de-tracabilite.md) |
| Savoir ce qui vient après le lancement | [Feuille de route](docs/10_ROADMAP/feuille-de-route.md) |
| Préparer la programmation (non autorisée avant la tâche 0.4) | [Contexte](docs/PROJECT_CONTEXT.md) · [Règles pour coder](docs/AGENT_RULES.md) · [Backlog](docs/IMPLEMENTATION_BACKLOG.md) · [Décisions d'architecture](docs/ARCHITECTURE_DECISIONS.md) · [Critères communs](docs/ACCEPTANCE_CRITERIA.md) · Modèles de [fiche](docs/FEATURE_SPEC_TEMPLATE.md) et de [tâche](docs/TASK_TEMPLATE.md) |
| Trouver un spécialiste avant de lancer une tâche | [Catalogue des agents de conseil](docs/AGENT_CATALOG.md) |

**Prochaine tâche :** chaque fonctionnalité de la WBS a sa fiche. Les choix des fiches sont acceptés (DEC-006 à DEC-064), sauf
pour les deux fiches citées ci-dessous. Les
[maquettes](docs/03_UX_UI/maquettes.md) et l'[identité visuelle](docs/03_UX_UI/identite-visuelle.md) sont
acceptées (DEC-057 et DEC-058) : la phase documentaire 3 est finie.
Les [outils du site](docs/04_ARCHITECTURE/choix-des-outils.md) sont choisis : Astro, sans React (DEC-059).
L'[architecture du code](docs/04_ARCHITECTURE/architecture-du-code.md) est acceptée (DEC-060) : la phase documentaire 4
est finie. Le [modèle de données](docs/05_DATA_MODEL/modele-de-donnees.md) (phase 5) est accepté, avec
les contrats de la phase 6 (DEC-061) : ceux du [terminal](docs/06_LABS/terminal-simule.md)
et des [illustrations](docs/06_LABS/visualisations.md). Les
[frontières des laboratoires futurs](docs/06_LABS/laboratoires-futurs.md) restent proposées, sans code ni ouverture de service.
La phase 7 commence avec le [référentiel pédagogique](docs/07_PEDAGOGIE/referentiel-mvp.md),
la relecture documentaire du témoin et le protocole de son essai humain, encore à réaliser.
Les plans des modules [Introduction](docs/07_PEDAGOGIE/plans-introduction.md),
[Commandes Linux](docs/07_PEDAGOGIE/plans-commandes.md),
[Architecture Kernel](docs/07_PEDAGOGIE/plans-kernel.md),
[Démarrage](docs/07_PEDAGOGIE/plans-demarrage.md) et
[Device Tree](docs/07_PEDAGOGIE/plans-device-tree.md) sont proposés : les 32 leçons ont leur plan.
L'essai humain de la leçon témoin reste à faire avant d'écrire les cours. Le
[plan de développement](docs/08_PLAN_DEVELOPPEMENT/plan-de-developpement.md) (phase 8) est accepté (DEC-062) ; seule
l'extension de l'accord de fusion au code reste à arbitrer. La
[stratégie de test](docs/09_ASSURANCE_QUALITE/strategie-de-test.md) (phase 9) est acceptée pour ses neuf choix (DEC-063).
La
[feuille de route](docs/10_ROADMAP/feuille-de-route.md) (phase 10) est acceptée (DEC-064).
La
préparation au code (phase 11) est proposée : les phases documentaires 0 à 11 sont rédigées, la 11 attendant l'accord du mainteneur.
**Avant le premier code :** fusionner les contrôles des documents (PR nº 39), accepter le catalogue et le format de
leçon, puis autoriser le début du code (tâches 0.1, 0.2 et 0.4 du [premier lot](docs/08_PLAN_DEVELOPPEMENT/premier-lot.md)).
Restent soumis à validation : le
[catalogue](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-001-catalogue.md) (`EDU-001`) et le
[format de leçon](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md).
Avant la mise en ligne, le mainteneur doit lire les lots fusionnés sans relecture humaine (DEC-043),
choisir le domaine, ouvrir un contact du projet et contacter la Linux Foundation au sujet de
[« Linux » dans le nom](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-licence-attribution.md).
Les définitions du
[glossaire](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-003-glossaire.md) attendent une relecture par une
personne qui connaît Linux et, pour certaines, une source. Une personne doit aussi ouvrir les adresses
des [ressources](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md).
En parallèle, faire essayer la leçon témoin par un débutant et la faire relire par un
référent Linux avant d'en rédiger d'autres.

**Licence :** [MIT](LICENSE) pour les créations originales du projet.
Les documents, logiciels et illustrations de tiers restent sous leurs
licences respectives ; un lien vers une source ne la place pas sous MIT.
