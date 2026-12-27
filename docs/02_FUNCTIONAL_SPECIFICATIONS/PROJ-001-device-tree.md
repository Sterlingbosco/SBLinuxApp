# PROJ-001-F02 — Projet 2 : décrire le matériel d'un boîtier

**Règles acceptées, non développées · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§3.4 et 8, projet 4](../Cahier_de_charge.md) · [Exercices](EDU-002-exercice.md) ·
[Corrections](EDU-002-correction.md) · [Projet 1](PROJ-001-decouverte-systeme.md) ·
[Leçons du lancement](EDU-001-couverture-mvp.md).

**PROJ-001-US02.** En tant que débutant qui a terminé le module Device Tree, je veux compléter
la description matérielle d'un boîtier à partir de sa fiche de câblage, pour savoir passer
d'un câblage à un fichier Device Tree.

**Périmètre.** Ce lot fixe le contenu du projet : fichiers fournis, étapes, réponses attendues et
corrigé. Les règles communes aux deux projets (grille d'évaluation, enregistrement, fin du projet,
points, accueil) relèvent de `PROJ-001-F03`. Aucune compilation n'a lieu dans le site (DEC-002).
C'est le deuxième projet du lancement : il adapte le projet 4 du cahier. Le projet 2 du cahier, le
RootFS, reste au programme ultérieur.

## Le projet en bref

| Rubrique du cahier (§3.4) | Contenu |
| --- | --- |
| Objectif | Décrire dans un DTS un voyant, un port série et un capteur I²C. |
| Contexte industriel | Le boîtier de surveillance du projet 1 reçoit une nouvelle carte. Son Device Tree est incomplet : le voyant d'alarme, le port de service et le capteur ne sont pas encore décrits. |
| Architecture | `carte.dtsi` décrit la carte ; `boitier-07.dts` décrit ce qui est branché dans ce boîtier. |
| Connaissances nécessaires | Leçons 25 et 28 à 32, conseillées et jamais bloquantes (DEC-007). Le projet 1 n'est pas nécessaire. |
| Tâches et exercices | Cinq étapes, chacune vérifiée par le site. |
| Ressources | Fiche de câblage, extraits de *bindings*, liens vers les leçons et [sources](#sources). |
| Validation finale | Les cinq étapes réussies. La dernière fait relire le fichier d'un autre boîtier. |

Durée : environ une heure, à vérifier avec un débutant en chronométrant chaque étape.

**Ce que la page dit à l'élève :**

> Cette carte est inventée et réduite à ce qui sert au projet : ces fichiers ne feraient pas
> démarrer une vraie carte. Sur beaucoup de vraies cartes, il faut aussi choisir la fonction de
> chaque broche (`pinctrl`) ; ce projet n'en parle pas.
>
> Le site vérifie vos réponses, il ne compile rien. Sur un vrai projet, un préprocesseur
> remplacerait d'abord les `#include` et les noms comme `GPIO_ACTIVE_LOW`, puis l'outil `dtc`
> produirait le DTB. Il faudrait ensuite l'essayer sur la carte.

## Les cinq étapes

L'ordre est conseillé, pas imposé : une étape ouverte trop tôt peut révéler une réponse d'une
autre.

| Étape | Livrable du cahier | Ce que l'élève fait | Forme |
| --- | --- | --- | --- |
| 1. Que décrit ce fichier ? | Fichier DTS | Retrouve une adresse, une étiquette et les contrôleurs désactivés. | Champs et lignes à repérer |
| 2. Le voyant | Configuration GPIO | Complète la propriété `gpios`. | Champs |
| 3. Le port de service | Configuration UART | Choisit le port, l'active et retrouve celui de la console. | Champs |
| 4. Le capteur | Configuration I²C | Active le bus et décrit le LM75. | Champs |
| 5. Relire avant de livrer | Fichier DTS | Trouve les erreurs dans le fichier du boîtier 08. | Lignes à repérer et choix |

Le cinquième livrable du cahier, « Compilation DTB », n'est pas demandé au lancement (DEC-002).
L'étape 5 montre de vrais messages de `dtc`, sans faire croire que le site l'a lancé.

**La production.** `boitier-07.dts` se complète sur la page du projet après les étapes 2
(voyant), 3 (port) et 4 (capteur). Une partie à faire porte la mention « À compléter ». Les étapes
1 et 5 ne le modifient pas : elles font lire, puis relire. Le fichier peut donc être complet avant
que le projet soit terminé. Il est alors identique au [corrigé](#corrigé) et l'élève peut le copier,
avec cette note : « Ce fichier a besoin de `carte.dtsi` et de `gpio.h` ; il décrit une carte
inventée. »

## Ce qui est fourni

### Fiche de câblage du boîtier 07

| Élément | Branchement |
| --- | --- |
| Voyant d'alarme | Entre le 3,3 V, avec une résistance, et la ligne 5 du contrôleur GPIO situé à l'adresse `0x10010000`. Il s'allume quand cette ligne est à l'état bas. Borne 12 du boîtier. |
| Port de service | Port série dont les registres commencent à `0x10001000`. |
| Console | Déjà décrite, sur l'autre port série. Ne pas la déplacer. |
| Capteur LM75 | Sur le bus I²C de la carte. Adresse `0x48`, sur 7 bits. L'ancienne documentation indique aussi `0x90`, son adresse d'écriture sur 8 bits. |

### `carte.dtsi`, à lire seulement

```dts
/ {
	#address-cells = <1>;
	#size-cells = <1>;
	interrupt-parent = <&gic>;

	cpus {
		#address-cells = <1>;
		#size-cells = <0>;

		cpu@0 {
			device_type = "cpu";
			compatible = "arm,cortex-a7";
			reg = <0>;
		};
	};

	memory@80000000 {
		device_type = "memory";
		reg = <0x80000000 0x20000000>;
	};

	horloge: clock-24000000 {
		compatible = "fixed-clock";
		#clock-cells = <0>;
		clock-frequency = <24000000>;
	};

	soc {
		compatible = "simple-bus";
		#address-cells = <1>;
		#size-cells = <1>;
		ranges;

		uart0: serial@10000000 {
			compatible = "arm,pl011", "arm,primecell";
			reg = <0x10000000 0x1000>;
			interrupts = <0 5 4>;
			clocks = <&horloge>, <&horloge>;
			clock-names = "uartclk", "apb_pclk";
			status = "disabled";
		};

		uart1: serial@10001000 {
			compatible = "arm,pl011", "arm,primecell";
			reg = <0x10001000 0x1000>;
			interrupts = <0 6 4>;
			clocks = <&horloge>, <&horloge>;
			clock-names = "uartclk", "apb_pclk";
			status = "disabled";
		};

		gpio0: gpio@10010000 {
			compatible = "arm,pl061", "arm,primecell";
			reg = <0x10010000 0x1000>;
			interrupts = <0 7 4>;
			clocks = <&horloge>;
			clock-names = "apb_pclk";
			gpio-controller;
			#gpio-cells = <2>;
			interrupt-controller;
			#interrupt-cells = <2>;
		};

		i2c0: i2c@10020000 {
			compatible = "snps,designware-i2c";
			reg = <0x10020000 0x1000>;
			interrupts = <0 8 4>;
			clocks = <&horloge>;
			clock-frequency = <100000>;
			#address-cells = <1>;
			#size-cells = <0>;
			status = "disabled";
		};

		gic: interrupt-controller@10041000 {
			compatible = "arm,gic-400";
			reg = <0x10041000 0x1000>, <0x10042000 0x2000>;
			interrupt-controller;
			#interrupt-cells = <3>;
		};
	};
};
```

**Accueil de l'étape 1 :** « Vous n'avez pas à tout comprendre. Repérez l'horloge et quatre
contrôleurs : deux ports série, un GPIO et un I²C. Le reste est replié ; vous pouvez l'ouvrir. »

La page explique en une phrase ce qui peut surprendre, dans les deux fichiers :

| Dans le fichier | Explication donnée à l'élève |
| --- | --- |
| `#include` | Ajoute ici le contenu d'un autre fichier. |
| `status` | Indique si le matériel est activé. Sans cette propriété, il l'est. |
| `aliases` | Donne à un nœud un nom court, comme `serial0`, que Linux peut lire. L'étiquette, elle, sert à l'écriture du fichier. |
| `stdout-path` | Le port des messages de démarrage, suivi de ses réglages, dont la vitesse. |
| `default-state` | L'état du voyant au départ. `off` veut dire « éteint », pas « ligne à l'état bas ». |
| `reg` d'un contrôleur | L'adresse puis la taille de ses registres, la zone par laquelle Linux le commande. |
| `clocks`, `clock-names` | L'horloge que reçoit le contrôleur. |
| `interrupts` | Le signal par lequel il demande l'attention du processeur. |
| `ranges;` | Les adresses sont les mêmes à l'intérieur et à l'extérieur de `soc`. |
| `#address-cells`, `#size-cells` | Combien de nombres forment une adresse, puis une taille, dans le `reg` des nœuds enfants. |
| `#gpio-cells = <2>` | Il faut deux nombres après la référence au contrôleur : la ligne, puis sa polarité. |

### `boitier-07.dts` au départ

À l'étape 1, ce fichier et `carte.dtsi` sont toujours les versions initiales du projet
affiché, y compris si les étapes 2 à 4 sont déjà réussies ou si l'élève refait l'étape 1.
Le titre visible le précise : « Fichiers de départ, avant vos modifications ». Les réponses
sont évaluées sur ces fichiers, pas sur la production actuelle. « Voir le fichier » mène
à cette production, dans une partie distincte qui garde son titre « Votre production ».

```dts
/dts-v1/;
#include <dt-bindings/gpio/gpio.h>
#include "carte.dtsi"

/ {
	model = "Boitier de surveillance 07";
	compatible = "exemple,boitier-07";

	aliases {
		serial0 = &uart0;
		serial1 = &uart1;
	};

	chosen {
		stdout-path = "serial0:115200n8";
	};

	/* Étape 2 : voyant d'alarme, à compléter */
};

&uart0 {
	status = "okay";
};

/* Étape 3 : port de service, à compléter */

/* Étape 4 : capteur, à compléter */
```

### Extraits de *bindings*, étapes 2 et 4

> **Voyants (`gpio-leds`).** `gpios` désigne le contrôleur, la ligne et la polarité :
> `GPIO_ACTIVE_HIGH` si la ligne doit être à l'état haut pour allumer, `GPIO_ACTIVE_LOW` si elle
> doit être à l'état bas.
>
> **Capteur LM75 (`national,lm75`).** Le nœud se place sous son bus I²C. `reg` contient l'adresse
> du capteur sur 7 bits. Le nom du nœud se termine par cette adresse, en hexadécimal et sans
> `0x`.

Ces extraits sont des résumés en français écrits pour le projet, pas des citations.

## Ce que le site vérifie

Chaque étape reprend les règles des [exercices vérifiés](EDU-002-exercice.md). L'élève ne tape
pas de code : il remplit des champs ou fait des choix, et l'extrait complété s'affiche (DEC-011).
Chaque ligne du tableau est un critère.

| Étape | Question ou champ | Réponse acceptée | Erreur prévue et message |
| --- | --- | --- | --- |
| 1 | Adresse où commencent les registres de `uart0` | `0x10000000` | `0x1000` : « C'est la taille de la zone. Dans ce `reg`, quel nombre vient en premier ? » `10000000` : « Sans `0x`, ce nombre est lu en décimal. » |
| 1 | Étiquette du nœud `clock-24000000`, à écrire après `&` | `horloge` ou `&horloge` | `clock-24000000` : « C'est le nom du nœud. L'étiquette est écrite avant les deux-points. » |
| 1 | Contrôleurs désactivés, une fois les deux fichiers de départ réunis, avant vos modifications. Cases proposées : `uart0`, `uart1`, `gpio0`, `i2c0` | `uart1` et `i2c0`, rien d'autre | `uart0` coché : « `carte.dtsi` le désactive, mais `boitier-07.dts` le complète ensuite. Quelle valeur l'emporte ? » `gpio0` coché : « Ce nœud n'a pas de `status`. Que signifie cette absence ? » |
| 2 | Contrôleur du voyant : `&gpio0`, `&uart1` ou `&i2c0` | `&gpio0` | `&uart1` : « Ce contrôleur gère un port série. Lequel se trouve à l'adresse de la fiche ? » `&i2c0` : « Ce contrôleur gère un bus. Lequel se trouve à l'adresse de la fiche ? » |
| 2 | Numéro de ligne | 5 | 12 : « C'est la borne du boîtier. Le Device Tree attend la ligne du contrôleur. » |
| 2 | Polarité : `GPIO_ACTIVE_HIGH` ou `GPIO_ACTIVE_LOW` | `GPIO_ACTIVE_LOW` | `GPIO_ACTIVE_HIGH` : « Avec ce choix, Linux mettrait la ligne à l'état haut pour allumer. Que dit la fiche ? » |
| 3 | Nœud à compléter : `&uart0`, `&uart1` ou `&gpio0` | `&uart1` | `&uart0` : « Ce port est celui de la console. Quelle adresse la fiche donne-t-elle au port de service ? » `&gpio0` : « Ce n'est pas un port série. Comparez l'adresse de la fiche avec les `reg`. » |
| 3 | Valeur de `status` : `okay`, `enabled` ou `disabled` | `okay` | `enabled` : « Ce mot n'est pas une valeur prévue pour `status`. Regardez comment `uart0` est activé. » `disabled` : « C'est déjà la valeur de `carte.dtsi` : le port resterait désactivé. » |
| 3 | Port utilisé par la console après votre changement : `uart0` ou `uart1` | `uart0` | `uart1` : « Activer un port ne déplace pas la console. Suivez `stdout-path`, puis l'alias. » |
| 4 | Valeur de `status` pour `&i2c0` | `okay` | `enabled` : « Ce mot n'est pas une valeur prévue pour `status`. Regardez comment `uart0` est activé. » `disabled` : « C'est déjà la valeur de `carte.dtsi` : le bus resterait désactivé. » |
| 4 | `compatible` : `national,lm75`, `lm75` ou `snps,designware-i2c` | `national,lm75` | `lm75` : « Il manque le fabricant, placé avant la virgule. » `snps,designware-i2c` : « C'est le contrôleur du bus. Que faut-il écrire pour le capteur ? » |
| 4 | Fin du nom du nœud, après `temperature-sensor@` | `48` | `0x48` : « Après `@`, l'adresse s'écrit en hexadécimal, sans `0x`. » `72` : « C'est la même adresse en décimal. Après `@`, on l'écrit en hexadécimal. » |
| 4 | Valeur de `reg` | `0x48` (ou 72) | `48` : « Sans `0x`, ce nombre est lu en décimal. La fiche donne l'adresse en hexadécimal. » `0x90` : « C'est l'adresse d'écriture sur 8 bits. Que demande l'extrait du *binding* ? » |
| 5 | Lignes à corriger | Lignes 6, 13 et 21 | Ligne 13 oubliée : « Il reste une erreur que `dtc` ne signale pas. Comparez chaque partie du fichier avec la fiche. » Ligne 19 cochée : « Ce nom suit l'adresse de la fiche. Comparez-le avec la ligne 21. » |
| 5 | Le fichier corrigé ne donne plus aucun message. Qu'est-ce qui prouvera que le voyant s'allume ? | Un essai sur la carte | La compilation : « `dtc` ne voit pas le montage. Avec la mauvaise polarité, il n'afficherait aucun message. » Une vérification sur ce site : « Le site compare vos réponses à une fiche inventée. » |

**Champ « fin du nom du nœud ».** C'est un texte court, pas un nombre : `48` seulement.

**Erreur non prévue.** Le site rappelle la question, sans la solution, et renvoie à une leçon : 29
ou 30 pour l'étape 1, 31 pour la 2, 25 ou 32 pour la 3, 32 pour la 4, 29 à 32 pour la 5.

### Le boîtier 08, étape 5

« Un collègue a décrit un second boîtier. Il a la même carte, mais un autre câblage. Relisez son
fichier avant qu'il soit livré. »

| Élément | Branchement du boîtier 08 |
| --- | --- |
| Voyant d'alarme | Entre la ligne 2 du contrôleur GPIO situé à `0x10010000` et la masse, avec une résistance. Il s'allume quand cette ligne est à l'état haut. |
| Port de service | Port série dont les registres commencent à `0x10001000`, à activer. |
| Capteur LM75 | Sur le bus I²C de la carte, à l'adresse `0x49`, sur 7 bits. |

```text
 1  / {
 2      leds {
 3          compatible = "gpio-leds";
 4
 5          led-0 {
 6              gpios = <&uart1 2 GPIO_ACTIVE_HIGH>;
 7              default-state = "off";
 8          };
 9      };
10  };
11
12  &uart1 {
13      status = "disabled";
14  };
15
16  &i2c0 {
17      status = "okay";
18
19      temperature-sensor@49 {
20          compatible = "national,lm75";
21          reg = <49>;
22      };
23  };
```

La page précise que le reste du fichier, juste, a été retiré pour raccourcir : `#include`, `model`,
`compatible` de la racine, `aliases`, `chosen` et `&uart0`. Elle montre aussi les deux messages
obtenus sur le fichier complet :

```text
Warning (i2c_bus_reg): /soc/i2c@10020000/temperature-sensor@49:
    I2C bus unit address format error, expected "31"
Warning (gpios_property): /leds/led-0:
    Missing property '#gpio-cells' in node /soc/serial@10001000
    or bad phandle (referred from gpios[0])
```

> **En français.** Premier message : l'adresse placée après `@` ne correspond pas à celle de
> `reg`. `dtc` prend `reg` pour référence : il voit que les deux ne s'accordent pas, pas laquelle
> est fausse. C'est la fiche qui tranche. Second message : le nœud désigné par `gpios` n'a pas la
> propriété `#gpio-cells`, ou la référence est mauvaise ; un *phandle* est le numéro qui sert à
> désigner un nœud. Un *warning* n'empêche pas `dtc` de produire un DTB.

Ces messages ont été obtenus par l'auteur, avec `dtc` 1.8.1. La page le dit et précise que le nom
du fichier et les numéros de ligne ont été retirés, et les lignes coupées pour l'affichage.

### Indices

| Étape | Premier indice | Second indice |
| --- | --- | --- |
| 1 | « Une étiquette, puis `:`, puis le nom du nœud : cherchez d'abord ce motif. » | « `&uart0 { … };` complète un nœud déjà décrit. La dernière valeur lue remplace la précédente. » |
| 2 | « Partez de l'adresse donnée par la fiche. » | « La polarité répond à une question : dans quel état est la ligne quand le voyant est allumé ? » |
| 3 | « Partez de l'adresse donnée par la fiche. Le port est déjà décrit : il reste à l'activer. » | « `stdout-path` donne un alias ; `aliases` dit quel nœud il désigne. » |
| 4 | « Le bus et le capteur sont deux nœuds : l'un contient l'autre. » | « La même adresse s'écrit de deux façons : après `@` et dans `reg`. Relisez l'extrait du *binding*. » |
| 5 | « Les messages concernent deux erreurs. Il y en a trois. » | « Prenez la fiche ligne par ligne et cherchez chaque élément dans le fichier. » |

## Corrigé

Le corrigé se consulte étape par étape et ne porte que sur les questions de l'étape en cours.
Pour les étapes 2 à 4, il montre aussi la partie du fichier terminé qui correspond à l'étape.

| Étape | Démarche | Pourquoi |
| --- | --- | --- |
| 1 | Chercher `uart0:` et `clock-24000000` dans `carte.dtsi`, puis relever chaque `status` dans les deux fichiers | `uart0` commence à `0x10000000` : `reg` donne l'adresse, puis la taille. L'étiquette de l'horloge est `horloge`. `uart1` et `i2c0` sont désactivés ; `uart0` est réactivé par `boitier-07.dts`, et `gpio0`, sans `status`, est actif. |
| 2 | Adresse `0x10010000` → `gpio0` ; ligne 5 ; voyant allumé à l'état bas | `GPIO_ACTIVE_LOW` indique que « allumé » correspond à l'état bas. La borne 12 ne concerne pas Linux. |
| 3 | Adresse `0x10001000` → `uart1` ; `status = "okay"` | `serial0` désigne toujours `uart0` : la console ne bouge pas. Sur un vrai système, une option `console=` de la ligne de commande peut en décider autrement. |
| 4 | Activer `i2c0`, puis décrire le capteur dessous | `compatible` permet à Linux de trouver le pilote. `0x48` est l'adresse sur 7 bits ; `0x90` est la même, décalée d'un bit pour écrire. |
| 5 | Corriger `&uart1` en `&gpio0` (ligne 6), `disabled` en `okay` (ligne 13), `49` en `0x49` (ligne 21) | `reg` valait 49 en décimal, soit `31` en hexadécimal. `gpios` désignait un port série. `dtc` vérifie la syntaxe et quelques cohérences ; un autre outil, `dt-validate`, compare le résultat aux *bindings*. Aucun des deux ne connaît le câblage : un port laissé désactivé est une description valable. Seul un essai sur la carte prouve que le voyant s'allume. |

Toute autre démarche qui mène aux mêmes réponses convient.

### Le fichier terminé

```dts
/dts-v1/;
#include <dt-bindings/gpio/gpio.h>
#include "carte.dtsi"

/ {
	model = "Boitier de surveillance 07";
	compatible = "exemple,boitier-07";

	aliases {
		serial0 = &uart0;
		serial1 = &uart1;
	};

	chosen {
		stdout-path = "serial0:115200n8";
	};

	leds {
		compatible = "gpio-leds";

		led-0 {
			gpios = <&gpio0 5 GPIO_ACTIVE_LOW>;
			default-state = "off";
		};
	};
};

&uart0 {
	status = "okay";
};

&uart1 {
	status = "okay";
};

&i2c0 {
	status = "okay";

	temperature-sensor@48 {
		compatible = "national,lm75";
		reg = <0x48>;
	};
};
```

**Contrôlé par l'auteur le 26 décembre 2026.** Fichiers de cette page passés au préprocesseur
(`clang` 16), avec le fichier `gpio.h` de Linux 6.12, puis à `dtc` 1.8.1 : aucun message pour le
fichier de départ, le fichier terminé et celui du boîtier 08 une fois corrigé. Le fichier fautif
du boîtier 08 donne les deux messages cités ; une polarité inversée n'en donne aucun. **Pas encore
fait :** le contrôle par les schémas (`dt-validate`), demandé avant publication. Rien n'a été
essayé sur une carte.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Projet ouvert sans avoir fait le projet 1 | Autorisé : la fiche de câblage suffit. |
| Étape 5 ouverte en premier | Autorisée. La page conseille les étapes 1 à 4 et prévient que le fichier à relire montre la forme de plusieurs de leurs réponses. |
| Champ vide | Signalé, sans compter comme une vérification (EDU-002-F03). |
| « Recommencer » | Confirmation si une réponse diffère du départ, comme pour un exercice (DEC-041). Les champs de cette étape sont vidés. Les étapes réussies ne changent pas. |
| Page rechargée ou quittée pendant une étape | L'étape reprend au départ. Les étapes réussies et enregistrées le restent (`PROJ-001-F03`). |
| Hors connexion | Projet en cache : tout fonctionne. Sinon : « Une connexion est nécessaire pour ouvrir ce projet. », avec un retour au parcours. |

### Clavier, lecteur d'écran et petit écran

- **Une page par étape**, avec les règles du projet 1 : focus sur le titre à l'arrivée, sur le
  bilan après une réussite, puis « Étape suivante » et « Voir le fichier ».
- **Ponctuation.** La page conseille : « Avec un lecteur d'écran, activez la lecture de toute la
  ponctuation pour les extraits de code. »
- **`carte.dtsi` en blocs.** Un titre par bloc, dans l'ordre du fichier, sans étiquette ni
  adresse : « Racine, processeur et mémoire », « Horloge », « Premier port série », « Second port
  série », « Contrôleur GPIO », « Bus I²C », « Contrôleur d'interruptions ». Le premier et le
  dernier sont repliés. Les étapes 2 à 4 montrent au moins tous les contrôleurs proposés dans les
  choix. « Afficher tout le fichier » indique son état et garde le focus.
- **Code.** Une phrase dit ce que contient chaque extrait et où il se place : « Ce bloc est dans
  `soc`. » Le code défile dans un cadre nommé, au doigt comme au clavier, sans élargir la page.
  Les retraits sont raccourcis à l'écran, pas dans le texte copié. La couleur n'apporte aucune
  information à elle seule.
- **Champs.** Ils suivent l'extrait au lieu d'y être mêlés. Chacun est nommé par la propriété et
  le nœud : « `reg` du capteur ».
- **« Extrait complété ».** Ce titre vient après les champs et avant « Vérifier ». Le contenu
  suit la saisie sans annonce ni déplacement du focus ; un champ vide y est écrit « à compléter ».
  Il ne dit pas si la réponse est juste.
- **Cases à cocher.** Un groupe nommé par la question. À l'étape 5, chaque case est lue avec le
  numéro, le texte et le nœud : « Ligne 21, `reg = <49>;`, dans `temperature-sensor@49` ». Les
  lignes vides gardent leur numéro, sans case. À 360 px, le texte passe à la ligne à côté de la
  case.
- **« Copier le fichier ».** Présent quand le fichier est complet. Le focus reste sur le bouton et
  « Fichier copié » est affiché et annoncé une fois ; en cas de refus : « La copie n'a pas fonctionné.
  Sélectionnez le texte du fichier. »

## Recette future

`PROJ-001` → `PROJ-001-F02` → `PROJ-001-US02`. Critère de la WBS : production observable et
corrigé. Aucun de ces cas n'est encore développé ni exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| PROJ-001-T04 : fournir et contrôler les fichiers | TEST-PROJ-001-09 | Fichiers de départ, terminé et boîtier 08 corrigé → préprocesseur puis `dtc` → aucun message. Boîtier 08 fautif → deux messages, sur `temperature-sensor@49` et `led-0` ; aucun ne signale que `uart1` est désactivé. `dt-validate`, avec les schémas de Linux 6.12 et une version notée de l'outil → aucune erreur. |
| PROJ-001-T05 : vérifier les étapes | TEST-PROJ-001-10 | Chaque étape → réponses du corrigé → réussie. Pour chaque erreur prévue, dans un nouvel essai : autres champs justes, saisir l'erreur → seul ce critère n'est pas atteint, avec son message. Erreur non prévue → question rappelée et leçon proposée, sans la solution. Corrigé de l'étape 2 demandé avant la réussite → essai terminé, voyant toujours « À compléter », réponses des autres étapes absentes. |
| PROJ-001-T05 | TEST-PROJ-001-11 | Étape 1 → cocher `uart0`, `uart1` et `i2c0` → message sur la valeur qui l'emporte. Remplacer `uart0` par `gpio0` → message sur l'absence de `status`. Décocher `gpio0` → critère atteint. Autre progression : réussir d'abord les étapes 3 et 4, puis ouvrir l'étape 1 pour la première fois et la recommencer ensuite → dans les deux essais, titre « Fichiers de départ, avant vos modifications », `uart1` et `i2c0` désactivés dans les fichiers affichés, mêmes réponses acceptées. « Voir le fichier » montre au contraire la production actuelle, avec les deux contrôleurs activés. |
| PROJ-001-T05 | TEST-PROJ-001-12 | Étape 4 → `reg` : `0x48`, puis 72 dans un nouvel essai → atteint dans les deux cas. 48, puis `0x90` → deux messages différents. Fin du nom : `48` → atteint ; `72` → pas encore atteint. |
| PROJ-001-T05 | TEST-PROJ-001-13 | Étape 5 ouverte en premier → accessible, avec l'avertissement. Cocher 6 et 21 → message sur une erreur que `dtc` ne signale pas, sans la nommer. Ajouter 13 → atteint. Cocher toutes les lignes → pas encore atteint. |
| PROJ-001-T06 : compléter le fichier | TEST-PROJ-001-14 | Étapes 2 et 4 réussies → voir le fichier → voyant et capteur présents, port de service « À compléter ». Réussir l'étape 3 → fichier identique au corrigé ; le copier → texte identique, sans mention ajoutée. |
| PROJ-001-T06 | TEST-PROJ-001-15 | Clavier, lecteur d'écran, 360 px, « Normale » puis « Très grande ». Étape 1 : atteindre « Contrôleur GPIO » par son titre, sans étiquette ni adresse. Étape 2 : les trois contrôleurs proposés sont visibles. Étape 4 : remplir `reg` → focus inchangé, aucune annonce, valeur présente sous « Extrait complété ». Étape 5 : ligne 21 lue avec son numéro, son texte et son nœud, aucune case sur les lignes vides ; réussir → focus sur le bilan, lu une fois ; « Voir le fichier » → focus sur « Votre production ». « Copier le fichier » → confirmation annoncée une fois ; copie refusée → message lu, texte sélectionnable. Code défilant dans son cadre, page jamais élargie. |
| PROJ-001-T05 | TEST-PROJ-001-16 | Projet en cache, réseau coupé → réussir l'étape 2. Étape 3 commencée, recharger → champs vides, étape 2 toujours réussie. Champ vide, « Vérifier » → signalé, sans vérification. Remplir un champ, « Recommencer » → confirmation ; confirmer → champs vidés. Projet absent du cache → besoin de connexion expliqué, retour proposé. |

## Décisions et hypothèses

**Déjà fixé :** lecture et configuration d'un Device Tree au lancement, sans compilation annoncée
(DEC-002) ; GPIO, UART et I²C sur un DTS annoté, après la leçon 32 (DEC-006) ; prérequis
conseillés (DEC-007) ; 150 points par projet (DEC-021).

**Repris du projet 1 (DEC-025) :** étapes dans n'importe quel ordre, règles des exercices
appliquées aux étapes (DEC-011 et DEC-012), production complétée par le site et identique pour
tous, pas d'épreuve finale distincte.

**Décidé ensuite (DEC-025) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Compléter des champs, sans taper de code, **comme au projet 1** | Le site ne peut pas juger un DTS écrit librement. | Éditeur libre, plus tard (`LAB-002-F02`). |
| Carte inventée, avec des composants réels et documentés | Aucune carte réelle n'est privilégiée ; les *bindings* existent. | Partir d'une Raspberry Pi ou d'une BeagleBone. |
| Même boîtier que le projet 1 | Le contexte est connu ; les deux projets se répondent. | Un autre appareil. |
| Cinq étapes : une lecture avant les trois configurations, une relecture après | L'élève comprend le fichier avant de le modifier. | Une étape par livrable, comme au projet 1. |
| Relecture d'un second boîtier, avec de vrais messages de `dtc` | L'élève réutilise sa méthode sans pouvoir recopier ; il voit ce que l'outil ne détecte pas. | S'arrêter au fichier terminé. |
| Permettre de copier le fichier terminé | L'élève garde une vraie production. | Affichage seul. |

**Revue spécialisée.** Aucun point bloquant. `ela-device-tree` a fait corriger deux phrases
inexactes et signaler l'absence de `pinctrl` ; `ela-pedagogie` a proposé le second boîtier et
l'explication des notions nouvelles ; `ela-projets-guides`, `ela-exigences` et `ela-accessibilite`
ont fait compléter le corrigé, retirer des réponses données trop tôt et préciser la lecture du
code. Ces avis ne valent pas validation humaine.

**Contre-revue transversale.** L'étape 1 montre et évalue explicitement les fichiers
de départ, indépendamment des étapes déjà réussies. Le cas 11 vérifie l'ordre 3, 4,
puis 1 et distingue ces fichiers de la production actuelle.
Profils consultés : `ela-device-tree` et `ela-exigences`.

**Passation.**

- **`EDU-001` :** placer le projet à la fin du parcours Bootloader et Device Tree, après la leçon
  32, sans le compter parmi les leçons ni les exercices.
- **Leçons 29 à 32 :** enseigner l'étiquette, `&nœud { … };`, la valeur qui l'emporte, `status` et
  l'effet de son absence, la polarité d'un GPIO, `aliases` et `stdout-path`, et l'écriture d'une
  adresse après `@`.
- **Avant publication :** passer `dt-validate`, faire relire par un référent Linux humain et
  essayer avec un débutant.

## Sources

Consultées le 26 décembre 2026. *Bindings* de Linux 6.12 :
[pl011](https://github.com/torvalds/linux/blob/v6.12/Documentation/devicetree/bindings/serial/pl011.yaml),
[pl061](https://github.com/torvalds/linux/blob/v6.12/Documentation/devicetree/bindings/gpio/pl061-gpio.yaml),
[designware-i2c](https://github.com/torvalds/linux/blob/v6.12/Documentation/devicetree/bindings/i2c/snps,designware-i2c.yaml),
[gpio-leds](https://github.com/torvalds/linux/blob/v6.12/Documentation/devicetree/bindings/leds/leds-gpio.yaml) et
[lm75](https://github.com/torvalds/linux/blob/v6.12/Documentation/devicetree/bindings/hwmon/lm75.yaml).
Syntaxe, `status`, `aliases` et `chosen` :
[Devicetree Specification 0.4](https://github.com/devicetree-org/devicetree-specification/tree/v0.4/source).

**Suite :** [PROJ-001-F03](PROJ-001-regles-communes.md), règles communes aux projets.
