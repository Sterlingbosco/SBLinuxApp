# OSS-001-F04 — Publier une version et dire ce qui change

**Règles acceptées, non développées.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §§11 et 13 à 18](../Cahier_de_charge.md) ·
[Issues, PR et revue](OSS-001-issues-pr-revue.md) · [Mise à jour du site](CORE-001-mise-a-jour.md) ·
[Licence et crédits](OSS-001-licence-attribution.md).

**OSS-001-US07.** En tant qu'élève, je veux savoir ce qui a changé sur le site, pour retrouver un cours modifié
et être rassuré sur mes acquis.

**OSS-001-US08.** En tant que mainteneur, je veux une liste courte à suivre avant de publier, pour ne pas
mettre en ligne un site incomplet ou non relu.

**Prérequis.** Aucun pour l'élève. Pour publier : contrôles verts et accès de mainteneur.
**Déclencheur.** Le mainteneur décide de publier ce qui est prêt dans `main`.
**Données.** Numéro de version, commit publié, notes, liste des vérifications.

**Périmètre.** Numéros, notes, vérifications et décision de publier. La fabrication et l'envoi du site
relèvent de `OPS-001-F02` ; l'arrivée de la nouvelle version dans un navigateur, de `CORE-001-F04`.

**Situation actuelle.** Le projet est en conception : aucun site, aucune version, aucune note publiée.

## Un exemple

La version 1.2.0 est en ligne. Depuis, `main` a reçu une nouvelle leçon et la correction d'un quiz.

1. **Le mainteneur décide de publier.** Une nouvelle leçon ajoute quelque chose : la version sera 1.3.0.
2. **Il prépare une PR de livraison,** c'est-à-dire une proposition de modification. Elle ne contient que le
   numéro et les notes. Seule exception : une correction de sécurité préparée en privé
   ([DEC-056](OPS-001-mise-en-ligne.md)).
3. **Il fait les essais et remplit la liste** dans cette PR, à jour avec `main`, puis la fusionne.
4. **Les contrôles repartent sur le résultat de la fusion** et fabriquent le site une seule fois. Tout est
   vert : le mainteneur pose l'étiquette `v1.3.0`, un nom fixe donné à cet état exact du projet.
5. **Il donne son accord,** 24 heures au plus après la vérification des failles. Les fichiers déjà contrôlés
   sont mis en ligne, sans être refabriqués.
6. **Il vérifie le site en ligne,** puis publie les notes sur GitHub.
7. **Un élève lit « Nouveautés » :** « Nouvelle leçon. Une question du quiz 8 était ambiguë. Vos acquis
   sont conservés. »

## Des versions à ne pas confondre

| Version | À quoi elle sert | Qui la voit ? |
| --- | --- | --- |
| Du site, par exemple 1.3.0 | Dire quelle publication est en ligne. | Tout le monde |
| D'un contenu | Reconnaître un quiz ou un exercice modifié ([EDU-002-F05](EDU-002-reussite.md)). | Le site |
| Du format de sauvegarde | Relire et convertir les acquis ([USER-001-F02](USER-001-sauvegarde-locale.md)). | Le site, sauf problème |
| D'un outil enseigné, par exemple Linux 6.12 | Lire la bonne documentation ([EDU-001-F03](EDU-001-ressources.md)). | L'élève |

Une nouvelle version du site ne change pas les trois autres par elle-même.

## Choisir le numéro

Le numéro suit la [gestion sémantique de version](https://semver.org/lang/fr/) : `MAJEUR.MINEUR.CORRECTIF`.
Cette méthode demande de dire **ce qui reste stable**. Ici, c'est ce sur quoi l'élève compte : les adresses
des pages, ses acquis, la possibilité de relire ses fichiers d'export et les navigateurs annoncés.

| Ce qui change | Numéro | Exemple |
| --- | --- | --- |
| Correction : faute, lien, panne, question ambiguë | Correctif | 1.2.0 → 1.2.1 |
| Ajout ou évolution : leçon, projet, fonction, leçon ou fonction retirée, leçon réécrite | Mineur | 1.2.1 → 1.3.0 |
| Changement qui demande une action à l'élève, ou qui arrête quelque chose de promis | Majeur | 1.3.0 → 2.0.0 |

- **Le changement le plus important décide.** Les chiffres placés à sa droite repartent à zéro.
- **Un numéro majeur n'autorise pas à perdre des acquis.** Le site relit toujours les acquis et les exports
  de chaque format publié ([USER-001-F03](USER-001-export-import.md)). Exemple de changement majeur : ne plus
  prendre en charge un ancien navigateur, après l'avoir annoncé. La sortie normale d'une version de navigateur, quand une
  plus récente la pousse hors des deux dernières (DEC-063), n'est pas un changement majeur (DEC-064).
- **Un numéro publié ne bouge plus.** Une erreur se corrige avec un nouveau numéro.
- **Pas de version pour une PR de documentation du projet.** Tant qu'aucun site n'existe, aucun numéro.

### La première version

- **Versions d'essai :** `1.0.0-essai.1`, puis `1.0.0-essai.2`… Elles affichent « Version d'essai » et
  préviennent, avant de commencer, que les acquis de l'essai ne seront pas repris.
- **Un essai n'est pas public par défaut.** Le mainteneur l'ouvre sur ses propres appareils. **Un essai
  accessible au public est une mise en ligne :** mêmes conditions sur le nom, l'adresse, le contact, les
  droits et la lecture des lots, même accord.
- **Un essai n'emploie jamais l'adresse du vrai site, ni une adresse qui partage ses données.** Deux sites
  du même compte sur `github.io` partagent le stockage du navigateur : un essai pourrait abîmer de vrais acquis.
- **Lancement, `1.0.0` :** le MVP du [cahier](../Cahier_de_charge.md), §§14 à 16, **tel que précisé par
  l'[audit](../00_PROJECT_AUDIT.md)** : 32 leçons prévues (DEC-006), un quiz par leçon, au moins 15 exercices
  et 2 projets (DEC-002). Niveaux, défis et révisions viennent après (DEC-017).
- **Dans les phases du cahier §13 :** le lancement réunit les phases 1 à 3, sauf niveaux, défis, historique
  et statistiques détaillées ; le terminal simulé et des illustrations de la phase 4 ; la phase 5. Le reste
  vient après.
- **Passage à `1.0.0` :** liste du lancement remplie et aucun défaut bloquant sur le dernier essai.

La [méthode du projet](../recommandation.md) nomme quatre étapes, MVP, 1.0, 1.5 et 2.0, sans dire ce
qu'elles contiennent. **Écart accepté (DEC-045) :** réunir MVP et 1.0. Dès le lancement, des élèves comptent sur leurs
acquis ; un numéro en `0.` leur dirait que tout peut changer. On y perd une période publique de mise au
point : les essais doivent la remplacer. 1.5 et 2.0 ne sont plus des numéros réservés : ces étapes gardent un
nom, par exemple « laboratoires », et reçoivent le numéro que leurs changements demandent.

## Écrire les notes

Un seul texte, le fichier `CHANGELOG.md`, sert partout : page « Nouveautés » du site et version publiée sur
GitHub. Il est écrit pour l'élève, avec des mots simples.

> ### 1.3.0 — 14 mars 2027 *(exemple inventé)*
>
> **Nouveau.** Leçon « Lire les messages du noyau ».
>
> **Corrigé.** Quiz de la leçon 8 : la question 3 pouvait se comprendre de deux façons.
>
> **Vos acquis.** Rien à faire. Les quiz déjà réussis le restent.

| Rubrique | Quand l'écrire |
| --- | --- |
| Nouveau, Modifié, Corrigé, Retiré | Si la version en contient. Pas de rubrique vide. |
| Vos acquis | Toujours : ce qui est conservé et s'il y a quelque chose à faire. |
| Sécurité | Si une faille est corrigée. PR et fichier sont publics avant la mise en ligne : écrire d'abord seulement « correction de sécurité ». Limite : la correction elle-même est visible dans la PR. Les détails utiles viennent après, dans l'avis de sécurité. |
| Crédits et licences | Élément retiré ou licence changée ([F01](OSS-001-licence-attribution.md)). |
| Limites connues | Ce qui ne marche pas encore et peut gêner. |
| Merci à | Personnes qui ont contribué, sous leur nom public et si elles le veulent. Jamais un assistant (DEC-005). |

- **Une ligne dit l'effet, pas le travail.** « Le glossaire s'ouvre hors ligne » plutôt que « refonte du
  cache ».
- **Une réponse de quiz corrigée est dite clairement,** avec la leçon, sans donner la réponse.
- **Pas de texte produit automatiquement par GitHub tel quel :** il liste des titres de PR et des comptes, pas
  l'effet pour l'élève.

### Où les lire

- **Dans le site :** en bas de chaque page, « Nouveautés · version 1.3.0 ». La page montre d'abord sa propre
  version, puis les précédentes. Elle est disponible hors ligne comme les pages communes.
- **Depuis une leçon ou une étape,** le lien dit « Nouveautés · version 1.3.0 (nouvel onglet) » : l'essai en
  cours n'est pas perdu et « Reprendre » ne change pas.
- **Le numéro est celui de la page affichée.** Avant une mise à jour, une leçon non gardée peut s'ouvrir en
  1.3.0 alors que l'accueil gardé est encore en 1.2.0. Deux onglets peuvent aussi montrer deux numéros.
  Ouverte depuis une page plus récente, « Nouveautés » s'affiche, avec du réseau, dans la version publiée ;
  sans réseau, dans la version gardée.
- **Rien ne s'affiche tout seul.** Le message de mise à jour de [CORE-001-F04](CORE-001-mise-a-jour.md) ne
  change pas.
- **Limite :** depuis une page de l'ancienne version, le site montre les anciennes notes. Avec du réseau,
  celles de la nouvelle se lisent aussi sur GitHub.

## Publier

### Vérifier avant

La PR de livraison contient cette liste ; pour une correction de sécurité préparée en privé, elle est dans
l'avis de sécurité (DEC-056). Le mainteneur la contrôle avant son accord : GitHub ne bloque pas
une case vide.

**Toujours, même pour une faute corrigée :**

1. **Contrôles et tests prévus** verts.
2. **Acquis :** une progression et un export de chaque format publié, et de la version précédente, s'ouvrent
   directement dans la nouvelle. Un élève peut sauter plusieurs versions.
3. **Mise à jour :** un navigateur qui gardait la version précédente passe à la nouvelle.
4. **Adresses :** aucune adresse publiée ne disparaît sans explication ou remplacement.
5. **Droits et sécurité :** crédits complets, aucun élément contesté, aucun secret, aucune faille grave
   connue sans réponse.
6. **Lots sans lecture humaine :** le mainteneur a lu ceux que la version met en ligne (DEC-043). Les PR
   concernées portent « Aucune relecture humaine avant fusion » ; leur liste est dans la PR de livraison.
7. **Numéro et notes** justes, relus par le mainteneur.

Une ligne sans objet, comme la mise à jour pour la toute première version, est marquée ainsi avec sa raison.

**Selon le changement :** cours ajouté ou modifié, relu par une personne qui connaît le sujet, sauf « forme
seulement » ou
« retrait seulement » accepté par le mainteneur ([DEC-047](OPS-001-contenu-dependances.md)) ; partie modifiée
essayée sur téléphone, au clavier et hors ligne. Le mainteneur peut accepter un manque
**sur les essais de cette partie seulement**, avec sa raison écrite dans la PR et, si l'élève peut en être
gêné, dans « Limites connues ». **Jamais sur une relecture exigée** (DEC-043, DEC-047).

**Avant toute version accessible au public, essai compris :** décision sur le nom notée après contact avec
la Linux Foundation (réponse, sous-licence, nouveau nom ou risque accepté, DEC-042) ; adresse choisie et, pour
un domaine propre, [réglages de sécurité](CORE-001-adresses.md) faits ; contact du projet ouvert.

**Pour le lancement, en plus :**

- minima du cahier §16 comptés sur les contenus réels, avec au moins un module validable dans chacun des
  quatre parcours ; recette du §15 passée hors points reportés ;
- toutes les leçons, définitions et projets relus par une personne qui connaît Linux ; définitions
  sourcées ; les quatorze ressources
  ouvertes par une personne, le fichier du projet 2 contrôlé avec `dt-validate` ;
- parcours complet sur téléphone, au clavier, avec les trois lecteurs d'écran (NVDA, VoiceOver,
  TalkBack ; DEC-063) et hors ligne ;
  contrastes et niveau AA des règles d'accessibilité WCAG 2.2 vérifiés ;
- essai hors ligne réussi sur un iPhone, et répétition complète de la mise en ligne dans un dépôt d'essai
  public et neutre (DEC-056) ;
- une leçon essayée par une personne débutante ; notes comprises par une personne qui n'a pas suivi le travail.

### Décider et mettre en ligne

- **Fusionner n'est pas publier.** Une PR fusionnée dans `main` attend la prochaine version. **Écart avec le
  cahier §11.2,** qui demande un déploiement automatique : la fabrication et l'envoi le sont, mais **le
  mainteneur donne le départ**.
- **Accord à chaque version.** L'accord permanent ne couvre ni la PR de livraison, ni l'étiquette, ni la mise
  en ligne. Après l'étiquette, le mainteneur approuve l'envoi sous 24 heures (DEC-056). Un assistant ne donne
  jamais cet accord. GitHub ne le distingue pas du compte du mainteneur :
  c'est une règle à suivre, pas un blocage technique.
- **Ce qui est essayé est ce qui est publié.** Rien d'autre n'est fusionné entre les essais et la fusion de la
  PR de livraison. Après la fusion, on vérifie que le contenu du projet est identique à celui de la PR
  essayée ; sinon, les essais sont refaits. Les fichiers fabriqués ne diffèrent que par le commit indiqué et,
  s'il a changé, par le chemin du site. Ce même état est contrôlé, étiqueté et mis en ligne.
- **Après l'envoi, attendre environ dix minutes,** puis vérifier le site réel dans un navigateur neuf et dans
  un navigateur qui avait l'ancienne version : accueil, une leçon par son adresse, numéro, hors ligne, acquis.
- **Les notes du site arrivent avec lui.** Celles de GitHub restent en brouillon jusqu'à cette vérification.
- **Pas de date imposée.** Publier quand quelque chose d'utile est prêt. Une correction de sécurité, un
  élément contesté ou une erreur qui trompe les élèves n'attend pas les autres changements. Même urgente,
  elle n'arrive chez l'élève que lorsqu'il ouvre la nouvelle version (DEC-033).

### Si la version en ligne pose un problème

**Par défaut, on publie une réparation.** Des navigateurs peuvent déjà avoir converti leurs acquis : l'ancien
site pourrait ne plus les lire. Y revenir n'est possible que si le mainteneur a vérifié qu'il lit tous les
formats déjà écrits, comme le prévoit CORE-001-F04, et sous un **nouveau numéro plus grand** (DEC-056).

- **Numéro :** correctif si l'on répare, 1.3.1 ; mineur si l'on retire un ajout, 1.4.0.
- **Acquis :** la réparation lit ceux écrits par 1.3.0 et ceux restés dans un format plus ancien. Le numéro
  de format ne diminue jamais, sinon les acquis sembleraient venir d'une version plus récente.
- **Si 1.3.0 ne démarre plus chez l'élève :** « Réessayer l'ouverture », avec du réseau, ouvre la réparation
  publiée si le site peut encore répondre. Ni les acquis ni les cours gardés ne sont effacés ; ces cours sont
  préparés ensuite dans la version réparée. **Ce point complète CORE-001-F04.**
- **Contenu :** seulement la réparation, pour aller vite. La liste « Toujours » et l'accord restent
  obligatoires. Les notes disent ce qui s'est passé.
- **Si `main` contient déjà d'autres changements,** ils partent avec la réparation, après leurs propres
  vérifications, et le numéro en tient compte. S'ils ne sont pas prêts, une PR les retire d'abord de `main`.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Contrôle ou essai en échec avant la mise en ligne | Pas de publication. Corriger par une PR, puis refaire les vérifications. Si l'étiquette est déjà posée, prendre le numéro suivant. |
| Mise en ligne interrompue | Regarder d'abord quelle version est en ligne. Si c'est l'ancienne, renvoyer les mêmes fichiers contrôlés. S'ils ne sont plus gardés, les refabriquer depuis l'étiquette, refaire les contrôles et les essais, puis redonner l'accord. Notes GitHub toujours en brouillon. |
| Étiquette posée, mais version jamais mise en ligne | Ne pas la déplacer. Passer au numéro suivant ; les notes disent que l'autre n'a pas été publiée. |
| Erreur dans une note déjà publiée | Corriger sur GitHub et le signaler. Dans le site, la correction arrive avec la version suivante. Numéro et étiquette inchangés. |
| Leçon retirée | « Retiré », avec la raison et le remplacement s'il existe. « Vos acquis » dit que la réussite est gardée. |
| Changement majeur prévu | Annoncé dans les notes d'une version précédente, avec ce que l'élève doit faire, comme créer un export. Le site ne suppose jamais que l'annonce a été lue. |
| Mainteneur absent | Rien n'est publié à sa place. Le site en ligne continue de fonctionner. **Limite connue :** une faille ou un élément contesté attend son retour tant qu'aucune personne de secours n'est désignée. |
| Petit écran, clavier, lecteur d'écran | Notes en texte, titres par version puis par rubrique, aucun sens donné seulement par une couleur ou une icône. |

## Traçabilité et recette future

`OSS-001` → `OSS-001-F04` → `OSS-001-US07` (T15) et `OSS-001-US08` (T14, T16, T17). Critères du cahier
§11.1 : versionnement sémantique et livraisons documentées. **Aucun de ces essais n'est encore exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| OSS-001-T14 : choisir le numéro | TEST-OSS-001-34 | Version 1.2.1 en ligne → livrer une faute corrigée, puis une leçon, puis la fin annoncée d'un ancien navigateur → 1.2.2, 1.3.0, 2.0.0. Leçon et faute ensemble → 1.3.0 seulement. Retrait d'une fonction → numéro mineur. Sortie normale d'un navigateur hors des deux dernières versions → pas de numéro majeur. |
| OSS-001-T14 | TEST-OSS-001-35 | Essai ouvert, utilisé et gardé hors ligne → « Version d'essai » et avertissement visibles. Puis ouvrir 1.0.0 dans le même navigateur → première visite normale, aucun message d'acquis illisibles, données de l'essai intactes. |
| OSS-001-T15 : dire ce qui change | TEST-OSS-001-36 | Personne qui n'a pas suivi le projet, version avec une leçon ajoutée, un quiz corrigé et une leçon retirée → lire « Nouveautés » → elle dit ce qui change pour elle et ce que deviennent ses acquis. |
| OSS-001-T15 | TEST-OSS-001-37 | Accueil gardé en 1.2.0, version 1.3.0 publiée → sans réseau : « version 1.2.0 », notes lisibles. Avec réseau, leçon non gardée : « version 1.3.0 » et notes de 1.3.0 ; accueil inchangé. 1.3.0 activée dans un second onglet : le premier garde 1.2.0, sans rechargement. |
| OSS-001-T15 | TEST-OSS-001-38 | 360 px, clavier et lecteur d'écran → parcourir trois versions → titres dans l'ordre, rien d'annoncé sans demande. Même lien depuis un exercice commencé → nouvel onglet annoncé, exercice et « Reprendre » inchangés. |
| OSS-001-T15 | TEST-OSS-001-39 | Version avec faille corrigée, élément retiré et contributeurs → comparer notes et PR → rubriques justes ; aucun détail de la faille avant la mise en ligne ; aucun assistant, aucune personne citée contre son gré, aucune réponse de quiz. Note corrigée ensuite → GitHub à jour, étiquette inchangée. |
| OSS-001-T16 : vérifier et mettre en ligne | TEST-OSS-001-40 | Ligne « Toujours » vide, essai en échec, puis tout rempli sans accord du mainteneur → aucune mise en ligne. Avec son accord → une seule. Seul l'accord permanent existe → PR de livraison non fusionnée. Cours modifié, ni relu ni couvert par une exception de DEC-047 → aucune mise en ligne. |
| OSS-001-T16 | TEST-OSS-001-41 | Version mise en ligne → comparer contenu du projet essayé, commit de fusion, étiquette, commit indiqué par le site et notes → même contenu, même commit, même numéro. PR fusionnée ensuite → site inchangé. |
| OSS-001-T16 | TEST-OSS-001-42 | Réglage accepté et appliqué, étiquette publiée → essayer de la déplacer, de la supprimer ou de réutiliser son numéro → refus. Étiquette jamais mise en ligne → numéro suivant, notes explicites. |
| OSS-001-T17 : réparer une version | TEST-OSS-001-43 | Acquis convertis par 1.3.0 fautive, puis acquis restés au format de 1.2.0 → ouvrir 1.3.1 → lus dans les deux cas, réussites identiques, points identiques à barème égal. 1.3.0 qui ne démarre plus mais dont l'écran d'échec répond → « Réessayer l'ouverture » avec réseau → 1.3.1, sans effacement. |
| OSS-001-T16 | TEST-OSS-001-44 | Mise en ligne interrompue → ancienne version servie, notes GitHub en brouillon ; un navigateur qui préparait la nouvelle garde l'ancienne utilisable et ne l'annonce pas « prête ». Reprise → version complète, puis notes. |
| OSS-001-T16 | TEST-OSS-001-45 | Une condition publique manquante, par exemple aucune décision sur le nom → ni essai public ni 1.0.0. Une condition de lancement manquante → pas de 1.0.0. |
| OSS-001-T16 | TEST-OSS-001-46 | Navigateur resté en 1.0.0, version 1.4.0 en ligne → ouvrir 1.4.0 et importer un export de chaque format publié → acquis conservés sans passer par les versions intermédiaires. |

## Décisions

**Déjà fixé :** versionnement sémantique et livraisons documentées (cahier §11.1) ; acquis gardés (DEC-015,
DEC-018) et anciens exports lisibles (USER-001-F03) ; adresses durables (DEC-030) ; mise à jour choisie par
l'élève (DEC-033) ; nom réglé avant la mise en ligne (DEC-042) ; retraits et licences signalés dans les notes
(passation d'OSS-001-F01) ; accord permanent sans mise en ligne (DEC-043).

**Hypothèses :** un seul site en ligne ; publications peu fréquentes, décidées par une seule personne.

**Accepté ensuite (DEC-045) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Numéro fondé sur ce que l'élève constate : adresses, acquis, exports | Le site n'a pas d'interface pour programmeurs ; c'est la vraie promesse. | Numéro par date, comme 2027.03. |
| Lancement du MVP en `1.0.0` ; 1.5 et 2.0 ne sont plus des numéros réservés, **écart avec les étapes de la méthode, reprises par l'audit** | Dès le lancement, des acquis doivent durer. | MVP en `0.x`, puis 1.0 plus tard. |
| Versions d'essai non publiques par défaut, jamais à une adresse qui partage les données du vrai site | Vrais acquis protégés, règles de mise en ligne respectées. | Essai public ouvert à tous avant le lancement. |
| Départ de la mise en ligne donné par le mainteneur pour chaque version, comme la fusion de la PR de livraison et l'étiquette, **écart avec le cahier §11.2 et précision de DEC-043** | Une fusion sans lecture humaine n'arrive jamais seule devant les élèves. | Mise en ligne automatique après chaque fusion. |
| Liste en quatre parties : toujours, selon le changement, version publique, lancement | Tenable par une personne seule ; une faute se corrige vite. | Liste complète à chaque version. |
| Un seul fichier de notes, écrit pour l'élève | Pas deux textes qui se contredisent. | Notes automatiques de GitHub. |
| Page « Nouveautés » et numéro en bas de chaque page, **ce qui complète DEC-030, DEC-032 et DEC-034** | L'élève trouve l'information sans être interrompu. | Notes sur GitHub seulement, ou fenêtre après la mise à jour. |
| Réparer par une nouvelle version, et « Réessayer l'ouverture » qui ouvre la réparation publiée, **ce qui complète DEC-033** | Ne pas rendre des acquis illisibles ni laisser un élève bloqué. | Retour habituel à l'ancienne version. |
| Étiquettes `v…` protégées contre un déplacement ou une suppression (réglage GitHub), avant la première version | Évite un accident ; un administrateur peut toujours changer le réglage. | Règle écrite seulement. |

## Revue spécialisée

**Consultés :** `ela-gouvernance`, `ela-exigences`, `ela-ci-pages`, `ela-pwa` et `ela-pilotage`.

| Constat | Traitement |
| --- | --- |
| **Bloquant :** ne plus lire un vieil export contredisait USER-001-F03 | Exemple retiré ; tous les formats publiés restent lisibles (TEST-46). |
| **Bloquant :** la fusion crée un nouveau commit, différent de celui essayé | Contrôles refaits après la fusion, contenu comparé, étiquette ensuite. |
| **Bloquant :** un essai public échappait aux règles de mise en ligne | Essai non public par défaut ; mêmes conditions sinon (TEST-45). |
| Retour à l'ancienne version interdit, alors que CORE-001-F04 le permet sous condition | Condition reprise. |
| Liste trop lourde pour une personne et floue pour un correctif | Liste en quatre parties ; manque accepté seulement pour les essais liés au changement. |
| Numéro de page, onglets, essai en cours, élève absent longtemps | Règles et tests 37, 38 et 46. |
| MVP cité sans les reports acceptés | DEC-002, DEC-006 et DEC-017 ajoutées. |
| Faille révélée avant sa correction par la PR publique | Mention courte jusqu'à la mise en ligne ; préparation en privé transmise à OPS-001. |
| **Contre-relecture :** aucun point bloquant restant ; cours non relu, comparaison après fusion, notes d'une page plus récente et réparation quand `main` a avancé | Règles et tests 37, 40 et 41 précisés. |

## Passation

- **`OPS-001-F02` :** fabrication unique sur le commit de fusion, étiquette posée ensuite par le mainteneur
  sur un commit de `main` ; accord avant l'envoi, compatible avec un mainteneur seul ; droits de publication
  limités à l'envoi ; durée de garde des fichiers ; une seule mise en ligne à la fois ; commit indiqué par le
  site ; vérification en ligne. L'essai hors ligne sur un vrai téléphone demande une adresse `https` : dire
  comment l'obtenir sans rendre l'essai public. Personne de secours. Étudier aussi : une branche de
  réparation partant de la dernière étiquette, la préparation privée d'une correction de sécurité, et
  l'environnement GitHub qui n'accepterait par défaut que la branche principale (à vérifier).
- **`OPS-001-F03` :** contrôles d'adresses, d'identifiants, de licences, de secrets et de bibliothèques ;
  accord entre numéro, étiquette et `CHANGELOG.md`.
- **`CORE-001-F01`, `F03`, `F04` :** adresse de « Nouveautés » ; page gardée avec le catalogue, dans la même
  version ; « Réessayer l'ouverture » et réparation publiée.
- **`UI-001` :** bas de page commun avec « Crédits et licences » et « Installer le site » ; nouvel onglet
  depuis une leçon ou une étape, aussi pour « Crédits et licences ».
- **Reports faits (DEC-045) :** limites de l'accord permanent dans `OSS-001-F02`, réparation dans
  `CORE-001-F04`.
- **`USER-001` :** jeu d'acquis et d'exports de chaque format publié, gardé pour les essais.
- **Phase documentaire 10 :** contenu et noms des étapes après le lancement.
- **Mainteneur :** domaine, Linux Foundation, contact du projet, relectures humaines, à faire au fil de l'eau
  pour ne pas tout bloquer à la fin.

**Suite :** `OPS-001-F01`, contrôles des PR. La [mise en ligne](OPS-001-mise-en-ligne.md) (`OPS-001-F02`,
DEC-056) complète cette fiche : accord sous 24 heures, création des étiquettes réservée au mainteneur, essais
sans site public. Ses commandes attendent le premier code.

## Sources

Consultées le 27 décembre 2026.

- [Gestion sémantique de version 2.0.0](https://semver.org/lang/fr/) : rôle des trois nombres, versions
  d'essai, numéro publié qui ne change plus.
- [Tenir un journal des modifications](https://keepachangelog.com/fr/1.1.0/) : notes écrites pour des
  personnes, rubriques.
- GitHub, [versions publiées](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) :
  une version s'appuie sur une étiquette Git.
- GitHub, [notes automatiques](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes) :
  liste des PR et des contributeurs.
- GitHub, [environnements](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) :
  accord demandé avant un déploiement.
