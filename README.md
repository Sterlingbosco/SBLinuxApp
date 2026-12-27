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
| Découvrir les projets guidés | [Projet 1 : découvrir un système Linux embarqué](docs/02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-decouverte-systeme.md) · [Projet 2 : décrire le matériel d'un boîtier](docs/02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-device-tree.md) · [Règles communes](docs/02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-regles-communes.md) |
| Chercher un cours ou comprendre un mot | [Règles de la recherche](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-003-recherche.md) · [Règles du glossaire](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-003-glossaire.md) · [Les 59 notions](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-003-notions.md) |
| Trouver la documentation officielle, dans la bonne version | [Ressources et versions](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md) |
| Savoir quelle adresse aura chaque page du site | [Adresses des pages](docs/02_FUNCTIONAL_SPECIFICATIONS/CORE-001-adresses.md) |
| Relire l'ajout du site sur un téléphone ou un ordinateur | [Installation et limites de la reprise](docs/02_FUNCTIONAL_SPECIFICATIONS/CORE-001-installation.md) |
| Savoir quels cours seront utilisables sans réseau | [Préparation et disponibilité hors ligne](docs/02_FUNCTIONAL_SPECIFICATIONS/CORE-001-cache.md) |
| Comprendre comment le site se mettra à jour | [Rechargement choisi et récupération après échec](docs/02_FUNCTIONAL_SPECIFICATIONS/CORE-001-mise-a-jour.md) |
| Relire les déplacements sur ordinateur et téléphone | [Navigation et conservation du contexte](docs/02_FUNCTIONAL_SPECIFICATIONS/UI-001-navigation.md) |
| Relire les commandes, panneaux et déplacements du focus | [Composants, clavier et lisibilité](docs/02_FUNCTIONAL_SPECIFICATIONS/UI-001-composants-focus.md) |
| Comprendre les attentes, états vides et possibilités de reprise | [États, erreurs et réessais](docs/02_FUNCTIONAL_SPECIFICATIONS/UI-001-etats-erreurs.md) |
| Relire les schémas et les alternatives sans mouvement | [Illustrations et mouvement réduit](docs/02_FUNCTIONAL_SPECIFICATIONS/UI-001-illustrations-mouvement.md) |
| Distinguer les acteurs du démarrage sans lancer de carte | [Séquence de démarrage illustrée](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-002-demarrage.md) |
| Lire la parenté et les propriétés d'un DTS sans le compiler | [Nœuds et propriétés illustrés](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-002-noeuds-proprietes.md) |
| Retrouver la méthode et la vision d'origine | [Méthode](docs/recommandation.md) · [Recommandations complémentaires](docs/autres_recommandations.md) |
| Travailler sur le dépôt | [Contribution](CONTRIBUTING.md) · [Règles partagées](AGENTS.md) · [Sécurité](SECURITY.md) |
| Trouver un spécialiste avant de lancer une tâche | [Catalogue des agents de conseil](docs/AGENT_CATALOG.md) |

**Prochaine tâche :** relire les choix ouverts de cache, de mise à jour et d'interface
(`CORE-001-F03/F04`, `UI-001-F01 à F04`) et les illustrations (`LAB-002-F01/F02`),
puis décliner le lien matériel/noyau (`LAB-002-F03`), sans simulateur ni exécution réelle.
Les adresses et l'installation sont acceptées sous DEC-030 et DEC-031, sans être développées.
Restent soumis à validation : le
[catalogue](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-001-catalogue.md) (`EDU-001`), le
[format de leçon](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md), le
[cycle de cache](docs/02_FUNCTIONAL_SPECIFICATIONS/CORE-001-cache.md) (`CORE-001-F03`) et la
[mise à jour](docs/02_FUNCTIONAL_SPECIFICATIONS/CORE-001-mise-a-jour.md) (`CORE-001-F04`), la
[navigation](docs/02_FUNCTIONAL_SPECIFICATIONS/UI-001-navigation.md) (`UI-001-F01`) et les
[composants et focus](docs/02_FUNCTIONAL_SPECIFICATIONS/UI-001-composants-focus.md) (`UI-001-F02`), les
[états et erreurs](docs/02_FUNCTIONAL_SPECIFICATIONS/UI-001-etats-erreurs.md) (`UI-001-F03`) et les
[illustrations et mouvement réduit](docs/02_FUNCTIONAL_SPECIFICATIONS/UI-001-illustrations-mouvement.md) (`UI-001-F04`), la
[séquence de démarrage illustrée](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-002-demarrage.md) (`LAB-002-F01`) et les
[nœuds et propriétés illustrés](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-002-noeuds-proprietes.md) (`LAB-002-F02`), ainsi que le
choix du domaine avant la mise en ligne. Les définitions du
[glossaire](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-003-glossaire.md) attendent une relecture par une
personne qui connaît Linux et, pour certaines, une source. Une personne doit aussi ouvrir les adresses
des [ressources](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md).
En parallèle, faire essayer la leçon témoin par un débutant et la faire relire par un
référent Linux avant d'en rédiger d'autres.

**Licence :** [MIT](LICENSE) pour les créations originales du projet.
Les documents, logiciels et illustrations de tiers restent sous leurs
licences respectives ; un lien vers une source ne la place pas sous MIT.
