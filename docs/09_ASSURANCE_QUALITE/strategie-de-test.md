# Stratégie de test et qualité

Phase documentaire 9 · **Neuf choix acceptés le 31 décembre 2026 (DEC-063), aucun test n'est encore écrit ni joué** · Lancement `1.0.0`.

**Pour qui :** la personne qui programme un essai, celle qui relit une PR, et le mainteneur qui décide d'une livraison.
Les cas eux-mêmes sont dans les fiches ; la [matrice](matrice-de-tracabilite.md) les relie aux exigences.

## L'idée

1. **Essayer au niveau le plus bas qui prouve le résultat.** Une règle de quiz se vérifie sans navigateur.
2. **Une règle, un essai juste et un essai faux.** Un contrôle qui ne sait pas refuser ne contrôle rien.
3. **Une personne reste nécessaire.** Un lecteur d'écran, un vrai iPhone ou un débutant ne se remplacent pas.
4. **Dire ce qui n'a pas été essayé.** « Non essayé » n'est jamais compté comme réussi.
5. **Des données fictives seulement.** Ni progression réelle, ni adresse personnelle, ni secret dans les essais et les comptes rendus.

## Les cinq niveaux

| Niveau | Ce qui l'exécute | Où est le test | Quand | Cas |
| --- | --- | --- | --- | ---: |
| **Règle** | Vitest, sans navigateur | À côté de la règle, dans `src/regles/` | Chaque PR | 44 |
| **Fabrication** | Vitest sur des fichiers d'exemple, justes et faux | Avec les outils, dans `outils/` | Chaque PR | 56 |
| **Navigateur** | Playwright, avec axe | `essais/` | Chaque PR | 347 |
| **Dépôt** | GitHub, ou un dépôt temporaire | Fiches `OPS-001` et `OSS-001` | Quand le réglage change, et avant une livraison | 49 |
| **Personne seule** | Recette à la main | Compte rendu | À la tâche indiquée, et avant une livraison | 36 |

62 cas des quatre premiers niveaux nomment aussi un lecteur d'écran, un appareil, un relecteur ou un débutant : leur
partie automatique ne suffit pas. La [matrice](matrice-de-tracabilite.md#répartition-des-cas-par-niveau) les liste.

## Les dix sortes de tests du cadrage

| Sorte | Ce qu'on vérifie | Comment | Exemple |
| --- | --- | --- | --- |
| **Unitaires** | Une règle seule : noter un quiz, lire un nombre, simuler `mkdir` | Niveau Règle | TEST-EDU-002-08 : `8,5`, `8.5`, `8,50`, puis `8 500` |
| **Intégration** | Plusieurs parties ensemble : activité, règles et stockage ; contenu et fabrication | Navigateur avec un vrai stockage ; Fabrication | TEST-USER-001-22 : deux onglets enregistrent chacun une réussite |
| **Fonctionnels** | Le résultat attendu d'une fiche, pour l'élève | Le cas de recette de la fiche, au niveau de la matrice | TEST-EDU-002-09 : révéler le corrigé, recommencer |
| **De bout en bout** | Un parcours entier : accueil, leçon, quiz, exercice, retour | Playwright, sur le site fabriqué, sous `/SBLinuxApp/` | TEST-EDU-001-03 : du plan à la leçon |
| **Écrans (*responsive*)** | 360, 768, 1024 et 1440 px, les trois tailles de texte, puis 320 px et zoom 400 % | Playwright ; un vrai téléphone avant une livraison | TEST-UI-001-27 : rien ne déborde |
| **Application et hors ligne** | Garder une leçon, rouvrir sans réseau, changer de version, réparer | Playwright avec un serveur d'essai ; installation, iPhone et Android à la main | TEST-CORE-001-09 à 54 |
| **Accessibilité** | Clavier, focus, annonces, contrastes ; objectif WCAG 2.2 AA | axe à chaque PR ; à la main, avec les trois lecteurs d'écran (DEC-063) : NVDA avec Firefox et Chrome sous Windows, VoiceOver avec Safari sur iPhone, TalkBack avec Chrome sur Android, pour la leçon, le quiz et le terminal (TEST-LAB-001-28) ; contraste élevé de Windows (TEST-UI-001-61) | TEST-UI-001-31 : finir un quiz au clavier |
| **Sécurité** | Aucun secret, aucun chargement d'un autre site, HTML refusé, import sans effet s'il est invalide, failles des paquets | Fabrication et Navigateur ; `npm audit` | TEST-OPS-001-48 à 50, 57, 60 ; TEST-USER-001-36 (import) ; TEST-EDU-001-10 (requêtes) |
| **Performance** | Au plus 60 ko de scripts compressés par leçon (DEC-059) ; attente annoncée | Mesure à la fabrication ; essai avec réseau lent | TEST-UI-001-33 : réseau retardé |
| **Contenus** | Fichiers valides ; corrigé rejoué ; sources ; relecture Linux ; un débutant | Fabrication, puis Personne | TEST-LAB-001-39 ; TEST-EDU-002-41 |

Axe trouve une partie des défauts d'accessibilité, pas tous : un essai vert n'est pas une conformité. Il passe aussi avec
le menu ouvert, un refus affiché, un quiz corrigé et le terminal utilisé ; ses résultats « à vérifier » sont lus par une
personne.

## Conditions d'essai

| Sujet | Règle |
| --- | --- |
| Moteurs automatiques | Chromium, Firefox et WebKit, par Playwright. WebKit ne remplace pas un iPhone |
| Appareils réels | La matrice de `CORE-001-F02` : Chrome sur Android ; Safari sur iPhone et iPad ; Edge sur Windows ; Safari sur macOS ; un navigateur sans installation, par exemple Firefox |
| Navigateurs pris en charge | Les deux dernières versions majeures de Chrome, Edge, Firefox et Safari (DEC-063) |
| Versions | Notées dans le compte rendu : appareil, système, navigateur, date, adresse, état du stockage et du cache |
| Adresse du site | Toujours essayer sous `/SBLinuxApp/` **et** à la racine |
| Hors connexion | Couper vraiment : suivre la méthode de [`OPS-001-F02`](../02_FUNCTIONAL_SPECIFICATIONS/OPS-001-mise-en-ligne.md) |

Dans les trois moteurs, on vérifie ce que voit l'élève. Les pannes viennent d'un serveur d'essai, ou d'un service worker
d'essai jamais publié. Observer un service worker et limiter réellement la place ne sont possibles qu'avec Chromium. Un
cas impossible dans un moteur est noté « non essayé ». Pour couper le réseau dans Playwright, arrêter le serveur, pas
seulement `setOffline` ; « fermer puis rouvrir » garde le même profil.

**Données d'essai.** Des leçons neutres pour les essais, jamais publiées ; les deux leçons d'essai du lot 1 ; des
sauvegardes inventées, une juste et une par défaut à refuser. Des sauvegardes inventées, produites par chaque version
publiée, sont gardées pour vérifier qu'elles restent lisibles : jamais celle d'une personne. Un faux secret est inventé,
jamais un vrai secret révoqué.

## Quand un test tourne, et ce qu'il bloque

| Moment | Ce qui tourne | Ce qu'un échec bloque |
| --- | --- | --- |
| Pendant la tâche | Les tests de la tâche | Rien n'est annoncé fini |
| Chaque PR | Installation, types, ESLint et Prettier, Vitest, fabrication, `npm audit`, Playwright avec axe (DEC-063) | La fusion ([`OPS-001-F01`](../02_FUNCTIONAL_SPECIFICATIONS/OPS-001-controles-pr.md), `F03`). Une faille grave ne bloque que si la PR change des paquets |
| Avant une livraison | Tout ce qui précède ; les failles de tous les paquets, revérifiées 24 heures au plus avant l'envoi ; la recette à la main demandée par `OSS-001-F04` selon le changement, complète au lancement | La mise en ligne ([`OSS-001-F04`](../02_FUNCTIONAL_SPECIFICATIONS/OSS-001-versions-livraison.md)) |
| Chaque mois | Adresses externes et failles | Rien ; une alerte (DEC-029, DEC-047) |

- **Un test rouge ne se relance pas tout seul.** Aucune relance automatique n'est réglée. À la main, une seule fois pour
  comprendre ; un vert obtenu ainsi ne suffit pas (`OPS-001-F01`).
- **Ne jamais affaiblir un test pour passer.** Le corriger demande d'expliquer pourquoi il avait tort.
- **Un défaut trouvé** donne d'abord un test qui le reproduit, puis la correction.
- **Une faille de sécurité** suit d'abord [`SECURITY.md`](../../SECURITY.md) : ni test, ni compte rendu public avant la
  correction.

## La recette à la main et son compte rendu

Une page par version (DEC-063), `docs/09_ASSURANCE_QUALITE/comptes-rendus/<numéro>.md`, créée avec la première recette.
Le dossier n'existe pas avant. Aucune donnée personnelle : un participant est « débutant 1 » ; ni capture montrant un
compte, ni nom d'appareil personnel.

| Cas ou vérification | Appareil, système, navigateur, lecteur d'écran, versions ; taille du texte et zoom | Date | Résultat | Remarque |
| --- | --- | --- | --- | --- |
| TEST-CORE-001-17 | Android, Chrome, versions relevées | jour de l'essai | réussi, échoué ou **non essayé** | ce qui a été vu |

**Une livraison est refusée** si un cas exigé par `OSS-001-F04` échoue ou n'est pas essayé, sauf le manque que cette
fiche permet au mainteneur d'accepter, avec sa raison écrite.

## Exigences non fonctionnelles du cahier

| Exigence | Comment elle est vérifiée | Cas ou tâche |
| --- | --- | --- |
| NFR-01 Performance | 60 ko de scripts au plus ; autres seuils à fixer après mesure (DEC-063) | TEST-OPS-001-56 ; TEST-UI-001-33 pour l'attente annoncée ; tâche 1.42 |
| NFR-02 Smartphone et ordinateur | Quatre largeurs, puis vrais appareils | TEST-UI-001-01, 02, 27, 31, 54 ; TEST-USER-001-52 |
| NFR-03 Clavier | Playwright, axe et essai à la main | TEST-UI-001-31 ; TEST-LAB-001-21, 28 |
| NFR-04 Code modulaire et typé | Types et frontières refusées par ESLint | TEST-OPS-001-58 ; tâches 1.1 à 1.3 |
| NFR-05 Tests automatisés | Les niveaux Règle, Fabrication et Navigateur à chaque PR | TEST-OPS-001-06, 08 |
| NFR-06 Aucun secret exposé | Recherche à la fabrication et avant livraison | TEST-OPS-001-20, 27, 41 |
| NFR-07 Cours hors ligne | Leçon gardée puis rouverte sans réseau | TEST-CORE-001-17, 22 |
| NFR-08 Ajouter sans refonte | Une leçon ajoutée ne touche que `contenu/` | TEST-OPS-001-59 |
| NFR-09 Documentation | Guide du développeur, depuis un clone neuf ; documentation de l'élève : **aucun cas** : les aides dans les pages suffisent au lancement (DEC-063) | TEST-OSS-001-25 à 33 ; tâche 6.3 |
| NFR-10 Navigateurs modernes | Trois moteurs, puis la matrice d'appareils | Tâches 1.5, 1.41 et 6.9 ; TEST-CORE-001-13 pour l'installation |
| NFR-11 Contenu et interface séparés | Texte absent refusé ; langue inventée d'essai | TEST-I18N-001-01 à 09 |
| NFR-12 Navigation et retour pédagogique | Essais avec des débutants | TEST-EDU-002-41, 42 pour le retour ; TEST-EDU-001-03 pour la navigation, **à constater** aussi en 0.5 et 5.9 |

**Indicateurs du cahier §16.** Les volumes (modules, leçons, quiz, exercices) sont refusés à la publication s'ils
manquent : TEST-EDU-001-06. Les deux projets : TEST-PROJ-001-01 à 16. La progression locale : `USER-001-F02` et `F03`.
Le déploiement automatisé : `OPS-001-F02`. L'accessibilité : ci-dessus. La compatibilité mobile « à 100 % » se constate à
la recette, sur les appareils, jamais par les seuls essais automatiques. « Tests automatisés » : chaque fonctionnalité
critique a au moins un cas automatique vert.

## Pas de chiffre de couverture

La mesure retenue (DEC-063) est la [matrice](matrice-de-tracabilite.md) : chaque cas du lancement a une tâche qui le termine, et
chaque règle programmée a un essai juste et un faux. Un pourcentage de lignes exécutées ne dit pas si le résultat est
juste.

## Choix acceptés (DEC-063)

| Choix accepté | Raison | Possibilité écartée |
| --- | --- | --- |
| 1. Aucun objectif de pourcentage de couverture | La matrice dit ce qui est prouvé | Exiger 80 % des lignes |
| 2. Navigateurs pris en charge : les deux dernières versions majeures de Chrome, Edge, Firefox et Safari | Une promesse qu'on peut essayer | La dernière seulement, ou aucune promesse écrite |
| 3. Appareil de référence : téléphone Android d'entrée de gamme ; réseau simulé 1,6 Mbit/s et 150 ms sous Chromium, serveur ralenti ailleurs. Un ordinateur ralenti ne remplace pas le téléphone. **Aucun seuil de durée avant les mesures du bilan 1.44** | Un seuil sans mesure serait inventé | Fixer un seuil maintenant |
| 4. Les trois moteurs à chaque PR | Des défauts de WebKit sont vus tôt ; ceux de l'iPhone, à la recette | Chromium à chaque PR, les trois avant une livraison |
| 5. Tout défaut signalé par axe fait échouer l'essai ; une exception est écrite avec sa raison | Une règle simple, sans tri au cas par cas | Seulement les défauts graves |
| 6. Comptes rendus dans le dépôt, une page par version | Relisibles par tous, sans service en plus | Dans la PR de livraison seulement |
| 7. Durée limite des contrôles avec navigateur : fixée après mesure au bilan 1.44 | Les cinq minutes de DEC-046 valent pour la conception | Garder cinq minutes |
| 8. « Documentation utilisateur » (NFR-09) : les aides dans les pages suffisent au lancement | Aucun guide séparé n'est prévu | Écrire un guide de l'élève et son cas de recette |
| 9. Les trois lecteurs d'écran avant `1.0.0`. **Précise `OSS-001-F04`**, qui en demandait un | Chacun trouve des défauts différents | Un seul |

## Relectures et passation

Cinq lectures en lecture seule le 31 décembre 2026, puis deux contre-relectures. Avis favorables, sans point bloquant
restant ; les dernières corrections sont reprises.

| Profil | Constats et traitement |
| --- | --- |
| `ela-recette` | **Bloquant :** niveaux faux quand ils sont déduits de la seule tâche du plan ; quatre exigences sans cas. Niveaux revus, TEST-OPS-001-56 à 59 ajoutés. |
| `ela-exigences` | 45 lignes de la matrice vérifiées ; deux cas d'import placés avant l'import, exigences dont les cas ne prouvaient pas tout. Corrigé. |
| `ela-securite-plateforme` | `npm audit` aurait bloqué toute PR, faille décrite en public, sauvegardes réelles possibles. Corrigé. |
| `ela-accessibilite` | Couples lecteur d'écran et navigateur, limites d'axe. Ajoutés. |
| `ela-pwa` | Promesses que Playwright ne tient pas sur Firefox et WebKit. Précisé ; à essayer à la tâche 1.5. |

Ces avis ne valent pas validation humaine. Les niveaux sont proposés ; aucun test n'existe encore.

**À arbitrer, signalé à la relecture de DEC-063 :** `OSS-001-F04` classe l'abandon d'un ancien navigateur en version
majeure. Avec « les deux dernières versions majeures », chaque nouvelle version en sort une de la liste. Proposition : ce
glissement normal ne change pas le numéro majeur.

**Fait ensuite :** les corrections du modèle de données (cas de sauvegarde, figures SVG avec TEST-OPS-001-60). La
lecture de l'en-tête des leçons reste à arbitrer, dans les [contenus](../05_DATA_MODEL/contenus.md).

**Suite documentaire :** la [feuille de route](../10_ROADMAP/feuille-de-route.md) (10), puis la préparation au code (11).
