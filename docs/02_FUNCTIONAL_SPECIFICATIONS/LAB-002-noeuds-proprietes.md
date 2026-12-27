# LAB-002-F02 — Lire les nœuds et propriétés d'un Device Tree

**Proposition à relire, non développée · illustration du MVP.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §§5.4 et 7](../Cahier_de_charge.md) ·
[Décisions](../00_PROJECT_AUDIT.md) · [Illustrations proposées](UI-001-illustrations-mouvement.md).

**LAB-002-US02.** En tant que débutant, je veux retrouver dans un extrait DTS le nœud,
son parent et ses propriétés, pour expliquer les valeurs sans confondre nom, adresse et référence.

**Compétence observable.** Nommer le parent, distinguer étiquette, nom et chemin, puis expliquer
qui définit le format de `reg`. Dire ce que la description ne prouve pas sur la carte réelle.
**Public et prérequis.** Parcours Bootloader et Device Tree, niveau 4 ; notions de noyau,
bus et distinction DTS/DTB, rappelées dans la leçon. Les prérequis restent conseillés.
Pas de carte, compte ou outil installé ; rythme libre, sans chronomètre.
**Déclencheur.** Lire le passage d'une leçon publiée contenant l'illustration.
**Données.** Extraits et version du projet de référence, parenté et propriétés expliquées,
textes et figures fixes ; contexte explicite du fichier montré.

**Périmètre.** Lecture documentaire, pas éditeur, parseur de DTS arbitraire, compilateur ou
validateur de schémas. Aucun noyau ni périphérique ne sont exécutés. Aucun champ de code,
fichier importé ou bouton « Valider le DTS » ajouté. Les images et l'interface restent à produire.
Les propositions UI-001 et CORE-001-F03/F04 restent ouvertes.

## Réutiliser la carte du projet, sans changer son évaluation

La référence est la carte inventée du [projet Device Tree](PROJ-001-device-tree.md),
avec Devicetree Specification 0.4 et les références Linux 6.12. Ce n'est pas un nouveau modèle
de carte. Les extraits ci-dessous sont abrégés pour la lecture, pas des fichiers complets
à utiliser pour démarrer une carte.

| Repère du [plan de couverture](EDU-001-couverture-mvp.md) | Apport de l'illustration |
| --- | --- |
| 28 — À quoi sert un Device Tree ? | Description et source DTS distinguées du DTB transmis au noyau. |
| 29 — Lire la syntaxe d'un DTS | Nœuds, propriétés, étiquettes et références ; compléter un nœud ne crée pas un enfant nommé `&uart0`. |
| 30 — Du nœud au pilote | Lecture de `compatible` et de `reg` avec leur contexte ; lien au pilote approfondi dans LAB-002-F03. |
| 31 — Interruptions et GPIO | Méthode de lecture d'une référence et d'un format défini par le binding, sans ajouter les réponses GPIO du projet. |
| 32 — Décrire un composant I²C, activer un port série | Différence entre contrôleur et enfant, valeurs de `status` déclarées, sans compléter le capteur à la place de l'élève. |

**Répartition.** Chaque leçon ne montre que ses repères, pas toute la fiche :

- 28 : l'arbre en liste ;
- 29 : nom, étiquette, chemin, référence, nœud complété, `status` et son absence ;
- 30 : `compatible`, `reg` et cellules ;
- 31 : référence suivie de nombres ;
- 32 : activer avec `status`, contrôleur et enfant, notation des adresses.

`ranges`, les valeurs par défaut des cellules et les *overlays* restent dans « Pour aller plus loin ».

Ces leçons sont planifiées, pas publiées par cette fiche. Leurs exercices gardent les règles
[EDU-002](EDU-002-exercice.md) ; parcourir une illustration n'est pas une évaluation.

## Un extrait de référence, pas un fichier complet

**Titre visible proposé :** « Illustration de cours — extrait de `carte.dtsi` au départ ».
La racine et `soc` contiennent d'autres nœuds dans le projet, et la racine porte aussi
`interrupt-parent`. Les propriétés `interrupts`, `clocks` et `clock-frequency` du contrôleur
ne sont pas reproduites ici.

```dts
/ {
	#address-cells = <1>;
	#size-cells = <1>;

	soc {
		compatible = "simple-bus";
		#address-cells = <1>;
		#size-cells = <1>;
		ranges;

		i2c0: i2c@10020000 {
			compatible = "snps,designware-i2c";
			reg = <0x10020000 0x1000>;
			#address-cells = <1>;
			#size-cells = <0>;
			status = "disabled";
		};
	};
};
```

### Hiérarchie et description complète

Représenter une petite liste imbriquée avec du texte, pas un arbre de fichiers :

- racine `/` ;
  - nœud `soc`, enfant de la racine ;
    - nœud `i2c@10020000`, enfant de `soc`, portant l'étiquette source `i2c0`.

Le chemin complet de ce nœud est `/soc/i2c@10020000`. Il désigne une position dans
l'arbre de description, **pas un fichier Linux ni une adresse de page du site**.
Les propriétés écrites entre les accolades du nœud décrivent ce nœud ; elles ne sont
pas toutes des nœuds enfants. L'ordre d'écriture des nœuds ne donne pas un ordre de démarrage.

| Repère dans le source | Sens à retrouver |
| --- | --- |
| `i2c0:` | Étiquette du source, utilisable pour référencer le nœud. Ce n'est pas son nom complet, son adresse ou un alias Linux. |
| `i2c@10020000` | Nom du nœud : le type de matériel, puis son adresse après `@`. |
| `&i2c0` | Référence à cette étiquette : elle désigne le nœud sans recopier son chemin. |
| `/soc/i2c@10020000` | Chemin par parenté ; déplacer le nœud changerait ce chemin, pas nécessairement son étiquette. |

La parenté est donnée par l'imbrication. Une référence à un autre nœud n'en fait pas son enfant.
Un `#include` ajoute du contenu source avant compilation ; il ne crée pas de nœud nommé
`carte.dtsi` dans l'arbre.

## Lire les propriétés dans leur contexte

Une cellule est un nombre de 32 bits écrit entre `<` et `>`.

| Propriété de l'extrait | Explication complète attendue |
| --- | --- |
| `compatible = "snps,designware-i2c"` | Nom du matériel, écrit ici « fabricant,modèle ». Quelques noms génériques, comme `simple-bus`, n'ont pas de fabricant. Linux s'en sert pour trouver le pilote qui convient. Ce n'est pas le nom d'un fichier pilote. |
| `reg = <0x10020000 0x1000>` du contrôleur | Le parent `soc` déclare une cellule d'adresse et une de taille : ici adresse `0x10020000`, taille `0x1000` octets. |
| `#address-cells = <1>` et `#size-cells = <0>` dans le contrôleur I²C | Définissent le format du `reg` de ses enfants, pas celui de son propre `reg`. Une adresse, aucune cellule de taille ; zéro ne signifie pas que le composant enfant occupe zéro octet. |
| `ranges;` dans `soc` | Sans valeur, cette propriété dit que les adresses sont les mêmes à l'intérieur et à l'extérieur de `soc`. Si `ranges` manque, la spécification considère qu'aucune correspondance n'existe entre les deux. |
| `status = "disabled"` | Le matériel est déclaré désactivé dans cet extrait de départ. Sans cette propriété, il serait déclaré activé. Cela ne prouve ni sa présence ni son fonctionnement. |

Pour décoder un `reg`, partir du **parent du nœud**,
puis du binding du bus concerné, pas du premier `#address-cells` trouvé plus haut.
Ces propriétés ne sont pas héritées des ancêtres. Les exemples retenus les rendent explicites.
Si le parent a été coupé de l'extrait, retrouver le contexte, pas inventer le nombre de cellules.
La spécification prévoit par défaut `#address-cells = <2>` et `#size-cells = <1>` lorsqu'elles
manquent (§2.3.5) ; cela ne transforme pas celles d'un grand-parent en propriétés héritées.

Sous le contrôleur I²C de ce projet, une adresse de périphérique sur le bus n'est pas
l'adresse mémoire des registres du contrôleur. Cette fiche ne fournit pas le nœud du capteur
à ajouter à l'étape 4 du projet.

**Notation des nombres.** Dans les cellules des exemples, `<50>` contient le nombre décimal 50 ;
`<0x50>` contient le nombre 80. Dans les noms des nœuds I²C utilisés par le projet, l'adresse
après `@` est écrite en hexadécimal, sans `0x`. Le format d'une adresse d'unité dépend du bus :
ne pas appliquer une règle de cet exemple à tous les bus.

### Compléter un nœud n'est pas créer un autre arbre

L'exemple de port série est déjà dans les **fichiers de départ** du projet :

| Origine | Lecture à montrer |
| --- | --- |
| `carte.dtsi` | L'étiquette `uart0` désigne un port série placé sous `soc`, avec `status = "disabled"`. |
| `boitier-07.dts` initial | Le bloc `&uart0 { status = "okay"; };` complète ce même nœud. Après assemblage de ces sources, sa propriété vaut `"okay"`. |
| `aliases` du fichier initial | `serial0 = &uart0;` définit une propriété d'alias ; `serial0` n'est pas l'étiquette `uart0`. Dans cette valeur hors tableau de cellules, la référence fournit le chemin du nœud. |

Ne pas dessiner un nœud enfant nommé `&uart0`, deux ports différents pour ces deux déclarations,
ou un fichier `.dtsi` comme parent matériel. Ce bloc de complément ne prouve pas l'application
d'un overlay dynamique sur une carte. Dans un tableau de cellules, une référence comme
`<&gic>` devient au contraire un nombre qui identifie le nœud visé, le *phandle*. Ce contrôleur
d'interruptions vient du `carte.dtsi` complet, pas de l'extrait abrégé. Ne pas confondre tous ces
usages de `&`.

Un état `"okay"` ou l'absence de `status` autorise la disponibilité déclarée selon ce modèle ;
cela ne prouve ni présence physique, ni pilote chargé, ni fonctionnement. D'autres valeurs de
`status` existent ; cette figure ne change pas les valeurs acceptées par les exercices du projet.

## Lecture guidée, sans nouvelle tentative

**Question de lecture.** « Dans le `reg` de `i2c@10020000`, quel nombre est l'adresse, lequel est
la taille ? Quel nœud vous l'indique ? »

**« Comparer avec l'explication »,** partie à ouvrir, utilisable sans script : « Le parent, `soc`,
annonce un nombre pour l'adresse et un pour la taille : `0x10020000`, puis `0x1000`. Les
`#address-cells` et `#size-cells` écrits dans le contrôleur concernent ses enfants. »

Il n'y a ni réponse à enregistrer, ni score, ni bouton « Vérifier » pour cette lecture.

**Représentation proposée.** Extrait, liste de parenté et explications visibles ensemble
dans l'ordre de lecture de la page ; seule la réponse à la question de lecture est à ouvrir.
Tout reste fixe, que les animations soient autorisées ou
réduites ; pas de chronologie artificielle, de panoramique ou de glisser-déposer.
Pas de rôle ARIA `tree` ni de widget de sélection pour cette petite illustration : une liste
imbriquée et des titres suffisent. Les propositions [UI-001-F04](UI-001-illustrations-mouvement.md)
restent le contrat de référence à arbitrer, sans ajouter de bibliothèque.

Les noms, valeurs et relations sont lisibles sans couleur ni image. À 360 px en « Très grande »,
les explications passent à la ligne ; le code peut défiler dans son cadre nommé, au toucher et
au clavier. Tab en sort ; aucune largeur imposée à toute la page. Tester également 768,
1024 et 1440 px, 320 CSS px, zoom et espacements. À 360 px, chaque ligne de tableau devient un
bloc : le repère, puis son explication.

**Lecteur d'écran.** Une phrase avant l'extrait dit ce qu'il contient ; les retraits sont raccourcis
à l'écran. La page conseille : « Avec un lecteur d'écran, activez la lecture de toute la ponctuation
pour les extraits de code. » Sans elle, `i2c0:` et `&i2c0` peuvent se lire de la même façon. La description ne se
limite pas à une liste de mots et ne répète pas intégralement une longue légende dans chaque alternative.

## Garder le contexte du projet et les acquis

- L'illustration de cours reste fondée sur ses extraits de départ, pas sur la production mutable.
  L'étape 1 du projet ne la propose pas en aide : elle montre une partie de ses réponses. Les renvois
  de cette étape aux leçons 29 et 30, déjà acceptés, ne changent pas. Ne pas insérer ces annotations dans les titres ou choix
  que l'étape 1 du projet demande justement d'identifier.
- Depuis une autre étape, l'illustration s'ouvre par un lien vers le passage de la leçon, avec
  « (nouvel onglet) » dans son texte (DEC-026). Le focus va au titre du passage. L'onglet de l'étape
  garde sa saisie et son focus.
- L'étape 1 conserve ses deux fichiers initiaux, même après réussite des étapes 3 et 4.
  « Votre production » reste une autre partie. Ne pas présenter le seul `carte.dtsi` comme
  l'état obtenu après assemblage avec `boitier-07.dts`.
- Aucune consultation, copie manuelle ou relecture ne valide exercice, étape de projet, XP ou
  badge. Elle ne modifie pas « Reprendre » ; l'ouverture d'une leçon garde ses règles propres.
- Taille et préférences s'appliquent selon USER-001-F04 sans perdre le passage ni une réponse
  voisine. Pas de sélection de nœud ou de rang à exporter comme progression.
- Le texte du DTS reste du texte, y compris `<`, `>` et `&`. Aucun fichier apprenant n'est
  interprété comme code actif ou transformé automatiquement en arbre dans ce lot.

## Cas dégradés et publication

| Situation | Résultat attendu |
| --- | --- |
| Image refusée ou absente | Source, parenté et explication complète restent lisibles ; réessai d'illustration proposé selon UI-001-F04, pas rechargement de l'activité. |
| Script d'illustration indisponible | Les listes et le texte restent compréhensibles ; aucune promesse de quiz ou terminal fonctionnant sans script. |
| Progression inaccessible ou préférence non enregistrée | Lecture indépendante ; appliquer USER-001 sans effacer les acquis ou le travail pour réparer un rendu. |
| Hors connexion | Si CORE-001-F03 est retenu, textes et images nécessaires font partie de la leçon ou du projet qui les contient. Un élément manquant n'est pas masqué par une fausse annonce de complétude. |
| Version de figure différente de sa source | Ne pas les assembler silencieusement. Les cycles CORE-001-F03/F04 restent proposés, et la disponibilité se constate dans le contexte courant. |
| Source éditoriale incomplète ou discordante | Nommer l'extrait et le contexte manquant avant publication ; pas d'adresse, parenté ou résultat de compilation inventé pour compléter le dessin. |
| Demande de saisie ou import libre de DTS | Hors périmètre, pas une tentative incorrecte de l'apprenant. Ne pas présenter une comparaison pédagogique comme `dtc` ou `dt-validate`. |

Les images explicatives nécessaires sont livrées par le site, sans chargement automatique
de médias tiers. Sources, versions, modifications et droits restent identifiables.
La présence des explications peut être contrôlée automatiquement ; la justesse de l'arbre,
de la lecture des cellules et des références doit aussi être relue humainement.

## Recette future

`LAB-002` → `LAB-002-F02` → `LAB-002-US02`. Critère WBS : illustrer les notions du MVP sans
éditeur enrichi ni compilation implicite. **Aucun cas n'est implémenté ou exécuté sur le produit ;
aucun `dtc`, validateur de schéma ou essai sur carte n'est exécuté pour ce lot.**
Consigner source, version, contexte initial/production, préférence, largeur et mode d'entrée ;
vérifier séparément chaque configuration, pas conclure pour toute une matrice après un essai.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| LAB-002-T06 : relier source et parenté | TEST-LAB-002-13 | Extrait initial I²C → lire source et liste sans image → racine, `soc`, enfant et propriétés distingués ; étiquette, nom et chemin exacts, aucun fichier `.dtsi` dessiné comme parent ni ordre d'exécution déduit. |
| LAB-002-T07 : lire les valeurs avec leur contexte | TEST-LAB-002-14 | `reg` du contrôleur et déclarations de cellules de son parent puis de lui-même → expliquer → format 1 adresse/1 taille pour le contrôleur ; 1 adresse/0 taille pour ses enfants, sans appliquer son propre format à son `reg`. |
| LAB-002-T07 | TEST-LAB-002-15 | `ranges;`, puis extrait réduit au seul nœud `i2c0` → consulter les explications → adresses identiques distinguées de l'absence de `ranges` ; parent à retrouver, sans héritage inventé ; propriétés de cellules absentes du parent → 2 et 1 par défaut ; `#size-cells = <0>` non interprété comme matériel de taille nulle. |
| LAB-002-T07 | TEST-LAB-002-16 | `<50>`, `<0x50>` et nom d'un nœud I²C du cours → lire → 50 décimal et 80 distingués ; notation après `@` expliquée dans son contexte de bus, pas imposée à tous les nœuds. |
| LAB-002-T06 | TEST-LAB-002-17 | Déclarations initiales `uart0` et `&uart0` → lire leur assemblage expliqué → un seul nœud au même chemin, `status` final `"okay"` ; alias `serial0` différent de l'étiquette ; chemin hors cellules distingué du phandle dans des cellules. |
| LAB-002-T07 | TEST-LAB-002-18 | `compatible`, `status` et données de l'extrait → demander ce qui s'exécute → aucune propriété présentée comme code, nom de fichier pilote ou mesure ; `"okay"` ne prouve pas un périphérique fonctionnel, aucune validation `dtc` annoncée. |
| LAB-002-T08 : préserver le contexte et la progression | TEST-LAB-002-19 | Projet : étape 1 → aucune aide ne propose cette figure. Réussir les étapes 3 et 4, consulter la figure, puis refaire l'étape 1 → figure titrée selon sa source, fichiers initiaux conservés pour l'évaluation, production séparée ; pas de corrigé du capteur injecté ni réponses ajoutées aux titres des choix. Étape 4, lien « (nouvel onglet) » → focus sur le titre du passage ; retour à l'onglet de l'étape → saisie et focus intacts. |
| LAB-002-T08 | TEST-LAB-002-20 | Exercice voisin saisi → lire ou copier manuellement l'extrait, ouvrir/fermer Affichage → réponse et passage conservés ; aucun résultat, projet, XP, badge ou Reprendre modifié par la lecture seule, aucune sélection ajoutée à l'export. |
| LAB-002-T09 : lire sans image ou geste exclusif | TEST-LAB-002-21 | Clavier/lecteur d'écran et toucher, 360 px Très grande, puis 320 CSS px/zoom et autres largeurs → parenté et valeurs comprises sans couleur, listes lisibles, code dans son cadre nommé, Tab libre ; aucun widget d'arbre piégeant les flèches ou le focus. Lecture de la ponctuation activée → `i2c0:`, `&i2c0`, `<50>` et `<0x50>` distingués à l'écoute ; niveau et parent compris pour chaque élément. Animations autorisées → figure toujours fixe. |
| LAB-002-T09 | TEST-LAB-002-22 | Images puis script indisponibles → lire texte/source, réessayer l'image → même sens, contexte et travail conservés, pas de rechargement ni de blocage de la leçon ou de promesse d'évaluation sans script. |
| LAB-002-T10 : contrôler les ressources publiées | TEST-LAB-002-23 | Si CORE-001-F03/F04 retenus, image nécessaire manquante ou source d'une autre version → pas de complétude ni de mélange silencieux, texte disponible conservé, acquis intacts ; pas de transfert supposé entre navigateur et application. |
| LAB-002-T10 | TEST-LAB-002-24 | Image sans description, propriété déplacée sous un mauvais parent ou contexte éditorial coupé → revue de publication → défaut et source nommés avant publication, sans inventer des données ; contrôle de présence distinct de la relecture technique humaine. |
| LAB-002-T10 | TEST-LAB-002-25 | Lecture de l'extrait abrégé puis demande d'y importer un DTS libre → limite explicite, aucun parseur/compilateur ou média actif ; fragment non annoncé comme fichier complet, schéma validé ou carte démarrable. |
| LAB-002-T10 | TEST-LAB-002-26 | Leçons encore planifiées/brouillons → intégrer l'illustration au futur catalogue → pas de route `/soc/...` inventée pour le site ni de lien vers un brouillon ; sources, version et droits conservés, aucun média externe chargé automatiquement. |

## Décisions et choix proposés

**Déjà fixé :** illustrations LAB-002 au lancement (audit §2), sans compilation annoncée (DEC-002), leçons prévues (DEC-006),
prérequis conseillés (DEC-007), exercices séparés de la consultation, contexte des fichiers
initiaux du projet, préférences (DEC-020) et références versionnées (DEC-029).
Les propositions UI et CORE restent ouvertes.

| Choix proposé | Pourquoi | Autre possibilité |
| --- | --- | --- |
| Extraits initiaux de la carte existante, explicitement abrégés | Éviter un second modèle ou une fausse recette matérielle. Limite : un élève qui a lu la leçon y a déjà vu une partie des réponses de l'étape 1, dont l'état de `uart0` et de `i2c0`. La valeur `"okay"` et l'alias de la console, utiles aux étapes 3 et 4, sont déjà visibles dans les fichiers du projet. | Inventer une carte différente ou afficher le corrigé comme exemple par défaut. |
| Petite hiérarchie fixe, source et descriptions visibles | Lecture complète au clavier, sans moteur d'analyse ou widget spécialisé. | Explorateur dynamique de DTS arbitraires. |
| Figure utilisée dans les leçons, jamais proposée comme aide dans l'étape 1 du projet | Elle contient une partie des réponses de cette étape. | La proposer dans toutes les étapes, ou seulement après réussite. |
| Parenté et références expliquées séparément, puis lecture de `reg` selon le parent | Éviter d'assimiler une étiquette, une adresse, un chemin et un phandle. | Donner une règle unique à toutes les propriétés et tous les bus. |

## Revue et passation

Quatre relectures en lecture seule ont croisé les mandats `ela-device-tree` / `ela-exigences`,
`ela-pedagogie` / `ela-labs-visuels` / `ela-projets-guides`,
`ela-accessibilite` / `ela-systeme-visuel` / `ela-espace-personnel`, ainsi que `ela-pwa`,
`ela-recette` et `ela-gouvernance`. Aucun point bloquant relevé.

Deux contre-relectures ont confirmé les précisions apportées : valeurs par défaut des
cellules nommées explicitement, absence de `ranges` ne permettant pas de déduire une identité,
provenance d'une référence placée dans des cellules et focus de l'aide.
La fidélité des valeurs de l'extrait I²C au fichier initial a aussi été contrôlée
documentairement, sans compilation.

**Revue finale du 27 décembre 2026,** sur le texte complet : `ela-device-tree`, `ela-exigences`,
`ela-pedagogie`, `ela-accessibilite`. Aucun point bloquant ; corrections reprises :

- exemples remplacés : l'adresse de `uart0`, l'étiquette de l'horloge et l'adresse du capteur étaient
  des réponses du projet ;
- contenu réparti entre les leçons 28 à 32, cellule et phandle expliqués à leur première apparition ;
- ouverture en nouvel onglet, focus et lecture de la ponctuation précisés.

Contre-relecture par `ela-device-tree` et `ela-exigences` : points levés, derniers textes repris.

Ces avis ne remplacent pas la relecture humaine des illustrations, l'essai avec un débutant ou les
vérifications des fichiers complets.

- **`EDU-002` / `PROJ-001` :** conserver les questions, indices et corrigés dans leur contexte ;
  ne pas enrichir les contrôles évalués avec les réponses données par l'illustration.
- **`UI-001` :** réaliser source, liste et légendes lisibles, puis tester ordre de lecture,
  zoom et cadres de code ; pas de nouvelle préférence ou bibliothèque imposée.
- **`LAB-002-F03` :** approfondir le lien matériel/noyau, le rôle du binding et du pilote,
  sans déduire un périphérique fonctionnel du seul `compatible`.
- **Éditeur libre :** cité dans PROJ-001-F02 sous `LAB-002-F02`, il reste hors de ce lot. Son
  identifiant est à fixer si le besoin est validé.
- **CORE / OPS :** textes et figures de même version, ressources nécessaires complètes,
  sources et licences maintenues ; aucun choix d'architecture tranché par ce dessin.

**Suite :** arbitrer ce contrat et les propositions UI/CORE, puis `LAB-002-F03`,
lien matériel/noyau illustré.

## Sources de conception

Consultation documentaire le 27 décembre 2026. Description et schéma à produire originaux
du projet ; documents externes sous leurs droits. Aucun test matériel ou de compilation exécuté ici.

- [Devicetree Specification 0.4, chapitre 2](https://github.com/devicetree-org/devicetree-specification/blob/v0.4/source/chapter2-devicetree-basics.rst) :
  parenté, noms, chemins, propriétés, `status`, cellules et défauts (§2.3.5), `reg` et `ranges` (§2.3.8).
- [Devicetree Specification 0.4, chapitre 6](https://github.com/devicetree-org/devicetree-specification/blob/v0.4/source/chapter6-source-language.rst) :
  étiquettes et références, phandle dans des cellules et chemin hors cellules.
- [Linux 6.12, modèle d'usage du Device Tree](https://docs.kernel.org/6.12/devicetree/usage-model.html) :
  données décrivant la plateforme et les périphériques, pas du code à exécuter.
- Le projet Device Tree cité en début de document garde ses fichiers initiaux, références
  de bindings et corrigés ; cette illustration ne les remplace pas et n'étend pas leur validation.
