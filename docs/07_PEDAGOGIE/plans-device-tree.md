# EDU-002-F01 — Plans du module Device Tree

Phase documentaire 7 · **Plans proposés, pas cinq cours prêts à publier**.
[Référentiel](referentiel-mvp.md) · [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Couverture DEC-006](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-couverture-mvp.md) ·
[Illustration des nœuds](../02_FUNCTIONAL_SPECIFICATIONS/LAB-002-noeuds-proprietes.md) ·
[Projet Device Tree](../02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-device-tree.md) ·
[Format des contenus](../05_DATA_MODEL/contenus.md)

**À qui sert ce document ?** À l'auteur des leçons 28 à 32. Il dit quoi expliquer, quoi faire faire et quelles
erreurs prévoir. **Acteur final :** un débutant qui sait ce que sont un noyau, un pilote et le chargement d'un
fichier en RAM. **But du module.** Lire une description de matériel, la compléter à partir d'une fiche, et dire d'où
vient chaque valeur. Le site ne compile rien et n'essaie rien sur une carte. **Déclencheur.** Préparer les cinq
leçons, sous `EDU-002-F01` / `EDU-002-US01`.

Les repères 28 à 32 et O1/O2 sont locaux à ce plan. Les questions de quiz sont des intentions : avant publication,
rédiger chaque énoncé, ses choix et une phrase par mauvais choix, puis les faire relire. Une question qui demande une
valeur ou une association a aussi au moins une erreur prévue (DEC-012) ; elle est notée « Erreur » dans les tableaux.
**Avant d'écrire ces cours :** faire essayer la leçon témoin par un débutant et la faire relire par une personne qui
connaît Linux.

## Cadre commun

| Repère | Type accepté | Chapitres du programme | Durée proposée |
| --- | --- | --- | --- |
| 28 | Exercice | N4.1, N4.2, N4.5, N4.6 | 20 min |
| 29 | Exercice | N4.3, N4.4, N4.8 | 25 min |
| 30 | Exercice | N4.9, N4.10, N4.23 | 25 min |
| 31 | Exercice | N4.12, N4.15 | 25 min |
| 32 | Exercice | N4.17, N4.19 | 25 min |

Total proposé : **120 minutes**, dans la fourchette 100–125 du référentiel. Aucune durée n'est mesurée.

- **Ordre affiché :** cours, exercice, quiz, résumé, sources, suite (DEC-057).
- **Quiz :** trois questions, qui couvrent O1 et O2. Les trois réponses doivent être justes.
- **Prérequis :** conseillés, jamais bloquants. Chaque leçon rappelle ce qui lui manque.
- **Deux cartes, deux rôles.** Le cours et ses illustrations montrent la carte du projet, comme le prévoit
  `LAB-002-F02`. Les exercices et les quiz emploient une **autre** carte inventée, une station météo de toit. Ils ne
  reprennent ni les adresses, ni les lignes, ni le câblage du projet. Certains mots, comme `okay`, sont communs aux
  deux.
- **Un extrait, une carte.** Chaque extrait porte le nom de sa carte dans son titre : « Carte du boîtier » ou
  « Station météo ». Un même extrait ne mélange jamais les deux. Un exemple d'une seule ligne peut n'appartenir à
  aucune carte ; il porte alors le titre « Exemple isolé ». La situation de départ peut parler de la station, sans
  montrer une réponse de l'exercice.
- **Chaque leçon ne montre que ses repères,** selon la répartition de `LAB-002-F02`. `ranges`, les valeurs par
  défaut des cellules, la recherche d'un `interrupt-parent` absent et les *overlays* restent dans « Pour aller plus
  loin ».
- **Lire du code à l'écoute :** une phrase avant chaque extrait dit ce qu'il contient, et la page conseille d'activer la
  lecture de toute la ponctuation.
- **Associations :** les choix ne s'affichent pas dans l'ordre des réponses.
- **Accès :** listes et boutons nommés, sans glisser-déposer ; extraits longs dans un cadre qui défile ; page lisible à
  360 px, avec un texte agrandi et au clavier.
- Panne, corrigé, rechargement et sauvegarde refusée suivent `EDU-002`. Une panne n'est jamais une mauvaise réponse.

**La station météo de toit.** Elle a un pluviomètre, une horloge et un modem. Phrase à afficher avant chaque
extrait : « Extrait inventé et raccourci. Il ne suffit pas à démarrer une carte. » Phrase à afficher avant chaque
exercice : « Autre carte : la station météo. Les noms et les adresses changent, la méthode reste la même. »

## 28 — À quoi sert un Device Tree ?

**O1.** Dire à quoi sert un Device Tree, et quel est le rôle du DTS, du DTB et du noyau.
**O2.** Choisir le fichier à modifier quand le matériel change.
**Conseillé avant :** leçons 22 et 24. Rappeler noyau, pilote et bootloader.

**Déroulé à préparer.**
1. Situation : la même image du noyau démarre deux cartes. Sur l'une, le port série est à une adresse ; sur l'autre,
   ailleurs. Comment le noyau le sait-il ? Expliquer **port série** : une liaison simple, souvent employée pour lire
   les messages d'une carte.
2. Expliquer le problème : beaucoup de circuits d'une carte ne savent pas se présenter. Il faut les décrire. Un appareil
   USB, lui, se présente quand on le branche.
3. Définir **Device Tree** : une description du matériel, rangée en arbre. Ce n'est ni un programme, ni un pilote.
4. Définir **DTS** : le texte que l'on écrit et relit. Définir **DTB** : le même contenu, transformé en données
   compactes. Un premier outil, le **préprocesseur**, remplace les raccourcis du texte par leur contenu. Puis
   l'outil `dtc` produit le DTB. L'ensemble est appelé ici **compiler**.
5. Rappeler la leçon 24 : le bootloader place le DTB en RAM, puis le noyau le **lit**. Le DTB ne s'exécute pas.
6. Dire la limite : une description juste ne prouve pas que le matériel est présent, ni qu'il fonctionne.
7. Illustration : l'arbre en liste de `LAB-002-F02`, avec sa description.

**Exercice.** « Dossier inventé de la station. » Il contient `station-toit.dts`, `station-toit.dtb` et l'image du
noyau. Il précise : « L'outil `dtc` est installé sur l'ordinateur de l'auteur. » Consigne : « Associez les quatre
éléments à leur rôle, puis choisissez le fichier à modifier. » Deux critères :

| Question | Réponse | Erreur prévue |
| --- | --- | --- |
| Associez chaque élément à son rôle. Choix : programme qui lit la description et la confie aux pilotes ; texte que l'on écrit et relit ; outil qui transforme le texte ; données lues au démarrage. | `station-toit.dts` : texte. `station-toit.dtb` : données. Noyau : programme. `dtc` : outil | DTS et DTB inversés : nombre de paires à revoir, puis « Demandez-vous qui lit chaque élément : une personne, un outil ou le noyau ? » |
| On soude une horloge sur la station. Quel fichier faut-il modifier en premier ? | `station-toit.dts` | `station-toit.dtb` : « Ce fichier est un résultat. À partir de quoi est-il fabriqué ? » L'image du noyau : « Le pilote existe déjà dans ce noyau. Que manque-t-il ? » |

Le document dit aussi : « Ce noyau contient déjà le pilote de l'horloge. »
**Indice :** « Suivez le chemin de l'information : une personne écrit, un outil transforme, le noyau lit. »
**Corrigé :** modifier le DTS, le compiler avec `dtc`, remplacer le DTB, puis redémarrer la carte.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| On fabrique une deuxième station, exactement identique. Faut-il écrire un nouveau DTS ? | O2 | Non : le matériel est le même, donc le même DTB convient |
| Le DTS a été corrigé et la station a redémarré, mais elle se comporte comme avant. Le DTB n'a pas été refabriqué. Pourquoi rien n'a-t-il changé ? | O1 | Le noyau lit le DTB, pas le DTS |
| Le Device Tree décrit une horloge, mais aucun pilote ne la connaît. Que se passe-t-il ? | O1 | L'horloge est décrite, mais le noyau ne sait pas s'en servir : une description n'est pas un pilote |

**Résumé/suite.** Un texte à écrire, des données à lire, un noyau qui s'en sert ; 29 si publiée.

## 29 — Lire la syntaxe d'un DTS

**O1.** Reconnaître un nœud, une étiquette, une propriété, une valeur et une référence.
**O2.** Dire ce que devient un nœud complété dans un autre fichier.
**Conseillé avant :** leçon 28.

**Déroulé à préparer.**
1. Situation : un collègue envoie un extrait plein d'accolades, de deux-points et de `&`. Par où commencer ?
2. Définir **nœud** : un élément de l'arbre, avec un nom et des accolades. Le nom peut finir par `@` et une adresse,
   comme `i2c@10020000`. Un nœud placé dans un autre est son **enfant**.
3. Définir **propriété** : une information sur ce nœud, avec un nom et souvent une valeur. Une valeur est souvent un
   texte entre guillemets, ou des nombres entre `<` et `>`. Certaines propriétés n'ont pas de valeur : leur présence
   suffit.
4. Définir **étiquette**, le mot placé avant les deux-points, et **référence**, `&` suivi de l'étiquette. Une référence
   désigne un nœud ; elle n'en fait pas un enfant. Le texte entre `/*` et `*/` est un commentaire.
5. Montrer deux fichiers : le `.dtsi` décrit la carte, le `.dts` décrit ce produit et inclut le premier. `#include`
   ajoute ici le contenu d'un autre fichier. `&uart0 { … };` **complète** le nœud déjà décrit. La dernière valeur
   lue remplace la précédente.
6. Lire `status` : `"okay"` ou aucune ligne `status`, activé ; `"disabled"`, désactivé.
7. Illustration : l'extrait et ses repères, selon `LAB-002-F02`.

**Exercice.** « Deux extraits de la station. Le second fichier inclut le premier. »

```dts
/* station.dtsi */
spi0: spi@40013000 {
	compatible = "exemple,station-spi";
	cs-gpios = <&gpioa 4 GPIO_ACTIVE_LOW>;
	status = "disabled";
};

/* station-toit.dts */
&spi0 {
	status = "okay";
};
```

Consigne : « Reconnaissez les parties de ces extraits, puis dites ce que donne leur réunion. » Deux critères :

| Question | Réponse | Erreur prévue |
| --- | --- | --- |
| Associez `spi0`, `spi@40013000`, `cs-gpios`, `&gpioa` et `"okay"` à leur nature. Choix : valeur, nom de nœud, référence à un autre nœud, étiquette, nom de propriété. | `spi0` : étiquette. `spi@40013000` : nom de nœud. `cs-gpios` : nom de propriété. `&gpioa` : référence. `"okay"` : valeur | `spi0` et `spi@40013000` inversés : nombre de paires à revoir, puis « Regardez les signes autour de chaque mot : `:`, `@`, `=`, `&` ou guillemets. » |
| Que contient l'arbre une fois les deux fichiers réunis ? | Un seul contrôleur SPI, activé | « Un seul, désactivé » : « Quelle valeur de `status` est lue en dernier ? » « Deux contrôleurs, un désactivé et un activé » : « `&spi0` désigne-t-il un nouveau nœud ? » |

Avant l'extrait, dire que **SPI** est une liaison entre composants. Le détail de `cs-gpios` n'est pas demandé.
**Indice :** « Dans ces extraits, `&` suivi d'une étiquette désigne un nœud déjà décrit. »
**Corrigé :** lire l'extrait à voix haute, ligne par ligne. Rappeler que l'étiquette sert à l'écriture du fichier.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Dans `horloge: rtc@51 { reg = <0x51>; };`, choisir ce qu'est `horloge` | O1 | Une étiquette : le nom du nœud est `rtc@51` |
| Dans `bouton { wakeup-source; };`, choisir ce qu'est `wakeup-source` | O1 | Une propriété sans valeur : sa présence suffit |
| `&gpioa { status = "disabled"; };` est écrit dans le `.dts`, après l'inclusion. Que devient le nœud `gpioa` du `.dtsi` ? | O2 | Il reste à sa place, mais il est désactivé ; ses autres propriétés ne changent pas |

**Résumé/suite.** Des nœuds, des propriétés, des étiquettes pour y revenir ; 30 si publiée.

## 30 — Du nœud au pilote

**O1.** Trouver le pilote qui convient à un nœud, et le document qui dit quoi écrire dans ce nœud.
**O2.** Lire une adresse dans `reg` en partant du nœud parent.
**Conseillé avant :** leçons 20 et 29. Rappeler pilote, intégré et module. Rappeler que `0x` annonce un nombre
hexadécimal, à recopier sans le convertir.

**Déroulé à préparer.**
1. Situation : le nœud est bien écrit, pourtant le matériel ne répond pas. Le noyau a-t-il trouvé un pilote ?
2. Lire `compatible` : un nom de matériel, en général « fabricant,modèle ». S'il y a plusieurs noms, ils vont du plus
   précis au plus général.
3. Expliquer l'association : chaque pilote annonce les noms qu'il accepte. Le noyau les compare à ceux du nœud. Un
   même pilote peut accepter plusieurs noms et servir plusieurs nœuds. Le nom du pilote, lui, peut être différent.
4. Lire `reg` : où trouver le matériel. **Le format vient du parent** : `#address-cells` dit combien de nombres forment
   l'adresse, `#size-cells` combien forment la taille.
5. Définir **binding** : le document qui dit quelles propriétés écrire pour un matériel, et avec quel sens.
6. Dire la limite : un pilote trouvé ne prouve pas que le matériel fonctionne. Le pilote vérifie ensuite le
   matériel, et cette vérification peut échouer.
7. Expliquer **I²C** avant la figure : une liaison entre un contrôleur et plusieurs composants. Puis figure 1 de
   `LAB-002-F03` et le tableau « S'il manque un maillon ».

**Exercice.** « Extrait de la station et liste inventée de pilotes. » Avant l'extrait, définir **chien de garde** :
un circuit qui redémarre la carte si le logiciel ne répond plus. Définir aussi **registres** : les cases par
lesquelles le noyau commande un circuit. Dire enfin : « Les autres lignes, dont `ranges`, ont été retirées. Le nœud
`garde` est activé et le noyau l'a bien pris en compte. »

```dts
puce {
	compatible = "simple-bus";
	#address-cells = <1>;
	#size-cells = <1>;

	garde: watchdog@40003000 {
		compatible = "exemple,station2-wdt", "exemple,station-wdt";
		reg = <0x40003000 0x400>;
	};
};
```

| Pilote présent dans le noyau | Noms acceptés |
| --- | --- |
| `garde_simple` | `exemple,station-wdt` |
| `horloge_station` | `exemple,station-rtc` |
| `garde_usine` | `autre,usine-wdt` |

Consigne : « Trouvez le pilote de `garde`, puis lisez son `reg`. » Trois critères :

| Question | Réponse | Erreur prévue |
| --- | --- | --- |
| Quel pilote le noyau associe-t-il à ce nœud ? Choix : les trois pilotes, ou aucun. | `garde_simple` | Aucun : « Le nœud propose deux noms. Les avez-vous comparés tous les deux ? » `garde_usine` : « Comparez le nom entier, fabricant compris. » |
| À quelle adresse commencent les registres de `garde` ? (valeur) | `0x40003000` (ou 1073754112) | `0x400` : « C'est la taille de la zone. Quel nombre vient en premier ? » `40003000` : « Sans `0x`, ce nombre est lu en décimal. » |
| Quel nœud dit comment lire ce `reg` ? Choix : `puce`, `garde`, la racine. | `puce` | `garde` : « Le nœud contient les nombres. Qui en donne le format ? » La racine : « Elle est plus haut dans l'arbre. Quel est le parent direct ? » |

**Indice :** « Pour le pilote, comparez des noms. Pour l'adresse, remontez d'un seul niveau. »
**Corrigé :** le premier nom n'est accepté par aucun pilote ; le second l'est par `garde_simple`. Le parent annonce un
nombre pour l'adresse et un pour la taille.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Un pilote accepte `exemple,pluie-a` et `exemple,pluie-b`. La carte a un nœud de chaque sorte. Combien de pilotes faut-il au minimum ? (choix) | O1 | Un seul : un pilote peut accepter plusieurs noms et servir plusieurs nœuds |
| Un parent a `#address-cells = <2>` et `#size-cells = <1>`. Son enfant a `reg = <0x0 0x80000000 0x1000>`. Combien de nombres forment l'adresse ? (valeur) | O2 | 2 : le parent en annonce deux pour l'adresse et un pour la taille. Erreurs : `3`, « Vous avez aussi compté la taille. » ; `1`, « Qui dit combien de nombres forment l'adresse ? » |
| Un collègue copie une propriété trouvée dans le nœud d'un autre composant. Comment savoir si elle convient à votre modem ? | O1 | Lire le binding du modem : chaque matériel a ses propriétés |

**Résumé/suite.** Un nom pour trouver le pilote, un parent pour lire l'adresse, un binding pour savoir quoi écrire ;
31 si publiée.

## 31 — Interruptions et GPIO dans un DTS

**O1.** Compléter une référence suivie de nombres à partir d'une fiche de câblage.
**O2.** Dire quel document donne le sens de chaque nombre.
**Conseillé avant :** leçons 19 et 30. Rappeler interruption et binding.

**Déroulé à préparer.**
1. Situation : le pluviomètre est branché, mais le noyau ne sait pas sur quel fil. Que faut-il lui dire ? Expliquer
   **pluviomètre** : un appareil qui mesure la pluie. Son **godet**, un petit seau, bascule quand il est plein.
2. Définir **GPIO** : une broche, appelée ici **ligne**, que le logiciel peut lire ou commander. Elle a deux états,
   haut et bas.
3. Lire `<&gpioc 7 GPIO_ACTIVE_HIGH>` : quel contrôleur, quelle ligne, quel état veut dire « en marche ». Avec
   `GPIO_ACTIVE_LOW`, « en marche » correspondrait à l'état bas ; le contrôleur et la ligne ne changeraient pas.
4. Expliquer la **polarité** : active à l'état haut ou active à l'état bas. Elle vient du câblage, pas d'une habitude.
5. Lire une interruption : `interrupt-parent` nomme le contrôleur ; dans cet exemple, `interrupts` donne la ligne et
   ce qui la déclenche. Un contrôleur
   GPIO peut aussi recevoir des interruptions.
6. Dire que le nombre de valeurs dépend du contrôleur, avec `#gpio-cells` et `#interrupt-cells`. Leur sens est dans son
   binding : **ne jamais le deviner**.
7. Schéma : un bouton relié à une ligne d'un contrôleur GPIO, avec une description en mots.

**Exercice.** « Fiche de câblage inventée. »

| Fil du pluviomètre | Branchement |
| --- | --- |
| Signal, borne 4 | Ligne 9 du contrôleur `gpiob`. L'état passe de haut à bas quand le godet bascule. |
| Mise en marche, borne 2 | Ligne 3 du contrôleur `gpioa`. En marche quand la ligne est à l'état haut. |

Deux extraits de bindings inventés :

- **contrôleurs `gpioa` et `gpiob` :** « Pour une interruption, écrire la ligne, puis `IRQ_TYPE_EDGE_RISING` si le
  signal utile passe de bas à haut, ou `IRQ_TYPE_EDGE_FALLING` s'il passe de haut à bas. Pour un GPIO, écrire la
  ligne, puis la polarité. » ;
- **pluviomètre :** « `interrupts` décrit le signal du godet ; `enable-gpios` décrit la mise en marche. »

```dts
pluviometre {
	compatible = "exemple,pluviometre";
	interrupt-parent = <{champ:controleur}>;
	interrupts = <{champ:ligne-signal} {champ:declenchement}>;
	enable-gpios = <&gpioa {champ:ligne-marche} {champ:polarite}>;
};
```

Consigne : « Complétez ce nœud avec la fiche de câblage et les deux extraits de bindings. » Cinq critères :

| Champ | Réponse | Erreur prévue |
| --- | --- | --- |
| Contrôleur du signal : `&gpioa` ou `&gpiob` | `&gpiob` | `&gpioa` : « Ce contrôleur reçoit l'autre fil. Relisez la ligne du signal. » |
| Ligne du signal | 9 | 4 : « C'est la borne du composant. Le Device Tree attend la ligne du contrôleur. » 3 : « Cette ligne appartient à l'autre fil. » |
| Déclenchement : `IRQ_TYPE_EDGE_RISING` ou `IRQ_TYPE_EDGE_FALLING` | `IRQ_TYPE_EDGE_FALLING` | L'autre : « Dans quel sens l'état change-t-il quand le godet bascule ? » |
| Ligne de mise en marche | 3 | 2 : « C'est la borne du composant. Le Device Tree attend la ligne du contrôleur. » 9 : « Cette ligne appartient à l'autre fil. » |
| Polarité : `GPIO_ACTIVE_HIGH` ou `GPIO_ACTIVE_LOW` | `GPIO_ACTIVE_HIGH` | L'autre : « Dans quel état est la ligne quand le pluviomètre est en marche ? » |

**Indice :** « Traitez un fil à la fois : le contrôleur, la ligne, puis le sens. » **Corrigé :** pour chaque valeur,
dire si elle vient de la fiche ou si le binding en donne le format. Rappeler qu'un nœud bien rempli ne prouve pas
que les fils sont bien branchés.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Un relais, un interrupteur commandé par la carte, est en marche quand sa ligne est à l'état bas. Quelle polarité écrire ? | O1 | `GPIO_ACTIVE_LOW` : elle décrit l'état utile de la ligne |
| Associer trois informations à « fiche de câblage » ou « binding » : le numéro de ligne ; l'ordre des nombres ; l'état de la ligne quand le relais est en marche. Un choix peut servir deux fois | O2 | Fiche ; binding ; fiche. Erreur : numéro de ligne et ordre des nombres inversés |
| Un autre contrôleur, `gpiod`, a `#gpio-cells = <1>`. Peut-on écrire `<&gpiod 6 GPIO_ACTIVE_LOW>` ? | O2 | Non : il attend une seule valeur après la référence ; lire son binding |

**Résumé/suite.** Un contrôleur, une ligne, un sens, et un document pour chaque valeur ; 32 si publiée.

## 32 — Décrire un composant I²C, activer un port série

**O1.** Corriger un nœud I²C et l'état d'un port série à partir d'une fiche.
**O2.** Choisir la source qui justifie chaque valeur.
**Conseillé avant :** leçons 29 et 30. Rappeler `status`, `reg`, binding et port série.

**Déroulé à préparer.**
1. Situation : avant une livraison, une personne relit un fichier. Elle demande « d'où vient cette valeur ? » pour
   chaque ligne.
2. Rappeler **I²C** : une liaison où un contrôleur parle à plusieurs composants. Chacun a une adresse sur cette liaison.
3. Placer le composant : son nœud est **enfant** du contrôleur. Il faut deux choses : activer le contrôleur et
   décrire le composant.
4. Définir **EEPROM** : une petite mémoire qui garde ses données sans courant. Comparer deux écritures de la même
   adresse : `eeprom@57` dans le nom, en hexadécimal et sans `0x` ; `reg = <0x57>` dans la propriété. Sans `0x`,
   `<57>` serait lu en décimal.
5. Prévenir d'un piège : certaines notices donnent une adresse sur 8 bits, qui comprend le sens de l'échange. Le Device
   Tree attend l'adresse sur 7 bits.
6. Activer un port série : le contrôleur est déjà décrit dans le `.dtsi`. Il reste à écrire `status = "okay"` dans
   le `.dts`. Dire aussi : « `aliases` donne un nom court à un nœud. `stdout-path` dit quel port reçoit les messages
   de démarrage ; il peut employer ce nom court. Activer un autre port ne change pas ce choix. »
7. Montrer trois sources : la **fiche de câblage** dit ce qui est branché et où ; le **binding** dit quoi écrire ;
   le **manuel du processeur** donne l'adresse des contrôleurs.

**Exercice.** « Fiche de câblage inventée. »

| Élément | Branchement |
| --- | --- |
| Horloge | Sur le bus `i2c1`, à l'adresse `0x51`, sur 7 bits. |
| Modem | Sur le port série `uart2`, à activer. |

« Extrait de binding inventé : pour cette horloge, écrire `compatible = "exemple,horloge"` et l'adresse sur 7 bits dans
`reg`. » Le fichier à relire contient deux erreurs :

```dts
&uart2 {
	status = "disabled";
};

&i2c1 {
	status = "okay";

	rtc@51 {
		compatible = "exemple,horloge";
		reg = <0x15>;
	};
};
```

Consigne : « Corrigez les deux nœuds, puis dites quel document justifie chaque valeur. » Trois critères :

| Question | Réponse | Erreur prévue |
| --- | --- | --- |
| Valeur de `status` pour `&uart2` : `okay`, `enabled` ou `disabled` | `okay` | `enabled` : « Ce mot n'est pas prévu pour `status`. Comment `i2c1` est-il activé ? » `disabled` : « Le modem a besoin de ce port. » |
| Valeur de `reg` pour l'horloge | `0x51` (ou 81) | `0x15` : « Comparez chaque chiffre avec la fiche. » `51` : « Sans `0x`, ce nombre est lu en décimal. » |
| Associez chaque information à sa source : l'adresse de l'horloge sur le bus ; l'activation de `uart2` ; le texte `"exemple,horloge"` ; l'adresse des registres de `uart2`. Choix : manuel du processeur, binding, fiche de câblage. Un choix peut servir deux fois. | Fiche ; fiche ; binding ; manuel du processeur | Adresse de l'horloge et texte inversés : nombre de paires à revoir, puis « Un document décrit cette station. Un autre vaut pour toutes les cartes qui ont ce composant. » |

**Indice :** « Pour chaque ligne de la fiche, trouvez la propriété qui en parle. » **Corrigé :** montrer
les deux nœuds corrigés, avec la source de chaque valeur. Dire que `status = "okay"` déclare le port activé ; seul
un essai sur la carte prouvera que le modem répond.

| Quiz à préparer | Cible | Réponse et raisonnement |
| --- | --- | --- |
| Un composant I²C a l'adresse `0x3c`. Choisir la bonne paire entre nom du nœud et `reg` | O1 | `…@3c` et `<0x3c>` : même adresse, deux écritures. Ne pas proposer `…@3c` avec `<60>`, qui serait juste aussi |
| La fiche donne `0x68`, sur 7 bits. La notice du composant donne `0xd0`, sur 8 bits. Quelle valeur écrire dans `reg` ? | O1 | `<0x68>` : le Device Tree attend l'adresse sur 7 bits. Ne pas proposer `<104>`, qui serait juste aussi |
| Une personne doute que le composant soit branché sur `i2c1`. Quel document permet de vérifier ? | O2 | La fiche de câblage : elle dit ce qui est branché et où |

**Résumé/suite.** Activer le contrôleur, décrire le composant, justifier chaque valeur ; projet Device Tree
conseillé s'il est publié.

## Sources

Pages et fichiers ouverts par un outil le **31 décembre 2026**, sauf mention contraire. Une personne doit encore les
ouvrir avant publication.

| Source | Ce qu'elle appuie | Leçon |
| --- | --- | --- |
| [Device Tree et Linux 6.12](https://docs.kernel.org/6.12/devicetree/usage-model.html) | But de la description ; association par `compatible` | 28, 30 |
| [Devicetree Specification 0.4, chapitre 2](https://github.com/devicetree-org/devicetree-specification/blob/v0.4/source/chapter2-devicetree-basics.rst) | `compatible`, `status`, `reg`, cellules, interruptions | 29 à 32 |
| [Devicetree Specification 0.4, chapitre 6](https://github.com/devicetree-org/devicetree-specification/blob/v0.4/source/chapter6-source-language.rst) | Étiquettes, références, `/include/` et valeurs. `#include` vient, lui, du préprocesseur C | 28, 29 |
| [Devicetree Specification 0.4, chapitre 3](https://github.com/devicetree-org/devicetree-specification/blob/v0.4/source/chapter3-devicenodes.rst) | `aliases` et `stdout-path` | 32 |
| [Écrire un binding, Linux 6.12](https://docs.kernel.org/6.12/devicetree/bindings/writing-bindings.html) | Rôle d'un binding | 30 à 32 |
| [GPIO, bindings de Linux 6.12](https://github.com/torvalds/linux/blob/v6.12/Documentation/devicetree/bindings/gpio/gpio.txt) et [noms des polarités](https://github.com/torvalds/linux/blob/v6.12/include/dt-bindings/gpio/gpio.h) | Référence, ligne et polarité | 31 |
| [Adresses I²C, Linux 6.12](https://docs.kernel.org/6.12/i2c/ten-bit-addresses.html) | Adresses ordinaires sur 7 bits | 32 |
| [Interruptions, bindings de Linux 6.12](https://github.com/torvalds/linux/blob/v6.12/Documentation/devicetree/bindings/interrupt-controller/interrupts.txt) et [noms des déclenchements](https://github.com/torvalds/linux/blob/v6.12/include/dt-bindings/interrupt-controller/irq.h) | `interrupt-parent`, `interrupts`, `IRQ_TYPE_…` | 31 |

Toutes relèvent de ressources déjà prévues par `EDU-001-F03`. Les cartes, fiches, bindings et extraits sont inventés ;
aucun texte de manuel n'est repris.

**Essai de l'auteur, 31 décembre 2026.** Les extraits, complétés pour former un fichier entier, sont passés au
préprocesseur `clang` 16 puis à `dtc` 1.8.1. Version corrigée : aucun message. Version fautive de la leçon 32 : un seul
avertissement, sur `rtc@51`, dont le `reg` ne correspond pas au nom. `dtc` ne dit rien du port laissé désactivé. Cela ne
prouve rien sur une carte.

## Traçabilité et preuves futures

`EDU-002-F01` → `EDU-002-US01`. Ces preuves sont proposées ; aucune n'est exécutée sur un cours, une carte ou une
personne.

| Preuve | État initial → action → résultat attendu | Référence |
| --- | --- | --- |
| P01, périmètre | Cinq plans → comparer types et chapitres à DEC-006 → cinq Exercices, mêmes chapitres N4 | TEST-EDU-001-07 |
| P02, objectifs | O1 et O2 de chaque plan → suivre l'exercice et le quiz → chaque objectif a au moins une question | TEST-EDU-002-06 |
| P03, projet protégé | Exercices et quiz → comparer aux réponses du projet 2 → autre carte ; ni adresse, ni ligne, ni câblage du projet | `PROJ-001-F02` |
| P04, critères | Corrigé puis chaque erreur prévue → rejouer → réussite, puis le message prévu | TEST-EDU-002-18 |
| P05, matériel de l'exercice 30 | Exercice → comparer à la figure 1 → ni contrôleur I²C, ni capteur | TEST-LAB-002-34 |
| P06, accès | Clavier, lecteur d'écran, 360 px, texte agrandi → champs et extraits utilisables, page non élargie | TEST-EDU-002-02 |

## Décisions, relectures et passation

**Déjà fixé :** sujets, types et critères des cinq leçons (DEC-006) ; illustrations (DEC-039 et DEC-040) ; carte et
réponses du projet 2.
**Hypothèses :** durées, station météo et ordre des explications, à ajuster après un essai.
**Reporté :** horloges, `pinctrl`, SPI en détail, *overlays* et recherche de pannes dans un Device Tree.

**Relectures :** quatre lectures croisées du 31 décembre 2026, en lecture seule. Aucun point bloquant.

| Profil | Constats et traitement |
| --- | --- |
| `ela-device-tree` | Deux bindings confondus en 31, réponse défendable en trop en 30, adresse du projet reprise en exemple, sources manquantes. Corrigé. |
| `ela-pedagogie` | Deux cartes sans annonce, mots employés avant d'être expliqués, objectifs mal couverts en 28 et 30. Corrigé. |
| `ela-exercices` | Cours qui donnait la réponse en 31 et 32, choix affichés dans l'ordre des réponses, échange des deux fils non prévu. Corrigé, aussi pour l'ordre des choix des leçons 24 et 25. |
| `ela-quiz` | Questions déjà répondues par l'exercice, objectifs mal évalués, choix justes en trop. Remplacées ou précisées. |

**Contre-relectures :** les quatre profils, favorables. Leurs dernières corrections, de simples remplacements, sont
reprises.

Ces avis ne valident ni les durées, ni les cours à écrire. Aucun ne vaut validation humaine.

**Suite documentaire :** les plans des 32 leçons existent. La phase 8, le plan de développement, est acceptée
(DEC-062). Vient ensuite la phase 9, la stratégie de test.
