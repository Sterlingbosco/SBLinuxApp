# Audit de cadrage — Embedded Linux Academy

26 décembre 2026 · Phase documentaire 0 · **Périmètre MVP validé par le mainteneur.**
Ce document audite un projet, pas une application existante. Les critères
ci-dessous sont des conditions de livraison, pas des résultats de tests.

## 1. Quel produit livrer ?

Le test le plus utile n'est pas « une page de cours s'affiche ». Un étudiant
doit pouvoir découvrir le rôle du noyau, le distinguer d'un programme au cours
d'une manipulation, comprendre une réponse incorrecte, puis reprendre au bon
endroit le lendemain sur le même appareil. Ce parcours peut se faire sans
compte, sans carte ARM et sans serveur Linux. C'est un bon premier incrément ;
ce n'est pas, à lui seul, le MVP.

| Source | Rôle dans l'audit |
| --- | --- |
| [Cahier des charges v1.0](Cahier_de_charge.md) | Référence produit. §§1–4 : objectifs, publics, cinq espaces et programme ; §§5–9 : expérience, pratique et motivation ; §§10–12 : architecture et qualité ; §§13–20 : livraison, mesures, droits et vision. |
| [Recommandations de méthode](recommandation.md) | Prescrit l'ordre des livrables, les identifiants stables et la validation de l'audit **avant** la WBS, les spécifications et le code. |
| [Recommandations complémentaires](autres_recommandations.md) | Reprend le cahier avec un préambule et une conclusion stratégiques : apprendre, pratiquer, progresser, construire. Demande quatre livrables distincts : SFD, architecture, référentiel pédagogique et maquettes. Ce n'est pas un deuxième backlog. |

**Points forts.** Les quatre profils (débutant, intermédiaire, avancé,
formateur) ont des besoins distincts ; les exercices et projets produisent
des résultats observables ; les références techniques sont identifiées. La
séparation entre une simulation, un environnement isolé et une carte réelle
permet d'être honnête sur ce que l'apprenant sait effectivement réaliser.

## 2. Périmètre recommandé (MoSCoW)

Les identifiants désignent des exigences, non des numéros de sprint.
Les niveaux du programme (0 à 13), les parcours éditoriaux et les niveaux XP
ne doivent pas partager un compteur.

| Priorité | ID / source du cahier | Capacité et preuve attendue |
| --- | --- | --- |
| Must | EDU-001 · §§3–5, 14, 16 | Quatre parcours en français : introduction, commandes, architecture Kernel, bootloader et Device Tree. Un navigateur neuf permet de choisir un parcours, lire ses prérequis puis suivre ses leçons dans l'ordre. |
| Must | EDU-002 · §§5, 15–17 | Au lancement : au moins **30 leçons, 20 quiz, 15 exercices interactifs et 2 projets pratiques**. Chaque leçon a des objectifs, une manipulation, un résumé et des références ; chaque réponse évaluée a un retour explicatif. Vérifier les volumes sur le catalogue publié, pas sur des titres vides. |
| Must | LAB-001 · §§3, 7, 14 | Terminal explicitement « simulé », commandes autorisées et arborescence virtuelle par exercice. Une commande inconnue est expliquée ; réinitialiser un exercice ne change pas son voisin. Aucun shell hôte. |
| Must | USER-001 · §§3, 9–10, 14–15 | Dashboard invité, reprise locale après fermeture, export/import des données. Une sauvegarde invalide est refusée **sans modifier** la progression existante. Pas de compte requis. |
| Must | GAME-001 · §§6, 14–15 | XP configurables et badges liés à des apprentissages vérifiés. Recharger une réussite ne doit pas attribuer deux fois sa récompense. Définir avant développement ce qui constitue une nouvelle réussite. |
| Must | EDU-003 · §§9, 14 | Recherche et glossaire : chercher « Device Tree » permet d'ouvrir une définition ou un contenu pertinent ; une recherche sans résultat propose une issue. |
| Must | UI-001 · §§5, 10, 12, 16 | Parcours complet au clavier et sur écran de 360 px ; vérifier aussi 768, 1024 et 1440 px. Prévoir focus visible, contrastes AA, libellés et réduction du mouvement ; ne pas certifier WCAG sur la seule foi d'un test automatique. |
| Must | CORE-001 · §§9–12, 14 | PWA sur GitHub Pages : après une première visite et la mise en cache d'une leçon, fermer, couper le réseau, rouvrir cette leçon et retrouver sa progression. Tester aussi une mise à jour du cache. |
| Must | OSS-001 · §§10–12, 17–18 | Contenus séparés de l'interface, sources et licences identifiables ; PR, revue et contrôles avant publication. Aucun secret livré ; aucun assistant enregistré comme contributeur du dépôt. |
| Should | LAB-002, GAME-002 · §§5–7, 15 | Visualisations boot et arbre matériel ; niveaux XP et défis guidés. Livrer des illustrations accessibles pour les notions du MVP même si les éditeurs et simulateurs complets viennent après. |
| Should | USER-002 · §§6, 9 | Favoris, notes, historique détaillé et révision ciblée : améliorent la reprise, mais ne sont pas requis pour terminer le premier parcours. |
| Could | GAME-003, I18N-001 · §§6, 9, 13 | Streak bienveillant, défis récurrents et première traduction anglaise. Préparer les identifiants et séparer les langues dès le MVP, sans promettre deux catalogues au lancement. |
| Won't (MVP) | LAB-003, USER-003 · §§7–8, 13–14, 19 | Pas de compilation réelle, de gestion de comptes ou de synchronisation cloud sur Pages. Émulation, cartes physiques, TP drivers/réseau complets, classements, certificats, collaboration et assistant pédagogique relèvent de versions ultérieures. |

**Couverture au-delà du MVP.** Les niveaux 0 à 4 alimentent les quatre
parcours initiaux. Conserver au programme le RootFS (5), les drivers (6), le
réseau (7), les toolchains (8), Buildroot (9), Yocto (10), le temps réel (11),
la maintenance et la sécurité (12), puis l'intégration industrielle (13).
Les huit projets du §8 jalonnent cette progression : découverte système,
RootFS, noyau ARM, Device Tree, driver, Buildroot, communications et système
industriel final. Ne pas faire dépendre les premiers cours d'un service de VM.

## 3. Écarts à trancher avant de spécifier

| Constat | Proposition et conséquence |
| --- | --- |
| §14 annonce quatre *parcours*, §16 quatre *modules* ; aucun minimum précis de contenu par parcours. | Un parcours n'est pas un module. Prévoir au moins un module validable par parcours ; compter séparément les deux dans la recette. |
| Les deux projets du §16 n'apparaissent pas dans la liste du §14. Plusieurs projets du §8 demandent une compilation réelle. | Maintenir les deux projets au lancement : découverte système et **lecture/configuration pédagogique** d'un Device Tree. Évaluer un schéma et un DTS annoté ; ne pas annoncer une compilation DTB validée. Un TP réel restera distinct. |
| PWA en phase produit 5 (§13), obligatoire au MVP (§14). Mode connecté au §10.4, reporté au §14. | Le premier incrément n'est pas la version de lancement. Valider le hors-ligne avant publication du MVP ; réserver le mode connecté à une version avec backend. |
| Niveaux et challenges présents dans la recette (§15), contrairement à la liste courte du §14. | Garder XP/badges obligatoires ; un premier niveau et un défi guidé ne bloquent pas la sortie (tranché par DEC-017). Ni championnat ni challenge quotidien nécessaires par défaut. |
| Le §5 demande un quiz par leçon, le §16 vise 20 quiz pour 30 leçons minimum. | Ce sont des minima, pas des plafonds. Si chaque leçon est publiée avec son propre quiz, 30 leçons impliquent au moins 30 quiz ; ne pas dégrader la leçon pour viser le chiffre le plus bas. |
| Le catalogue de commandes du niveau 1 est plus vaste que la simulation du §7.1. | Distinguer « notion enseignée » et « commande prise en charge ». Publier la liste exacte des commandes/options et tester succès et erreur pour chacune. |
| Le calendrier produit (§13) et les phases documentaires (recommandations §§4–15) portent des numéros similaires. | Nommer les phases « documentaire » ou « produit ». La première phase documentaire n'est pas l'autorisation de générer une app. |

## 4. Risques, dépendances et vérifications

| Risque | Réduction du risque / preuve demandée |
| --- | --- |
| Cours nombreux, techniquement périmés ou imprécis | Avant rédaction en série, faire relire une leçon témoin et son corrigé par un référent Linux ; identifier cible, versions et source primaire. Tester les prérequis avec un débutant. |
| Perte de progression (éviction navigateur, migrations, import) | Identifiants de contenu stables, sauvegarde versionnée et export utilisateur. Tester la reprise après mise à jour, le stockage indisponible et l'import d'une version inconnue. |
| Fausse promesse d'exécution, contenus ou entrées non fiables | Séparer les données d'exercice de leur interprétation. Aucune commande système ni contenu actif non revu. Si un labo distant est retenu plus tard : isolation, quotas, expiration et budget avant ouverture. |
| Pages sous un sous-chemin, liens profonds ou ancien service worker | Construire et tester sous le chemin du dépôt, y compris ouverture directe, navigation hors ligne et remplacement de version. Ne pas mettre de secrets ni d'API privée dans le client. |
| Adresse `github.io` partagée avec d'autres projets du même compte : même stockage du navigateur | Décider avant la mise en ligne : domaine propre au projet, ou risque accepté. Changer de domaine ensuite ferait perdre l'accès aux progressions locales, sauf export fait avant le changement. |
| NFR-01/10/12 difficiles à mesurer | En phase UX/QA, fixer appareil, navigateur, réseau, budget de chargement et scénario de reprise. Tester erreurs, absence de résultat et retour pédagogique en plus du cas nominal. |
| Accessibilité et volume des éditeurs sur petit écran | Tester un exercice en entier à 360 px et au clavier avant de choisir une bibliothèque ; réserver les outils lourds aux écrans qui en ont besoin. |
| Publication de ressources sans autorisation | Distinguer code original, cours, médias et dépendances. La licence MIT du projet (DEC-004) ne peut pas accorder de droits sur les ressources de tiers. Référencer plutôt que recopier. |
| Travail à plusieurs sur les mêmes décisions | Une tâche, une branche, des IDs stables, une revue humaine. Séparer l'assistance à la rédaction de l'identité Git ; vérifier les métadonnées avant tout envoi. |

Les NFR-02/03/07 sont couverts par les parcours mobile, clavier et hors
ligne ci-dessus. Pour NFR-04/05/06/08/09/11 : demander respectivement un
contrôle de types, des tests des chemins critiques, une revue des entrées et
dépendances, l'ajout d'une leçon sans modifier la navigation, un guide
reproductible depuis un clone neuf, et un catalogue indépendant de la langue
de l'interface.

## 5. Décisions et ordre des travaux

| ID | Statut | Choix proposé / alternative |
| --- | --- | --- |
| DEC-001 | Acceptée | MVP invité statique sur Pages. Un backend dès le lancement permettrait la synchronisation, mais introduirait comptes, exploitation et traitement de données sans servir la première boucle d'apprentissage. |
| DEC-002 | Acceptée | Conserver les volumes du §16 et les deux projets adaptés ci-dessus. Une démo d'une seule leçon est utile pour tester la conception, mais ne remplace pas la recette du MVP. |
| DEC-003 | À instruire en architecture | Évaluer React, TypeScript et Vite avec un contenu Markdown + métadonnées. Comparer à un générateur statique ; ne choisir MDX, éditeur riche ou lib d'animation qu'après identification d'un besoin concret. Préférences légères et progression structurée ont des besoins de stockage différents. |
| DEC-004 | Acceptée | Licence [MIT](../LICENSE) choisie par le mainteneur pour le projet. Pas de seconde licence CC pour les contenus originaux ; les ressources de tiers conservent leurs propres conditions. |
| DEC-005 | Exigence du mainteneur | Claude Code et Devin sont des outils locaux : ni auteur, ni co-auteur, ni committer, ni collaborateur GitHub. Cette règle ne retire pas les crédits légitimes de sources ou de contributeurs humains. |

**Décisions des 26 et 27 décembre 2026.** Le mainteneur a accepté DEC-006 à DEC-029.
Les quatre premières répondent aux questions laissées ouvertes par la WBS ;
DEC-010 complète les règles du quiz, DEC-011 fixe celles de l'exercice, DEC-012
celles des corrections, DEC-013 celles de la saisie dans le terminal simulé et DEC-014
celles de la vérification de son résultat. DEC-015 à DEC-017 portent sur la réussite, le reste
du terminal et la page d'accueil. DEC-018 à DEC-020 portent sur la sauvegarde,
l'export et les réglages ; DEC-021 à DEC-024, sur les points et les badges ; DEC-025 et DEC-026,
sur les projets ; DEC-027, sur la recherche ; DEC-028, sur le glossaire ; DEC-029, sur les
ressources. Accepter une règle ne veut pas dire qu'elle est développée ou testée.

| ID | Statut | Choix retenu / alternative écartée |
| --- | --- | --- |
| DEC-006 | Acceptée | Publier au lancement les [32 leçons listées ici](02_FUNCTIONAL_SPECIFICATIONS/EDU-001-couverture-mvp.md) : 71 des 96 chapitres des niveaux 0 à 4, les 25 autres étant reportés. Une leçon par chapitre couvrirait tout, mais triplerait la rédaction avant la première mise en ligne. |
| DEC-007 | Acceptée | Un prérequis non acquis **conseille** une leçon et ne bloque jamais l'accès. Bloquer guiderait davantage un débutant, mais empêcherait un formateur de partager une leçon précise et pénaliserait un lecteur déjà compétent. |
| DEC-008 | Acceptée | Le corrigé du quiz est masqué au début de chaque tentative et s'affiche après l'envoi des réponses. Le révéler avant l'envoi clôt la tentative sans réussite ; une autre peut commencer, avec des réponses vides. Tentatives illimitées et sans pénalité ; une réussite acquise n'est jamais retirée. Laisser le corrigé visible serait plus simple, mais on validerait en recopiant. Limite acceptée : un lecteur peut encore répondre de mémoire. |
| DEC-009 | Acceptée | Un quiz compte au moins **3 questions** et couvre chaque objectif de la leçon. Il est réussi à partir de **80 %** de bonnes réponses, seuil réglable et à ajuster après un essai avec des débutants. Une leçon est terminée quand son quiz est réussi, ainsi que son exercice s'il est vérifié par l'application ; l'ouvrir ou la faire défiler ne suffit pas. Selon le cahier §6.1, 20 XP récompensent la première réussite du quiz et 10 XP la leçon terminée, une seule fois par identifiant stable. Premier badge, « First Boot » : toutes les leçons publiées du premier module du parcours Introduction à Linux sont terminées ; il reste acquis si une leçon est ajoutée ensuite. |
| DEC-010 | Acceptée | Sept choix simples pour les [quiz du MVP](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-quiz.md) : réponses non envoyées effacées au rechargement ; mêmes questions, même ordre à chaque tentative ; envoi refusé s'il manque une réponse ; pas de demi-point ; un seul seuil pour tout le site ; trois formes de question ; détail des réponses non transmis. Les alternatives figurent dans la spécification. Le dernier choix est à réexaminer avec la révision ciblée (`USER-002-F02`). |
| DEC-011 | Acceptée | Neuf choix pour les [exercices du MVP](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-exercice.md) : tous les critères doivent être atteints ; les règles de DEC-008 s'appliquent aussi à l'exercice, donc voir le corrigé avant de réussir termine l'essai et une réussite n'est jamais retirée ; vérification illimitée, travail conservé ; indices disponibles dès le début ; indices sans effet sur la réussite ni les XP ; retour à l'état de départ au rechargement ; seules les réussites sont transmises ; valeurs acceptées en hexadécimal, dans l'exercice **et dans le quiz** ; pas de code écrit librement. Les alternatives figurent dans la spécification. |
| DEC-012 | Acceptée | Sept choix pour les [corrections du MVP](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-correction.md) : dans un quiz, une phrase par mauvais choix et au moins une erreur prévue pour les autres questions ; erreur non prévue dans un quiz : explication générale seule ; association d'un exercice : un seul critère, nombre de paires à revoir sans les nommer ; textes écrits à l'avance et relus, sans génération automatique ; un seul message par question ou par critère ; 60 mots environ par message ; corrigé du quiz demandé avant l'envoi : réponses non commentées. Les alternatives figurent dans la spécification. |
| DEC-013 | Acceptée | Cinq choix pour la [saisie dans le terminal simulé](02_FUNCTIONAL_SPECIFICATIONS/LAB-001-aide-historique.md) : compléter seulement les noms de commandes, sur demande et avec confirmation ; aucun historique conservé entre deux essais ; répétitions et lignes refusées gardées dans l'historique ; un seul brouillon, que remplace une ligne rappelée puis modifiée ; focus laissé sur le bouton « Envoyer » après son activation. Les alternatives figurent dans la spécification. Ne tranche ni les fichiers simulés (`LAB-001-F01`), ni la liste des commandes (`LAB-001-F02`). |
| DEC-014 | Acceptée | Huit choix pour la [vérification dans le terminal simulé](02_FUNCTIONAL_SPECIFICATIONS/LAB-001-verification.md) : quatre sortes de critères et six constats d'erreur ; « chemin bloqué » testé en premier et « majuscules » avant « mauvais emplacement », **deux exceptions à l'ordre fixé par l'auteur dans DEC-012** ; message complété par un nom ou un chemin lu dans l'état ; vérification indépendante des droits de l'élève, avec une note ; ligne non envoyée signalée ; mention « Votre travail a changé » affichée sans annonce, à confirmer avec un lecteur d'écran ; corrigé et erreurs prévues rejoués avant publication ; critères lisibles dans la page, une réussite ne certifiant rien. Les alternatives figurent dans la spécification. |
| DEC-015 | Acceptée | Cinq choix sur la [réussite d'une leçon](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-reussite.md) : une leçon terminée le reste si son exercice devient vérifié ; acquis réévalués après un import ou un nouveau catalogue, avant d'afficher la progression ; seule une réussite enregistrée donne droit à une récompense ; en cas de doublon, plus petite version puis date la plus ancienne ; annonce dans la page, sans fenêtre. Les alternatives figurent dans la spécification. |
| DEC-016 | Acceptée | Terminal simulé, suite : [fichiers texte et répertoires ordinaires](02_FUNCTIONAL_SPECIFICATIONS/LAB-001-systeme-fichiers.md), sans liens symboliques ni montages ; [dix commandes](02_FUNCTIONAL_SPECIFICATIONS/LAB-001-commandes.md) et leurs seules formes décrites, sans `rm` ni `ip` ; sept choix pour [recommencer un exercice](02_FUNCTIONAL_SPECIFICATIONS/LAB-001-reinitialisation.md), dont une confirmation seulement s'il y a un travail à perdre ; pas de confirmation après une réussite ou un corrigé ; champs de réponse vidés ; indices refermés quand on recharge ou quitte la page, pas avec « Recommencer » ; une phrase d'avertissement, sans fenêtre au départ ; travail gardé en cas d'échec ; bouton dans le bilan. Les alternatives figurent dans les spécifications. Un besoin de réparer sans recommencer rouvrirait le choix sur `rm`. |
| DEC-017 | Acceptée | Huit choix pour la [page d'accueil et la reprise](02_FUNCTIONAL_SPECIFICATIONS/USER-001-tableau-de-bord.md). **Trois s'écartent du cahier :** niveau, défis et révisions reportés après le lancement (§3.1) ; temps d'apprentissage non mesuré (§3.1), car une page ouverte ne prouve pas un apprentissage ; page détaillée de progression (§3.5) reportée après le lancement et rattachée à `USER-002-F03`. **Les cinq autres :** reprendre la dernière leçon ouverte, avec un lien par parcours ; mener à l'étape restante seulement si l'autre est réussie ; compter en leçons, les projets venant avec `PROJ-001` ; première visite sans totaux ni badges ; « en cours » seulement après une réussite, un module terminé pouvant le redevenir. Les alternatives figurent dans la spécification. |
| DEC-018 | Acceptée | Neuf choix pour la [sauvegarde sur l'appareil](02_FUNCTIONAL_SPECIFICATIONS/USER-001-sauvegarde-locale.md) : points recalculés, jamais enregistrés, donc un nouveau barème change les totaux existants ; données illisibles traitées en bloc ; enregistrement suspendu si le format est plus récent ; une phrase prévient que le navigateur peut effacer ; effacement complet seulement, réglages et leçons en cache gardés ; message propre au format plus récent, **qui remplace le message commun de `USER-001-F01`** ; une page dont le format est plus ancien que celui des données n'écrit plus, mais un onglet compatible peut continuer après conversion ailleurs ; une réussite en attente disparaît si la progression est effacée ailleurs ; score de tous les quiz envoyés conservé. La formulation sur l'onglet est précisée après revue de cohérence, sans changer la protection des données contre un ancien format. Les alternatives figurent dans la spécification. |
| DEC-019 | Acceptée | Douze choix pour l'[export et l'import](02_FUNCTIONAL_SPECIFICATIONS/USER-001-export-import.md) : résumé avant l'ajout ; ajouter sans jamais remplacer ; pas d'import si les données de l'appareil sont illisibles ; dernière leçon ouverte de l'appareil gardée ; fichier sans mot de passe ; réglages non exportés, **écart au cahier §10.5** ; fichier modifié mais bien formé accepté, à rouvrir avant tout classement ou certificat ; import refusé si le résultat dépasse la limite de taille ; leçon terminée sans quiz réussi gardée ; badge en double à la date la plus ancienne ; contenu inconnu gardé et signalé ; nouveau résumé si la progression a été effacée entre-temps. Les alternatives figurent dans la spécification. |
| DEC-020 | Acceptée | Dix choix pour les [réglages d'affichage](02_FUNCTIONAL_SPECIFICATIONS/USER-001-preferences.md) : taille du texte et animations seulement, un seul thème ; trois tailles, jusqu'à une fois et demie ; jamais plus d'animations que ce que demande l'appareil ; « Toujours réduites » arrête aussi l'animation de réussite, **ce qui complète DEC-015** ; images fixes à étapes à la place d'une animation explicative ; accès dans l'en-tête de toutes les pages ; « Rétablir » sans confirmation ; valeur illisible remplacée sans message ; autre onglet mis à jour au retour ; pas d'export. Les alternatives figurent dans la spécification. |
| DEC-021 | Acceptée | [Barème des points](02_FUNCTIONAL_SPECIFICATIONS/GAME-001-bareme.md), en complément de DEC-009 : 20 points par exercice vérifié ; 40 points réservés aux vrais travaux pratiques, plus tard ; 150 points par projet quand `PROJ-001` sera spécifié ; 100 points par challenge difficile, plus tard ; **aucun bonus de chapitre ou de parcours, écart au cahier §6.1** : une leçon ajoutée rendrait ce bonus contestable. |
| DEC-022 | Acceptée | Sept choix pour la [page du barème](02_FUNCTIONAL_SPECIFICATIONS/GAME-001-bareme.md) : un barème unique, sans exception par leçon ; lien « Comment gagner des points ? » présent même sans total, **ce qui complète DEC-017** ; accord du mainteneur pour baisser une valeur ; valeur 0 acceptée ; page avec le détail du total ; pas de total « encore à gagner » ; changement daté et expliqué, sans calculer l'écart de chaque élève. Les alternatives figurent dans la spécification. |
| DEC-023 | Acceptée | Cinq choix pour l'[attribution des points](02_FUNCTIONAL_SPECIFICATIONS/GAME-001-attribution.md) : points annoncés avec la réussite et l'import, **ce qui complète DEC-015 et DEC-019** ; une seule somme par action ; pas d'annonce pour une leçon terminée par un nouveau catalogue ; confirmation avant tout changement d'identifiant ; identifiant publié jamais réutilisé. Les alternatives figurent dans la spécification. |
| DEC-024 | Acceptée | Onze choix pour les [badges](02_FUNCTIONAL_SPECIFICATIONS/GAME-001-badges.md) : quatre au lancement ; First Boot lié au module Introduction à Linux, quelle que soit sa place, **ce qui précise DEC-009** ; Terminal Master limité au module Commandes Linux, **écart au cahier §6.3** ; badges sans points ; badge nommé dans les messages, **ce qui complète DEC-015 et DEC-019** ; badges possibles montrés à l'avance, sans compteur ; noms anglais du cahier, condition en français ; pas d'annonce pour un badge constaté à l'ouverture ; badge gardé affiché même sans réussite, et badge absent du catalogue signalé, **ce qui complète DEC-017** ; condition actuelle affichée. Les alternatives figurent dans la spécification. |
| DEC-025 | Acceptée | Projets du lancement, [découverte d'un système](02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-decouverte-systeme.md) (neuf choix) et [Device Tree](02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-device-tree.md) (six choix). **Communs :** production complétée par le site, donc identique pour tous ; étapes dans n'importe quel ordre ; règles des exercices appliquées aux étapes, **ce qui étend DEC-011, DEC-012 et DEC-014** ; pas d'épreuve finale distincte ; 150 points à la fin du projet, aucun par étape, **ce qui précise DEC-021**. **Projet 1 :** boîtier de la leçon 4 ; une étape par livrable, schéma en dernier ; schéma par association et ordre ; terminal simulé, **ce qui étend DEC-016** ; système en lecture seule. **Projet 2 :** champs à compléter, sans code libre ; carte inventée aux composants réels ; même boîtier ; cinq étapes ; relecture d'un second boîtier avec de vrais messages de `dtc` ; fichier terminé copiable. Les alternatives figurent dans les spécifications. |
| DEC-026 | Acceptée | Douze choix pour les [règles communes aux projets](02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-regles-communes.md) : étapes réussies et « projet terminé » enregistrés avec les règles des leçons, **ce qui étend DEC-015 et DEC-018** ; grille sans note ; projet terminé gardé si une étape s'ajoute ; production toujours dans la version actuelle ; parcours et badges inchangés par un projet ; projet affiché sur l'accueil une fois son parcours commencé et cité quand toutes les leçons sont terminées, une étape réussie suffit pour quitter la première visite, et une leçon relue depuis un projet ne change pas « Reprendre », **ce qui complète DEC-017** ; projet proposé à la fin de la leçon qu'il suit, **ce qui complète DEC-015** ; leçon relue dans un nouvel onglet pendant une étape ; projets et étapes comptés à part à l'import, **ce qui complète DEC-019** ; projet mis en cache en entier. Les alternatives figurent dans la spécification. |
| DEC-027 | Acceptée | Quatorze choix pour la [recherche](02_FUNCTIONAL_SPECIFICATIONS/EDU-003-recherche.md) : titres, objectifs, résumés et notions comparés, pas le texte complet ; exercices et chapitres trouvés par leur leçon, **écart au cahier §9.3** ; tous les mots exigés, début de mot accepté dès trois caractères ; seules les dix commandes simulées présentées, chacune ouverte au passage qui l'explique ; accès dans l'en-tête, en nouvel onglet depuis une leçon ou une étape ; dans ce cas, « Reprendre » ne change pas, **ce qui complète DEC-017** ; une seule liste sans filtre ; lancement par Entrée ou bouton ; correction proposée, jamais appliquée d'office ; mots équivalents déclarés dans le glossaire ; ordre identique pour tous, aucune recherche gardée par le site ; lien partageable, qui contient les mots cherchés ; publication refusée si une recherche de référence échoue. Les alternatives figurent dans la spécification. |
| DEC-028 | Acceptée | Quatorze choix pour le [glossaire](02_FUNCTIONAL_SPECIFICATIONS/EDU-003-glossaire.md) : définition ouverte sur place, dans la leçon ; mot actif à sa première apparition seulement ; aucun renvoi dans les quiz, consignes et indices ; renvois choisis par l'auteur ; noms français quand ils sont courants ; 59 notions, dont trois sans leçon ; 220 caractères au plus par définition ; source non affichée ; nouvel onglet depuis une leçon, une étape ou la page d'un projet ; dans ce cas, « Reprendre » ne change pas, **ce qui complète DEC-017** ; une seule page ; glossaire mis en cache avec le catalogue et la recherche ; publication refusée s'il manque un mot du cahier ; contenu trouvé seulement par l'équivalence d'un nom contenu dans un autre placé en fin de liste, sept recherches de référence ajoutées et quatre résultats revus, **ce qui complète DEC-027**. Accepter ces règles ne vaut pas relecture des définitions, qui reste à faire. Les alternatives figurent dans la spécification. |
| DEC-029 | Acceptée | Quatorze choix pour les [ressources et leurs versions](02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md) : treize ressources, même non citées ; deux groupes, sans filtre ; une version de référence par ressource ; Linux 6.12, U-Boot 2024.10, Devicetree Specification 0.4, GCC 14.2.0 et Yocto 5.0 ; changement de version leçon par leçon, l'ancienne restant affichée ; versions revues deux fois par an ; source non officielle ou demandant un compte en dernier recours, signalée ; publication refusée pour une leçon ou un projet sans source, ou une famille du cahier sans ressource ; lien douteux retiré aussitôt ; contrôle mensuel des adresses, sans bloquer la publication ; alerte à un mainteneur désigné, un arrêt du contrôle pouvant n'être vu que six mois plus tard ; liens externes dans un nouvel onglet ; « Signaler un lien » par GitHub ; deux recherches de référence ajoutées, **ce qui complète DEC-027**. Une personne doit encore ouvrir les treize adresses avant publication. Les alternatives figurent dans la spécification. |

Exemple pour DEC-008 et DEC-009 : un quiz de 5 questions est réussi avec
4 bonnes réponses ; avec 3 ou 4 questions, toutes doivent être justes. Avec
2 sur 3, l'apprenant lit les explications, recommence, obtient 3 sur 3 et
reçoit 20 XP, plus 10 XP si la leçon est alors terminée. Refaire ce quiz,
recharger la page ou réimporter sa sauvegarde ne rapporte rien de plus.

**Chemin de décomposition :**

1. Après validation de cet audit : phase documentaire 1, `01_WORK_BREAKDOWN_STRUCTURE.md`. Répartir les exigences entre socle, pédagogie, évaluations, labs, gamification, utilisateur, projets, infrastructure et contribution.
2. Phases 2–3 : spécifications fonctionnelles par domaine, navigation, maquettes et cas d'erreur mobile. Définir réussite d'un quiz, nouvelle tentative, seuils XP et reprise.
3. Phases 4–6 : architecture, données et labs. Fixer identifiants, contrats, migrations et limites de simulation **avant** de détailler leur implémentation.
4. Phase 7 : référentiel pédagogique, ordre des prérequis, une leçon témoin et son évaluation avant production du catalogue.
5. Phases 8–10 : tâches dépendantes, matrice exigence → fonctionnalité → histoire utilisateur → tâche → test → critère, jalons MVP/1.0/1.5/2.0 et conditions de sortie.
6. Phase 11 : consolider contexte, règles, backlog, décisions, modèles et critères pour les agents. Les consignes de démarrage du dépôt ne remplacent pas ces livrables.

**Sortie de phase :** périmètre invité/simulé, volumes de lancement et deux
projets validés ; licence MIT retenue séparément. La [WBS](01_WORK_BREAKDOWN_STRUCTURE.md)
peut servir de base aux spécifications. Les bibliothèques et seuils de performance
attendent leur phase. Aucune fonctionnalité ni conformité WCAG n'est déclarée livrée.
