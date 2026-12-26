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
| Comprendre la page d'accueil et la reprise d'une leçon | [Tableau de bord](docs/02_FUNCTIONAL_SPECIFICATIONS/USER-001-tableau-de-bord.md) |
| Retrouver la méthode et la vision d'origine | [Méthode](docs/recommandation.md) · [Recommandations complémentaires](docs/autres_recommandations.md) |
| Travailler sur le dépôt | [Contribution](CONTRIBUTING.md) · [Règles partagées](AGENTS.md) · [Sécurité](SECURITY.md) |
| Trouver un spécialiste avant de lancer une tâche | [Catalogue des agents de conseil](docs/AGENT_CATALOG.md) |

**Prochaine tâche :** spécifier la sauvegarde locale de la progression (`USER-001-F02`). Restent soumis
à validation : les hypothèses des [règles de réussite](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-002-reussite.md),
les fichiers simulés (`LAB-001-F01`), la liste des commandes (`LAB-001-F02`),
la [réinitialisation d'un exercice](docs/02_FUNCTIONAL_SPECIFICATIONS/LAB-001-reinitialisation.md) (`LAB-001-F05`)
et le [tableau de bord](docs/02_FUNCTIONAL_SPECIFICATIONS/USER-001-tableau-de-bord.md) (`USER-001-F01`). En parallèle, faire essayer la leçon
témoin par un débutant et la faire relire par un référent Linux avant d'en rédiger
d'autres. Le barème XP reste un lot distinct.

**Licence :** [MIT](LICENSE) pour les créations originales du projet.
Les documents, logiciels et illustrations de tiers restent sous leurs
licences respectives ; un lien vers une source ne la place pas sous MIT.
