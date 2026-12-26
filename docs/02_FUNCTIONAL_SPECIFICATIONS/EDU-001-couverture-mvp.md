# EDU-001-F04 — Quelles leçons publier au lancement ?

Phase documentaire 2 · **Proposition à arbitrer (DEC-006)** · Priorité Must · MVP.
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Décisions](../00_PROJECT_AUDIT.md) ·
[Cahier §§4, 14 et 16](../Cahier_de_charge.md) · [Catalogue](EDU-001-catalogue.md).

Les quatre parcours du MVP s'appuient sur les niveaux 0 à 4 du cahier. Ces
niveaux comptent **96 chapitres**, pour un objectif d'au moins **30 leçons**.
Une leçon par chapitre triplerait la rédaction ; ne rien choisir laisserait
croire que tout le programme est couvert. Cette page propose 32 leçons qui
traitent 71 chapitres et reporte explicitement les 25 autres.

**Règle de tri.** Un chapitre entre au lancement s'il aide à suivre un système
de la mise sous tension jusqu'à l'application, et si sa manipulation est
possible dans un navigateur sans faire semblant de compiler ou de mesurer.

## Les 32 leçons

`N2.20` désigne le chapitre 20 du niveau 2 du cahier. « Chapitre » renvoie ici
à ce programme, pas au chapitre du catalogue décrit dans EDU-001 : une leçon
peut en réunir plusieurs. Le numéro de ligne sert à discuter du tableau ; ce
n'est ni un identifiant de leçon ni une clé de progression. Les titres sont
provisoires. Trois types d'activité :

- **Terminal** : manipulation dans le terminal simulé, résultat vérifié.
- **Exercice** : réponse vérifiée par l'application (ordre, association, valeur, ligne à repérer).
- **Lecture** : l'apprenant compare lui-même sa réponse au corrigé.

Chaque leçon suppose les précédentes de son parcours. Entre parcours, quatre
révisions sont conseillées : la leçon 9 avant la 21, la 13 avant la 16 et la
19, la 19 avant la 31.

### Introduction à Linux (niveau 0)

| N° | Leçon | Chapitres | Ce que l'apprenant fait | Type |
| --- | --- | --- | --- | --- |
| 1 | Reconnaître un système embarqué | N0.1, N0.3 | Repère processeur, RAM, stockage, capteurs et interfaces sur la fiche d'un boîtier. | Exercice |
| 2 | Microcontrôleur ou microprocesseur ? | N0.2 | Choisit pour deux produits et justifie. | Lecture |
| 3 | Noyau, GNU, distribution : qui fournit quoi ? | N0.4, N0.7, N0.8 | Associe noyau, bibliothèque C et shell à leur rôle, puis reconnaît la distribution qui les assemble. | Exercice |
| 4 | [Du capteur à l'écran](exemples/lecture-temperature.md) (témoin) | N0.6 | Interprète une valeur et attribue les rôles. | Lecture |
| 5 | Linux de bureau et Linux embarqué | N0.5 | Compare deux inventaires de système. | Lecture |
| 6 | Pourquoi ce programme de PC ne s'exécute-t-il pas sur la carte ? | N0.9, N0.10, N0.11, N0.12 | Associe un binaire à chaque cible (un PC et deux cartes), puis choisit la chaîne de compilation. | Exercice |

### Commandes Linux (niveau 1)

| N° | Leçon | Chapitres | Ce que l'apprenant fait | Type |
| --- | --- | --- | --- | --- |
| 7 | Se repérer dans l'arborescence | N1.2, N1.3, N1.4 | Atteint un répertoire avec `pwd`, `ls` et `cd`. | Terminal |
| 8 | Créer une arborescence | N1.5 | Construit les répertoires et fichiers demandés avec `mkdir` et `touch`. | Terminal |
| 9 | Lire et rechercher | N1.3, N1.5 | Retrouve un réglage avec `cat`, `grep` et `find`. | Terminal |
| 10 | Qui peut lire ce fichier ? | N1.6, N1.7 | Lit les droits avec `ls -l`, utilisateur et groupes étant fournis, puis les corrige avec `chmod`. | Terminal |
| 11 | Processus et signaux | N1.8, N1.17 | Identifie un processus avec `ps`. L'envoi d'un signal est expliqué, pas simulé, et évalué dans le quiz. | Terminal |
| 12 | Lire un premier script | N1.10, N1.11, N1.12 | Prédit la sortie d'un court script fourni, interpréteur indiqué. L'écriture de scripts est reportée. | Exercice |
| 13 | Ce que le noyau laisse voir | N1.13, N1.14, N1.15 | Identifie un périphérique dans des extraits fournis de `/dev`, `/proc` et `/sys`. | Terminal |
| 14 | Retrouver une panne dans un journal | N1.16, N1.18 | Filtre un journal exporté avec `grep` et nomme le service en échec. Le rôle de l'init est évalué dans le quiz. | Terminal |

### Architecture Kernel (niveau 2)

| N° | Leçon | Chapitres | Ce que l'apprenant fait | Type |
| --- | --- | --- | --- | --- |
| 15 | De quel côté de la frontière ? | N2.1, N2.3 | Classe des opérations entre noyau et espace utilisateur. | Exercice |
| 16 | Suivre un appel système | N2.4 | Remet en ordre le trajet d'un `read()` sur un fichier de `/dev` fictif, données déjà disponibles. | Exercice |
| 17 | Processus et ordonnanceur | N2.5, N2.6 | Commente une chronologie fictive. | Lecture |
| 18 | À chaque processus sa mémoire | N2.7, N2.9, N2.10 | Explique pourquoi une même adresse virtuelle peut désigner deux contenus dans deux processus, mais un seul dans deux threads du même processus. | Lecture |
| 19 | Quand le matériel demande l'attention | N2.8 | Repère la ligne utile dans un extrait fictif de `/proc/interrupts`. | Exercice |
| 20 | Intégré au noyau ou en module ? | N2.2, N2.20 | À partir de listes fournies, distingue code intégré, module disponible et module chargé. | Exercice |
| 21 | Lire une configuration du noyau | N2.21, N2.22 | Retrouve une option dans un extrait de `.config`, dit si elle est intégrée, en module ou absente, puis la relie à sa déclaration Kconfig. La ligne Kbuild est montrée en exemple, sans être évaluée. | Terminal |

### Bootloader et Device Tree (niveaux 3 et 4, plus N2.24)

| N° | Leçon | Chapitres | Ce que l'apprenant fait | Type |
| --- | --- | --- | --- | --- |
| 22 | De la mise sous tension au noyau | N3.1, N3.2, N3.3 | Remet en ordre les étapes d'un exemple de carte. Le SPL, vu à la leçon suivante, y est déjà placé. | Exercice |
| 23 | Pourquoi un SPL avant U-Boot sur certaines cartes ? | N3.4, N3.5, N3.6 | Explique pourquoi U-Boot complet attend l'initialisation de la RAM externe. | Lecture |
| 24 | Charger le noyau et le Device Tree | N2.24, N3.7, N3.8 | Identifie ce que reçoit le noyau : ligne de commande, Device Tree, initramfs éventuel. Chaque terme est défini en une phrase, puis détaillé dans les leçons 25, 26 et 28. | Exercice |
| 25 | Lire la ligne de commande du noyau | N3.9, N3.10 | Repère `console=` et `root=`, puis associe chacun à son effet ; « système racine » est défini en une phrase. | Exercice |
| 26 | Du noyau à la première application | N3.11, N3.12, N3.13, N3.14 | Distingue initramfs, système racine et init. | Lecture |
| 27 | Le système ne démarre plus | N3.15 | Nomme la dernière étape attestée par le journal, puis choisit la vérification suivante. | Exercice |
| 28 | À quoi sert un Device Tree ? | N4.1, N4.2, N4.5, N4.6 | Associe source DTS, binaire DTB et noyau à leur rôle. | Exercice |
| 29 | Lire la syntaxe d'un DTS | N4.3, N4.4, N4.8 | Repère nœud, propriété, valeur et référence à un autre nœud, comme `&gpio0`, ainsi qu'un nœud complété par `&uart0 { … };`. | Exercice |
| 30 | Du nœud au pilote | N4.9, N4.10, N4.23 | Trouve le pilote avec `compatible`, puis l'adresse avec `reg`, lu selon le nœud parent. Découvre le *binding*, le document qui décrit les propriétés attendues. | Exercice |
| 31 | Interruptions et GPIO dans un DTS | N4.12, N4.15 | Complète un nœud à partir d'un schéma de câblage et d'un extrait de binding. | Exercice |
| 32 | Décrire un composant I²C, activer un port série | N4.17, N4.19 | Corrige deux nœuds, dont `status`, et choisit la source qui justifie chaque valeur. | Exercice |

Le §7.2 du cahier place le Device Tree après le noyau dans la séquence de
démarrage. Les leçons 24 et 28 le présentent comme une **donnée chargée en
mémoire avant le lancement du noyau et transmise à celui-ci**, pas comme une
étape qui s'exécute.

## Les chapitres reportés

Reporter n'est pas supprimer : ces chapitres restent au programme.

| Chapitres | Pourquoi pas au lancement | Où les reprendre |
| --- | --- | --- |
| N1.1, N1.9 : installer une distribution, gérer les paquets | Demandent un système Linux complet ; les paquets dépendent de la distribution. | Renvoi vers une documentation officielle, puis labos ultérieurs. |
| N2.11, N2.12 : caches, signaux côté noyau | Approfondissements ; le signal est déjà vu côté utilisateur en leçon 11. | Version suivante du parcours Kernel. |
| N2.13 à N2.19 : synchronisation, files d'attente, timers, RCU | Se pratiquent surtout en écrivant du code noyau. | Avant les pilotes caractères (N6.9). |
| N2.23, N4.7 : compiler un noyau, compiler un DTS | Compilation réelle, exclue du MVP (DEC-001, DEC-002). | LAB-003-F05. |
| N3.16, N3.17, N3.18 : démarrage sécurisé, mise à jour du bootloader | Une erreur peut rendre une carte inutilisable ; à traiter avec la récupération. | Avec le niveau 12. |
| N4.11, N4.13, N4.14, N4.16, N4.18, N4.20, N4.21, N4.22, N4.24 : autres propriétés, bus et overlays, débogage | Dépendent de la carte. Quand un nœud contient `ranges`, `clocks` ou `pinctrl`, les leçons 30 à 32 et le projet les fournissent déjà annotés. | Version suivante du parcours Device Tree. |

## Volumes, modules et projets

| Élément | Minimum du cahier §16 | Proposition |
| --- | --- | --- |
| Leçons | 30 | 32 |
| Quiz | 20 | 32, un par leçon (cahier §5.3) |
| Exercices interactifs, c'est-à-dire vérifiés par l'application | 15 | 25 : 8 Terminal et 17 Exercice |
| Modules | 4 | 5 : leçons 1–6, 7–14, 15–21, 22–27 et 28–32 |
| Projets | 2 | 2 |

- **Projet « découverte d'un système »**, après la leçon 14 : schéma, arborescence, processus et périphériques d'un système fictif fourni.
- **Projet « lire et configurer un Device Tree »**, après la leçon 32 : GPIO, UART et I²C sur un DTS annoté, sans compilation annoncée. Les DTS fournis sont contrôlés par l'auteur avant publication, avec `dtc` et `dt-validate`, ou `dtbs_check` dans l'arbre du noyau.

La marge est de **deux leçons** : au-delà, tout retrait doit être remplacé, ou
DEC-002 révisée.

**Effet sur le terminal (LAB-001).** Les leçons utilisent dix des onze
commandes citées au §7.1 du cahier. Aucune n'emploie `ip`, reportée avec les
réseaux du niveau 7. À confirmer en spécifiant `LAB-001-F02`.

**Effet sur la leçon témoin.** Placée en quatrième position, elle peut
conseiller la leçon 3, qui définit le noyau. Son quiz ne compte qu'une question
et n'évalue pas l'interprétation de la valeur : le compléter avec `EDU-002-F02`
si la règle des trois questions (DEC-009) est retenue, et avant de rédiger
d'autres leçons sur ce modèle.

## Recette future

Ces cas portent sur `EDU-001-F04` / `EDU-001-US01`.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| EDU-001-T06 : contrôler les volumes de lancement | TEST-EDU-001-06 | 29 leçons publiées et une en brouillon, autres volumes atteints → demander la publication du MVP → refus indiquant qu'il manque une leçon ; le brouillon n'est pas compté. Même refus avec 30 leçons mais 14 exercices vérifiés. |
| EDU-001-T07 : contrôler la couverture annoncée | TEST-EDU-001-07 | Retirer N4.11 du tableau des reports → contrôler cette page → N4.11 est nommé comme ni traité ni reporté. |

**À arbitrer par le mainteneur :** la liste et l'ordre des leçons, les reports
et le découpage en modules. L'ordre et les durées restent à éprouver avec un
débutant. Tant que DEC-006 n'est pas acceptée, seule la leçon témoin sert de
modèle ; ne pas rédiger les autres en série.
