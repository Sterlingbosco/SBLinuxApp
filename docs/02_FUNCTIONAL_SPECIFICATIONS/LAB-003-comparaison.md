# LAB-003-F04 — Où pratiquer : site, ordinateur, serveur ou carte ?

**Règles acceptées (DEC-052), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§3.3 et 7.7](../Cahier_de_charge.md) · [Compilation réelle](LAB-003-compilation.md) ·
[Sécurité](../../SECURITY.md).

**LAB-003-US04.** En tant qu'apprenant, je veux savoir ce que chaque environnement permet vraiment, pour choisir le
bon et ne pas prendre une simulation pour une carte.

**Prérequis.** Aucun.
**Déclencheur.** Le lien « Où pratiquer ? », près d'un exercice ou dans une leçon.
**Données.** Un tableau rédigé, daté et relu. Rien n'est enregistré.

**Périmètre.** Une page d'aide pour l'élève et un avis pour le mainteneur sur ce que le projet devrait proposer.
Rien n'est installé ni lancé ici.

## Un exemple

Malik veut essayer une application ARM. La simulation du site ne l'exécutera pas. La page lui conseille QEMU sur
son ordinateur, puis précise : « Cela ne prouvera pas que votre application marche avec le capteur de votre
carte. »

## La comparaison

| Environnement | Ce qu'il faut | Ce qui est réel | Ce qu'on peut y apprendre | Ce qu'il ne prouve pas |
| --- | --- | --- | --- | --- |
| **Simulation du site** | Un navigateur ; hors ligne après une première visite | Rien : les réponses sont préparées | Raisonner, lire, se tromper sans risque | Qu'une commande se comporte ainsi partout |
| **Linux émulé dans le navigateur** | Un navigateur récent et un gros téléchargement ; pas proposé | Un vrai système, sur un processeur émulé | Un vrai terminal | Le matériel et les vraies vitesses ; l'ARM, selon l'émulateur |
| **QEMU sur l'ordinateur de l'élève** | Un ordinateur, de la place disque ; gratuit | Noyau et programmes ARM, sur une machine émulée | Démarrer, compiler, charger un module | Les broches, les capteurs et les délais d'une vraie carte |
| **Laboratoire distant isolé** | Une connexion ; coût pour le projet ; pas proposé | Compilation ou machine virtuelle sur un serveur | Compiler sans rien installer | Le matériel réel ; demande un service à exploiter |
| **Vraie carte** | L'achat d'une carte et de ses accessoires | Tout | Démarrage, signaux, capteurs, délais | Qu'une autre carte ferait de même |

Chaque activité porte une seule mention, avant la première action : « Simulation », « Sur votre ordinateur »,
« Exécution isolée » ou « Matériel réel ». Changer d'environnement ne transforme pas une réussite passée.

## Avis pour le projet

| Solution | Avis proposé | Raison principale |
| --- | --- | --- |
| Simulation | **Garder** | Marche dans le navigateur, hors ligne après une première visite, sans risque. |
| Guide QEMU chez l'élève | **Proposer d'abord** (`F05`) | Vraie architecture ARM, sans serveur à payer. |
| Linux dans le navigateur | **À essayer plus tard** | Poids, ARM et licences à vérifier. |
| Laboratoire distant | **Pas maintenant** | Isolation, budget et responsable manquent. |
| Carte réelle | **Guides seulement** | Le modèle de carte change tout. |

### Linux dans le navigateur : ce qu'il faut vérifier

L'exemple étudié est v86. Il imite un processeur x86 et sa documentation indique que les noyaux 64 bits ne sont pas
pris en charge. Il ne convient donc pas à un exercice ARM ou à une image de carte ARM.

Avant tout essai, il faut répondre à ces questions :

1. L'émulateur choisi sait-il imiter la bonne architecture ?
2. L'image tient-elle dans un poids acceptable sur téléphone, et dans la limite de 1 Go d'un site GitHub Pages ? Le
   trafic conseillé est de 100 Go par mois : une image de 50 Mo ouverte 2 000 fois l'atteint.
3. A-t-il besoin de mémoire partagée entre tâches ? Le navigateur exige alors deux en-têtes de réponse que GitHub
   Pages ne permet pas de régler directement.
4. Peut-on fournir le code source des programmes GPL contenus dans l'image (`OSS-001-F01`) ?
5. La machine émulée est-elle sans réseau par défaut, et sans relais d'un autre site ? Un relais verrait l'adresse
   des élèves.

### Laboratoire distant : ce qui interdit d'ouvrir

Un conteneur partage le noyau de son serveur. Pour du code envoyé par des inconnus, cette séparation seule ne
suffit pas dans ce projet : il faut au moins une machine virtuelle jetable par essai. QEMU sans virtualisation
matérielle ne convient pas non plus comme barrière : sa documentation dit de ne pas compter dessus pour isoler. Les
conditions d'ouverture complètes sont dans `F05`.

## Règles de la page

- **Chaque ligne a une date et une source.** Relue deux fois par an avec les ressources (DEC-029).
- **Le conseil part du besoin :** « Je veux comprendre », « Je veux compiler », « J'ai une carte ». Pas de
  questionnaire ni de donnée gardée.
- **Aucun environnement n'est présenté comme meilleur.** Débuter sans matériel reste normal.
- **Si un environnement n'est pas proposé,** la page le dit : « Pas disponible sur ce site. » Pas de bouton inactif
  ni de date promise.
- **Hors connexion,** la page se lit ; les liens externes disent « Connexion nécessaire ».

**Lecteur d'écran et petit écran.** À 360 px, chaque environnement devient une section avec les quatre mêmes
sous-titres. Aucune information ne dépend d'une icône.

## Traçabilité et recette future

`LAB-003` → `LAB-003-F04` → `LAB-003-US04` (T10, T11). Cahier §§3.3 et 7.7. **Aucun de ces essais n'est encore
exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| LAB-003-T10 : aider à choisir | TEST-LAB-003-19 | Cinq débutants, trois besoins → lire → chacun choisit un environnement adapté et dit une chose qu'il ne prouve pas. |
| LAB-003-T10 | TEST-LAB-003-20 | Lecteur d'écran, 360 px, hors connexion → lire et suivre un conseil → mêmes informations que le tableau. Environnement non proposé → dit clairement, aucun bouton mort. Chaque activité → une seule des quatre mentions, avant la première action. |
| LAB-003-T11 : tenir l'avis à jour | TEST-LAB-003-21 | Ligne sans date ou sans source → contrôle du contenu refusé. Documentation de v86 ou limites de Pages changées → avis revu et daté. |
| LAB-003-T11 | TEST-LAB-003-22 | Essai d'un émulateur proposé → poids, temps d'ouverture sur téléphone, architecture, en-têtes, licences et réseau notés → décision écrite avant toute publication. |

## Décisions et hypothèses

**Déjà fixé :** trois mentions distinctes (cahier §3.3) ; site statique au lancement (DEC-001) ; exécution réelle
refusée sans isolation validée (WBS).

**Accepté ensuite (DEC-052) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Quatrième mention, « Sur votre ordinateur », **ce qui complète le cahier §3.3** | Un TP local n'est pas isolé par le site. | Le ranger sous « Exécution isolée ». |
| Page « Où pratiquer ? » et son lien, **ce qui complète DEC-030, DEC-032 et DEC-034** | Lisible partout, même hors connexion. | Une section des ressources. |
| Guide QEMU avant tout service | Vraie pratique, sans serveur. | Laboratoire distant d'abord. |
| Linux dans le navigateur : essai mesuré seulement | Trop d'inconnues pour promettre. | L'intégrer dès la version suivante. |
| Machine virtuelle jetable au minimum pour du code envoyé | Un conteneur partage le noyau du serveur. | Conteneurs renforcés. |
| Avis et tableau dans le même document | Une seule source à tenir à jour. | Une décision d'architecture séparée. |

## Passation

- **Phase documentaire 4 (architecture) :** reprendre cet avis si un service distant est envisagé.
- **`CORE-001-F01` et `F03`, `UI-001-F01` :** adresse, cache et lien de la page, au moment de développer ce lot.
- **`EDU-001-F03` :** relecture de cette page deux fois par an.

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-exigences`, `ela-environnements-labs` | **Bloquant :** les mentions ne prévoyaient pas un TP fait chez l'élève. | Quatrième mention, soumise à accord. |
| `ela-environnements-labs` | Ni besoin ni coût dans le tableau. | Colonne ajoutée. |
| `ela-securite-plateforme` | Relais réseau d'un émulateur oublié. | Question ajoutée. |

Contre-relecture favorable des profils cités. Dernières retouches reprises de leurs textes, sans nouvelle
relecture.

**Suite :** `LAB-003-F05`, compilation réelle.

## Sources

Lues le 27 décembre 2026 : [v86](https://github.com/copy/v86) ; [limites de GitHub
Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) ; [mémoire partagée,
MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer) ;
[sécurité de QEMU](https://www.qemu.org/docs/master/system/security.html) ; [sécurité de
Docker](https://docs.docker.com/engine/security/).
