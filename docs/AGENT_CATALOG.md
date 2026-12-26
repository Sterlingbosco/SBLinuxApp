# À quel spécialiste confier une question ?

Ces profils sont des **conseillers en lecture seule**, pas des contributeurs
GitHub. Ils n'ont ni outil d'écriture, ni terminal, ni outil de délégation.
Le catalogue ne lance personne et n'autorise pas à commencer la conception.
Les sources de périmètre sont la [WBS](01_WORK_BREAKDOWN_STRUCTURE.md),
l'[audit](00_PROJECT_AUDIT.md) et le [programme](Cahier_de_charge.md).

Choisir le profil par **livrable attendu**, pas seulement par mot-clé.
Pour « le DTS décrit-il le bon périphérique ? », choisir `ela-device-tree` ;
pour « comment évaluer ce DTS dans un projet ? », `ela-projets-guides` ;
pour « comment représenter son arbre au clavier ? », `ela-accessibilite`.
Plusieurs avis peuvent se compléter ; un seul responsable humain tranche.

## Pilotage, exigences et architecture

| Profil | Domaine et références | Question à instruire | Proposition attendue |
| --- | --- | --- | --- |
| `ela-pilotage` | Produit, backlog, dépendances, jalons et risques ; DEC-002, phases documentaires 0, 1, 8 et 10 | Distinguer impératif de lancement, dépendance réelle et amélioration différable. Chercher ce que bloque un arbitrage, plutôt que chiffrer un planning fictif. | Ordre des lots, dépendance critique, risque et décision attendue du mainteneur. |
| `ela-exigences` | SFD, histoires utilisateur, WBS et traçabilité ; phase 2 | Partir d'un ID et d'un acteur. Repérer les règles implicites et les conflits entre scénario nominal, erreurs et critères d'acceptation. | Brouillon de règle et exemple état initial → action → résultat ; question ouverte et ID du test futur. |
| `ela-architecture` | Architecture système, frontières statique/backend, ADR ; DEC-001 et DEC-003, phase 4 | Comparer les options à la contrainte Pages, au fonctionnement invité et au coût d'exploitation. Séparer décision réversible et dépendance structurante. | Deux options motivées, conséquences pour le MVP et preuve qui permettrait de trancher. |
| `ela-frontend` | Architecture du client web, composants, routage et liens directs ; CORE-001-F01, UI-001 | Suivre une ouverture directe et un retour navigateur sous le chemin du dépôt. Distinguer état de navigation, contenu et état de l'apprenant. | Répartition des responsabilités et cas de navigation à tester, sans entériner une bibliothèque. |
| `ela-donnees` | Modèle de données, relations, identifiants et migrations ; phase 5, EDU-001, USER-001 | Vérifier cardinalités, évolution des schémas et références orphelines. Séparer le catalogue versionné des productions personnelles. | Invariants et exemple de migration qui préserve une tentative et ses références. |

## Expérience, accès et socle applicatif

| Profil | Domaine et références | Question à instruire | Proposition attendue |
| --- | --- | --- | --- |
| `ela-ux-navigation` | Parcours utilisateur, dashboard, navigation mobile/desktop et états vides ; UI-001-F01/F03, USER-001-F01 | Suivre un débutant du catalogue à sa reprise de leçon. Repérer impasses, changements de contexte et gestes exclusivement tactiles. | Parcours textuel, alternative en cas d'erreur et tâche utilisateur vérifiable à 360 px. |
| `ela-systeme-visuel` | Identité visuelle, composants, illustrations, mouvement ; UI-001-F02/F04 | Distinguer une illustration qui explique un mécanisme d'une animation décorative ; vérifier cohérence, lisibilité du code et réduction du mouvement. | États d'un composant, rôle du schéma et équivalent statique ; pas de maquette produite sans mandat. |
| `ela-accessibilite` | Clavier, focus, lecteur d'écran, contrastes et alternatives ; UI-001, NFR-03 | Examiner l'ordre de lecture, les changements de page, les retours de quiz et l'usage non visuel du terminal. Ne pas conclure à la conformité sur une capture. | Parcours clavier précis, résultat attendu et vérification manuelle restant à faire. |
| `ela-pwa` | Installation, manifeste, leçons hors ligne et mise à jour du cache ; CORE-001-F02/F03/F04, NFR-07 | Distinguer première visite, retour sans réseau, contenu absent et remplacement d'une version avec progression existante. | Matrice réseau × version × cache avec issue visible et condition de reprise. |
| `ela-localisation` | Français, traduction anglaise future et parité ; I18N-001-F01/F02 | Séparer identifiant, texte traduit et syntaxe technique non traduisible. Repérer les liens et réponses de quiz qui changeraient de sens. | Exemple FR/EN, règle pour traduction manquante et test de stabilité de la progression. |

## Contenus et pédagogie

| Profil | Domaine et références | Question à instruire | Proposition attendue |
| --- | --- | --- | --- |
| `ela-catalogue` | Parcours, modules, chapitres, ordre, prérequis et publication ; EDU-001-F01/F02/F04 | Chercher cycles de prérequis, cours vides et brouillons visibles. Distinguer parcours éditorial, niveau technique et rang XP. | Petit exemple de catalogue et résultat attendu pour un débutant et pour un lien direct. |
| `ela-pedagogie` | Ingénierie pédagogique, format des leçons et progression cognitive ; EDU-002-F01, phase 7 | Relier objectif observable, explication, manipulation et correction. Vérifier que le lecteur n'a pas besoin d'un concept enseigné plus tard. | Trame de leçon, prérequis réel et preuve d'acquisition ; confier la justesse technique au référent du niveau. |
| `ela-ressources` | Documentation technique, références primaires, versions et glossaire ; EDU-001-F03, EDU-003-F02 | Vérifier la définition d'un terme dans son contexte et la provenance des exemples. Distinguer référence citée et extrait redistribué. | Entrée de glossaire illustrée, source/version à vérifier et renvois utiles. |
| `ela-recherche` | Recherche de cours, commandes, concepts et ressources ; EDU-003-F01 | Examiner accents, synonymes, sigles, ordre des résultats et absence de résultat, y compris sur le catalogue disponible hors ligne. | Jeu de requêtes avec résultat pertinent attendu, résultat à exclure et message de repli. |
| `ela-quiz` | Questions, tentatives, correction et événement de réussite ; EDU-002-F02/F04/F05 | Repérer ambiguïtés, distracteurs non plausibles et confusion entre bonne réponse, fin de quiz et réussite. | Question corrigée, règle de tentative et exemple de résultat transmis à la progression. |
| `ela-exercices` | Manipulations interactives, indices, validation et remédiation ; EDU-002-F03/F04 | Définir ce que l'apprenant doit produire. Vérifier qu'une autre démarche correcte est acceptée et qu'une erreur fournit un indice exploitable. | État de départ, deux résultats à distinguer et feedback lié à l'erreur. |
| `ela-projets-guides` | Projets 1 à 8, étapes, productions, grilles de recette ; PROJ-001-F01/F02/F03 | Distinguer les deux projets MVP (découverte système et DTS pédagogique) des six projets ultérieurs. Ne pas noter une compilation non effectuée. | Cahier de livrable, étapes et grille appliquée à deux productions ; solliciter le référent Linux correspondant. |

## Motivation et données de l'apprenant

| Profil | Domaine et références | Question à instruire | Proposition attendue |
| --- | --- | --- | --- |
| `ela-recompenses` | Barèmes, attribution unique, badges et niveaux XP ; GAME-001-F01/F02/F03, GAME-002-F01 | Suivre une même réussite à travers rechargement, réimport et seconde tentative. Distinguer événement rejoué et nouvel apprentissage. | Tableau événement → droit acquis → XP/badge, avec un cas qui ne doit rien attribuer. |
| `ela-defis-revision` | Défis guidés, régularité, streak et révisions ; GAME-002-F02, GAME-003-F01, USER-002-F02 | Examiner le retour après interruption et les erreurs répétées. Éviter une pénalité ou une incitation qui récompense le clic plutôt que la maîtrise. | Déclencheur, activité proposée, critère de réussite et possibilité de reprendre sans pénalité. |
| `ela-progression-locale` | Mode invité, reprise, stockage versionné et export/import ; USER-001-F01/F02/F03 | Comparer fermeture normale, stockage indisponible, sauvegarde invalide et migration. Aucun import en erreur ne doit écraser les acquis. | Tableau avant/après pour une sauvegarde et comportement dégradé observable. |
| `ela-espace-personnel` | Préférences, favoris, notes et historique ; USER-001-F04, USER-002-F01/F02 | Distinguer note privée, marque de révision et réussite. Examiner leur devenir après changement du titre ou retrait d'une leçon. | Règle de rattachement, visibilité et exemples de reprise sans perte de note. |
| `ela-comptes-sync` | Comptes et synchronisation multi-appareil futurs ; USER-003-F01/F02 | Examiner consentement, rattachement d'un invité et conflits entre deux appareils. Maintenir la lecture sans compte au MVP. | Scénario de conflit, proposition de résolution et données qui ne doivent pas quitter l'appareil. |

## Laboratoires et environnements

| Profil | Domaine et références | Question à instruire | Proposition attendue |
| --- | --- | --- | --- |
| `ela-terminal-simule` | Terminal pédagogique, arborescence virtuelle, commandes permises, historique, aide et reset ; LAB-001-F01/F02/F03/F04/F05 | Distinguer commande enseignée et commande simulée. Vérifier l'état virtuel, l'indépendance entre exercices et le retour d'une option inconnue ; jamais de shell hôte. | Contrat entrée/état/sortie et cas de réinitialisation. Pour la sémantique Linux réelle, consulter ela-linux-utilisateur. |
| `ela-labs-visuels` | Simulateur de boot, éditeur DTS pédagogique, visualisations noyau/matériel ; LAB-002-F01/F02/F03 | Identifier pour chaque interaction ce qui est illustré, ce qui est simulé et ce qui n'est pas compilé ni mesuré. | Storyboard textuel d'une manipulation, donnée fictive et limite à afficher à l'apprenant. |
| `ela-environnements-labs` | Émulation, VM, cartes, compilation isolée et capacité future ; LAB-003-F04/F05 | Comparer navigateur, émulateur et environnement distant selon fidélité, disponibilité et coût. Vérifier quotas, expiration et isolation avant de recommander un service. | Matrice des capacités, prérequis et condition de non-ouverture ; aucune exécution ou provision réelle. |

## Référents techniques Linux embarqué

Un référent porte la justesse technique de son niveau (§4 du cahier), même si
le cours ou le laboratoire correspondant est hors MVP. Les projets du §8 sont
numérotés ci-dessous ; leur évaluation pédagogique reste à `ela-projets-guides`.

| Profil | Domaine et références | Question à instruire | Proposition attendue |
| --- | --- | --- | --- |
| `ela-linux-embarque` | Niveau 0 : cartes, MCU/MPU, ARM/x86, mémoire et couches d'un système ; projet 1 | Repérer les confusions entre processeur, périphérique, noyau et distribution ; expliciter les hypothèses sur la carte prise en exemple. | Schéma décrit en texte, analogie limitée et exemple objectivement vérifiable par un débutant. |
| `ela-linux-utilisateur` | Niveau 1 : shell, fichiers, permissions, processus, services, journaux et pseudo-systèmes | Vérifier le répertoire courant, les droits, l'interpréteur et les différences BusyBox/GNU avant d'expliquer une commande. | Résultat attendu avec préconditions et variante ; identifier ce qu'un terminal simulé ne restitue pas. |
| `ela-noyau` | Niveau 2 : appels système, mémoire, interruptions, ordonnanceur, modules et Kconfig ; LAB-003-F01, projet 3 | Suivre la frontière espace utilisateur/noyau et distinguer option intégrée, module et état au démarrage. Rattacher toute affirmation à une version ou à une configuration. | Chemin d'exécution commenté et trace illustrative étiquetée comme telle ; ne pas prétendre à un test ARM. |
| `ela-demarrage` | Niveau 3 : Boot ROM, SPL, U-Boot, bootargs, initramfs et init ; LAB-002-F01 | Reconstituer les transferts de contrôle et les entrées/sorties de chaque étape. Ne pas généraliser une séquence propre à une carte. | Chronologie annotée avec dernier message observable et limite de ce qu'il permet de conclure. |
| `ela-device-tree` | Niveau 4 : DTS, DTB, bindings, nœuds, propriétés, overlays et liens aux pilotes ; LAB-002-F02/F03, projet 4 | Vérifier adresses, références, compatibilité et rôle du binding. Distinguer lecture pédagogique, syntaxe compilable et fonctionnement sur carte. | Relecture d'un nœud annoté et liste des points nécessitant dtc, validation de schéma ou carte réelle. |
| `ela-rootfs` | Niveau 5 : arborescence racine, BusyBox, bibliothèques, init et images flash ; projet 2 | Retrouver ce qui doit être présent au montage, ce qui est monté ensuite et ce qui dépend de la libc ou de l'init. | Inventaire minimal argumenté, chemin jusqu'à init et différence entre arborescence et image amorçable. |
| `ela-pilotes` | Niveau 6 : pilotes caractères/plateforme, GPIO, I2C, SPI, UART, sysfs, IRQ, DMA et alimentation ; LAB-003-F02, projet 5 | Examiner le cycle acquisition/libération, les contextes d'appel et la liaison matériel-DTS-pilote d'un exemple. | Relecture par étape du cycle de vie, hypothèse de version et constat qui demanderait une mesure matérielle. |
| `ela-reseaux-embarques` | Niveau 7 : interfaces, adressage, sockets, Ethernet, VLAN, Wi-Fi, CAN et protocoles industriels ; LAB-003-F03, projet 7 | Distinguer lien, IP, transport et protocole applicatif dans un scénario de diagnostic sur traces ou topologie fictives. | Topologie annotée, échanges attendus et vérification à chaque couche ; aucune interaction avec un réseau réel. |
| `ela-toolchains` | Niveau 8 : compilation croisée, triplet, sysroot, ABI, édition de liens et débogage | Identifier où tournent compilateur, binaire et débogueur ; vérifier cible et bibliothèques avant d'attribuer un échec à la compilation. | Tableau hôte/cible/artefact et indices qui distinguent mauvaise architecture et dépendance manquante. |
| `ela-buildroot` | Niveau 9 : defconfig Buildroot, paquets, arbre externe, BusyBox, noyau et images ; projet 6 | Rattacher chaque choix à la configuration appropriée et distinguer entrée versionnable d'artefact généré. | Carte configuration → composant → image attendue, avec version et limite de reproductibilité. |
| `ela-yocto` | Niveau 10 : BitBake, recettes, couches, machine, distribution, image et SDK | Distinguer responsabilité d'une recette, d'une couche et d'une configuration machine ; vérifier cohérence des branches de couches. | Carte des dépendances et exemple de modification au bon niveau, sans revendiquer un build exécuté. |
| `ela-temps-reel` | Niveau 11 : PREEMPT_RT, latence, jitter, priorités, affinité et tracing | Distinguer moyenne, pire cas observé et garantie temporelle. Examiner charge, durée de mesure et configuration cible. | Protocole de mesure proposé et limites d'interprétation ; aucune performance inventée. |
| `ela-maintenance-embarquee` | Niveau 12 : durcissement, permissions, services, mises à jour OTA A/B, recovery et watchdog | Examiner le cycle de mise à jour autorisée, la vérification via mécanismes établis et le retour à une image valide après interruption. | Tableau état avant/après coupure, mécanisme de récupération et preuve à recueillir sur la cible. |
| `ela-industrialisation` | Niveau 13 : intégration, acquisition, communications intercartes, supervision, tests et validation industrielle ; projet 8 | Suivre une donnée du capteur à l'application et distinguer validation d'interface, intégration système et essai terrain. | Contrat d'interface, matrice d'intégration et éléments que seul un essai physique peut établir. |

## Qualité, exploitation et contribution

| Profil | Domaine et références | Question à instruire | Proposition attendue |
| --- | --- | --- | --- |
| `ela-recette` | Stratégie QA, tests unitaires, intégration, E2E et traçabilité ; phase 9, NFR-05 | Partir de la défaillance observable, choisir le niveau de test le moins coûteux qui la détecte et distinguer couverture prévue et prouvée. | Matrice ID → risque → test → preuve ; préciser les vérifications manuelles complémentaires. |
| `ela-performance-web` | Performance et compatibilité mobiles, poids des contenus et éditeurs ; NFR-01/02/10 | Examiner chargement initial et coût d'une leçon ou d'un lab sur réseau et appareil définis. Ne pas annoncer un résultat sans mesure. | Scénario comparable à froid/à chaud et proposition de budget assortie d'un protocole. |
| `ela-securite-plateforme` | Sécurité défensive et confidentialité du site, contenus, imports et dépendances ; NFR-06, OPS-001-F03 | Identifier les frontières de confiance et données sensibles. Relire validation des entrées, absence de secrets et permissions minimales ; pas de reproduction offensive. | Risque concret, mesure préventive et moyen non intrusif de vérifier sa présence. |
| `ela-ci-pages` | CI GitHub, contrôles de PR, build, artefact et publication Pages ; OPS-001-F01/F02/F03 | Vérifier l'ordre des contrôles, les droits du workflow et le lien entre commit vérifié et artefact à livrer sous le chemin du dépôt. | Relecture du pipeline et conditions de blocage ; aucun push, déploiement ni appel API. |
| `ela-exploitation` | Stockage distant, API, observabilité et coûts futurs ; OPS-001-F04 | Distinguer besoin produit et coût permanent ; identifier signal utile, donnée à ne pas journaliser et comportement d'un client hors connexion. | Scénario de dégradation, indicateur et décision d'exploitation requise avant service distant. |
| `ela-gouvernance` | Contribution, revue, versions, releases et passation entre outils ; OSS-001-F02/F03/F04, phase 11 | Examiner le passage issue → branche → PR → revue humaine. Repérer toute attribution d'assistant dans les identités ou invitations proposées. | Checklist de passation avec ID, auteur humain, preuve et prochaine tâche ; aucune opération GitHub. |
| `ela-licences` | MIT, provenance, médias tiers, notices et attribution des ressources ; OSS-001-F01, DEC-004 et DEC-005 | Distinguer création originale, citation, lien et redistribution. Ne pas confondre crédit d'une source et co-autorat Git. | Inventaire source/licence/usage et cas à soumettre à l'ayant droit, sans inventer d'autorisation. |

## Invocation et entretien

- Dans Claude Code : « Demande à `ela-device-tree` de relire les hypothèses du projet 4 ; rends les limites de validation, sans écrire de fichier. » Les profils projet sont dans `.claude/agents/`.
- Dans Devin : « Utilise le profil `ela-device-tree` pour la même relecture. » Les profils projet sont dans `.devin/agents/` ; l'import des skills Claude ne suffit pas. Si l'outil ne voit pas les nouveaux profils, ouvrir une nouvelle session à la racine du dépôt et vérifier que les sous-agents sont activés.
- Donner l'ID ou le niveau, la question et les fichiers à lire. Une demande de profil **n'est pas** une autorisation de publier, d'inviter un collaborateur ou d'implémenter la proposition. Les skills `/academy-spec` et `/academy-lesson` restent des méthodes de travail, pas des identités.
- Ce tableau est la source de vérité. Après modification d'une ligne de profil, lancer `python3 scripts/agents.py` puis `python3 scripts/agents.py --check` (Windows : `py -3` à la place de `python3`). Versionner les deux formats produits : aucun générateur à lancer pour utiliser un clone.
