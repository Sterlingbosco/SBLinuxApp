# EDU-002-F01 — Lire une leçon et mettre une explication à l'épreuve

Phase documentaire 2 · **Proposition à relire** · Priorité Must · MVP.
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §5.3](../Cahier_de_charge.md) ·
[Leçon témoin : du capteur à l'écran](exemples/lecture-temperature.md).

**EDU-002-US01.** En tant que débutant qui ouvre une leçon depuis le
[catalogue](EDU-001-catalogue.md), je veux essayer une manipulation et
comprendre ma réponse avant de poursuivre. Le formateur doit pouvoir vérifier
quelle compétence cette manipulation évalue, sans déduire l'objectif du titre.

## Contrat éditorial

Le contrat porte sur le sens des données. Leur écriture, en Markdown pour le cours et en YAML pour le quiz et l'exercice,
est dans [Les contenus](../05_DATA_MODEL/contenus.md) (DEC-061). Le quiz et l'exercice suivent l'état de leur leçon.
Une leçon publiée doit satisfaire les quatre groupes suivants :

| Partie | Contenu exigé | Comment la relire |
| --- | --- | --- |
| Se repérer | ID stable, langue, rattachement au catalogue, titre, niveau, durée indicative, objectifs observables, chacun compréhensible seul et avec un verbe ([USER-002-F03](USER-002-progression-detaillee.md)), et prérequis (ou « aucun »). | Renommer le titre ne change ni l'identité de la leçon ni sa place dans le parcours. Un débutant sait ce qu'il devra être capable de faire. |
| Comprendre | Situation embarquée, explication progressive, exemple concret, illustration avec équivalent textuel et point important. | La version textuelle suffit pour expliquer le mécanisme. Cible et version sont précisées lorsqu'elles influent sur le résultat. |
| Essayer | État initial, consigne, nature de la manipulation (documentaire, simulée ou réelle), production attendue, indice, exercice et quiz avec corrections explicatives. | L'apprenant peut tenter une réponse avant de lire le corrigé. Une sortie illustrative n'est jamais présentée comme une mesure. |
| Conclure | Résumé, sources primaires [identifiées avec leur version](EDU-001-ressources.md) et accès à la suite. | Proposer la prochaine leçon publiée du parcours ; si c'est la dernière, proposer le retour au plan. Aucun lien vers un brouillon. |

**Ordre affiché (DEC-057) :** cours, exercice, quiz, puis résumé, sources et suite. C'est un écart au cahier
§5.3, qui place le résumé avant le quiz. Le résumé ne contient donc aucune notion nouvelle. L'accord sur cet
ordre ne vaut pas accord sur le reste de cette fiche.

## Scénario et limites

1. Depuis un parcours ou un lien direct, le lecteur ouvre une **leçon publiée**. Le titre, les objectifs et les prérequis précèdent la manipulation. Aucun compte ni matériel implicite n'est demandé.
2. Il lit l'exemple, tente l'exercice, puis demande un indice ou consulte la correction. Le corrigé explique le raisonnement, pas seulement « vrai » ou « faux ». Les règles sont dans [EDU-002-F03](EDU-002-exercice.md).
3. Il répond au quiz, reçoit une explication et peut revenir au passage concerné. La consultation du corrigé, un retour en arrière ou un rechargement ne valent pas réussite.
4. Il peut continuer à lire ou retourner au plan. Les règles de notation et les nouvelles tentatives sont décrites dans [EDU-002-F02](EDU-002-quiz.md) ; l'événement de réussite relève de [EDU-002-F05](EDU-002-reussite.md), la sauvegarde de `USER-001` et les récompenses de `GAME-001`. Ce lot ne définit ni seuil de score ni attribution d'XP.

| Situation | Comportement attendu |
| --- | --- |
| Un objectif, une correction ou une partie indispensable manque dans un brouillon | Le contrôle éditorial signale l'ID et l'élément absent. La leçon n'entre pas dans le catalogue publié. |
| Le lien demandé est invalide ou vise un brouillon | Appliquer la règle du catalogue : informer et proposer le plan, sans substituer silencieusement une autre leçon. |
| Lecture hors connexion ou stockage local indisponible | Si la leçon et ses éléments utiles sont en cache, l'explication, l'activité et le corrigé restent lisibles sans ouvrir la référence externe. Sinon, expliquer le besoin de connexion. Si la sauvegarde échoue, ne pas annoncer une reprise enregistrée. |
| Navigation au clavier, à 360 px ou sur grand écran | Même ordre de lecture et mêmes actions : consigne, réponse, indice, correction, suite. Aucun geste de glisser-déposer obligatoire ; le résultat ne dépend ni du survol ni de la couleur. |

## Recette future

Ces cas spécifient le produit à construire. La leçon témoin permet une
relecture documentaire ; elle ne prouve pas qu'une interface ou une PWA existe.
Tous les cas portent sur `EDU-002-F01` / `EDU-002-US01`.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| EDU-002-T01 : vérifier le contrat éditorial | TEST-EDU-002-01 | Une leçon sans correction de quiz → demander sa publication → refus avec l'ID et la partie manquante. |
| EDU-002-T02 : rendre la manipulation lisible | TEST-EDU-002-02 | Un invité au clavier à 360 px → lire l'équivalent du schéma, tenter l'exercice, révéler l'indice puis le corrigé → le chemin de la mesure est compréhensible sans image ni souris. |
| EDU-002-T02 | TEST-EDU-002-03 | Le lecteur s'est trompé d'unité → consulter la correction → trouver le facteur de conversion et un exemple calculé ; aucune réussite automatique. |
| EDU-002-T03 : relier leçon et navigation | TEST-EDU-002-04 | Dernière leçon publiée suivie d'un brouillon → chercher la suite → retour au plan, sans lien vers le brouillon. |
| EDU-002-T04 : préserver la lecture dégradée | TEST-EDU-002-05 | Leçon témoin entièrement en cache, réseau coupé et sauvegarde indisponible → refaire l'activité → corrigé lisible et absence de promesse de sauvegarde. |

**Revue spécialisée du témoin.** `ela-pedagogie` a confirmé l'alignement
objectifs/exercice/quiz et signalé un indice trop proche de la réponse.
L'indice a été remplacé, le vocabulaire simplifié et le retour sur les
réponses incorrectes complété. `ela-pilotes` a confirmé les rôles et la
conversion du LM75. Les deux références 6.12 ont été ouvertes et vérifiées ;
l'unité reste explicitement limitée à cet exemple, car la documentation
hwmon mentionne aussi des canaux exprimés en millivolts.

**Passation.** Après relecture par `ela-pedagogie` et `ela-pilotes`, le témoin
définit le noyau, le distingue du matériel et de l'application dans le schéma,
et relie chaque correction au passage utile avec un retour. Lors de l'essai
avec un débutant, lui faire expliquer « noyau » avec ses propres mots et lui
demander de retrouver son corrigé sans aide. Ces avis ne remplacent ni cet
essai ni la relecture par un référent Linux
avant de produire les autres leçons. Le lot suivant, [EDU-002-F02](EDU-002-quiz.md),
précise ce qui constitue une tentative de quiz et quand elle est réussie.
