# LAB-003 — Frontières techniques des laboratoires futurs

Phase documentaire 6 · **Proposition de réalisation, rien n'est développé** · Après le lancement.
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Audit, DEC-052 et DEC-054](../00_PROJECT_AUDIT.md) ·
[Architecture](../04_ARCHITECTURE/architecture-du-code.md).

**Acteurs.** L'apprenant distingue raisonner sur une simulation et exécuter un programme. L'auteur fournit une
fiche et ses preuves ; le mainteneur décide séparément d'une éventuelle ouverture de service.
**Prérequis.** Ceux de chaque fiche ; Linux local pour les TP, pas pour les simulations.
**Déclencheur.** Ouvrir une activité proposée par une leçon ou un projet, après développement du lot concerné.
**Résultat observable.** Effet simulé expliqué ou réponse de TP vérifiée, avec l'environnement annoncé.
Un journal affiché n'est pas une preuve qu'un programme a tourné sur la machine de l'élève.

Ce contrat complète, sans remplacer, les cinq fiches acceptées :
[F01 noyau](../02_FUNCTIONAL_SPECIFICATIONS/LAB-003-noyau.md),
[F02 pilotes](../02_FUNCTIONAL_SPECIFICATIONS/LAB-003-pilotes.md),
[F03 réseau](../02_FUNCTIONAL_SPECIFICATIONS/LAB-003-reseau.md),
[F04 comparaison](../02_FUNCTIONAL_SPECIFICATIONS/LAB-003-comparaison.md) et
[F05 compilation](../02_FUNCTIONAL_SPECIFICATIONS/LAB-003-compilation.md).
L'[exploitation OPS-001-F04](../02_FUNCTIONAL_SPECIFICATIONS/OPS-001-exploitation.md) impose en plus ses conditions
avant un service. Aucun lot `LAB-003` n'entre dans le MVP et aucune infrastructure n'est autorisée par ce document.

## 1. Quatre environnements, pas quatre noms pour la même chose

Chaque activité porte avant sa première action une seule des mentions de DEC-052 :

| Mention | Où agit-on ? | Ce que le site vérifie | Frontière à conserver |
| --- | --- | --- | --- |
| Simulation | Règles et état fictif dans le navigateur | Choix, valeurs, état et résultat du modèle | Aucun code C, Kconfig ou paquet réseau n'est exécuté |
| Sur votre ordinateur | Commandes lancées volontairement par l'élève, Linux ou QEMU local | Sa réponse au TP, pas son ordinateur | Le site ne reçoit aucun fichier, capture ou journal ; copier n'exécute rien |
| Exécution isolée | Futur laboratoire distant, s'il est autorisé | Résultat technique de l'essai et critères pédagogiques distincts | Service séparé des pages et des comptes, conditions complètes avant ouverture |
| Matériel réel | Carte et accessoires de l'élève, selon un guide dédié | Ce que le guide permet réellement d'observer | Pas de preuve de broche, capteur ou délai réel tirée d'un essai QEMU |

« Linux dans le navigateur » reste une option à étudier, pas une cinquième mention ni un service disponible.
Il faudra définir ses capacités et sa mention sans présenter un vrai noyau émulé comme les réponses préparées
de la simulation. L'avis F04 n'est pas une recommandation d'installer v86 pour les exercices ARM.

La page « Où pratiquer ? » reste un tableau éditorial daté, sans questionnaire ni donnée personnelle à garder.
Un environnement non proposé est nommé comme tel, sans bouton inactif ni date promise.

## 2. Simulations : mêmes frontières que les exercices du site

**Proposition technique.** Réutiliser le contrôleur d'exercice et les formes de réponse existantes ; garder des
règles de domaine séparées plutôt qu'un moteur universel de noyau, de C et de réseau.
La fabrication contrôle la fiche ; l'activité relie les contrôles à une fonction pure ; les données enregistrent
une réussite seulement. Les règles ne connaissent ni DOM, stockage, heure, réseau ni système de l'appareil.

| Domaine | Entrées du modèle | État et résultat rendus | Ce qui reste hors modèle |
| --- | --- | --- | --- |
| F01 | Six options au plus, types et relations autorisés, choix de l'élève ; relevés pour les autres formes | Valeurs effectives et raisons, `.config` illustratif ou bilan de réponse | Parseur Kconfig libre, menu complet, noyau construit ou chargé |
| F02 | Identifiants des lignes proposées, une ou deux places, taille choisie et action | Trace préparée des appels, état fictif d'ouverture/chargement, valeurs de retour | Compilation, interpréteur C, accès mémoire ou module réel |
| F03 | Topologie fictive, liens et services, adresses/préfixes/routes, action TCP ou UDP | Parcours aller/retour par étapes, champs de trame et première cause rencontrée | Socket, scan, DNS ou paquet à l'adresse saisie ; pile réseau complète |

Les textes Kconfig/C sont des extraits à lire, jamais du code actif contenu dans une fiche.
Les résultats préparés de F02 couvrent chaque combinaison proposée, comme sa publication l'exige.
Une combinaison manquante ou un modèle incapable de produire un résultat est un défaut technique :
travail conservé, vérification impossible, aucune fausse note ni réussite.

### Noyau : séparer choix souhaités et valeurs effectives

Garder le choix de l'élève séparé de la valeur limitée par une dépendance. Baisser puis remonter le bus doit
restaurer son choix comme F01 le prévoit, sans effacer cette intention lors du recalcul.
Types `bool` et `tristate`, bornes de `depends on` et effet de `select` restent ceux de la fiche :
ne pas transformer `select` en une vérification des dépendances de la cible.
L'explication et les lignes `.config` suivent la valeur effective et la visibilité, pas le seul choix mémorisé.

Le contrôle de publication compare les cas de la fiche à `conf` de Linux 6.12, avec le support des modules
prévu dans F01. Une règle non représentable par ce petit modèle demande une correction de la fiche ou un
arbitrage, pas un résultat Kconfig inventé. Lire un `.config` ne prouve ni le noyau en cours ni un module chargé.

### Pilotes : résultat préparé, pas réussite déduite d'une jolie trace

« Lire avec `cat` » consulte le résultat du choix courant, sans transmettre de réussite.
La vérification porte sur les choix et critères actuels ; une ancienne trace n'est pas une preuve d'un choix
modifié ensuite. Les traces gardent le contexte de l'état qui les a produites.
Trois lectures au plus pour un choix qui boucle ; pas de boucle C lancée en arrière-plan.

Les jeux de preuves distinguent notamment le bon avancement de position de celui qui semble correct avec
`cat` mais échoue par lectures partielles. Le code fourni conserve les hypothèses de F02, dont
`.owner = THIS_MODULE` pour le refus de retrait quand un fichier est ouvert.
Les choix dangereux ne sont pas exécutés pour fabriquer une preuve : ils sont relus humainement comme F02 le demande.

### Réseau : une adresse saisie n'est jamais une destination de requête

Le moteur manipule seulement les machines de la fiche. Aucun `fetch`, WebSocket, relais ou accès système n'est
construit à partir d'une adresse de l'exercice, même si elle est réelle. Les chargements normaux des fichiers du
site sont distincts du trafic simulé.
Les formes et limites F03 s'appliquent : IPv4, ARP, TCP, UDP et ICMP utiles ; pas de VLAN, CAN ou Wi-Fi ajoutés.
Les commandes Linux équivalentes sont du texte à lire : `ip` n'est pas ajouté au terminal du MVP.
La fiche nomme le service applicatif fictif derrière le port, sans confondre les couches : un port 8080
n'implique pas HTTP. Un protocole applicatif étudié doit être explicite ; cela n'ajoute pas un serveur HTTP au modèle.

Valider les champs avant de calculer : adresses, préfixes admis par l'exercice, passerelle joignable sur le lien,
doublons. Conserver la saisie si elle est invalide. Le calcul regarde les routes aller **et** retour et rend la
première cause expliquée, sans présenter une attente simulée comme une durée mesurée.
Le parcours est borné par le modèle de la fiche ; une situation non prise en charge est signalée comme limite
technique, pas assimilée arbitrairement à un refus TCP ou à une perte UDP.

## 3. TP locaux : publication d'un guide, pas télécommande

Les premiers TP de F05 restent le Device Tree, l'application ARM et le module dans QEMU.
Le choix exact des versions et la commande de lancement viennent d'un essai réel à consigner, pas de ce contrat.
Pas de téléchargement, d'installation, de binaire ni de commande exécutable ajoutés au dépôt ici.

| Élément du guide à préparer | Preuve et limite |
| --- | --- |
| Hôte, cible, outils et versions | Identifier où tourne le compilateur et où tourne le résultat ; distinguer architecture, ABI, chargeur et bibliothèques |
| Fichiers et image fournis | Sources, licences, façon de reconstruire, poids, provenance et vérification d'intégrité selon F05 ; lieu de téléchargement décidé |
| Départ reproductible | Système/processeur hôte, date, versions essayées et ressources mesurées ; pas de promesse de durée ou compatibilité non essayée |
| Module | Construction pour le noyau exact de l'image QEMU, pas celui de l'hôte ; sources, `.config` et `Module.symvers` préparés comme F05 |
| Transport des fichiers | Méthode essayée par petite image disque en lecture seule, sans dossier partagé ni port ouvert ; aucun disque physique ciblé |
| Réponse du TP | Valeur stable aux variantes admises, sans chemin personnel ; réponse vérifiée, jamais attestation d'exécution ou certification |

Le guide précise le contexte avant chaque commande. Une commande de copie reste distincte du lancement d'un
programme. Aucun module d'exemple n'est chargé sur l'ordinateur de travail ; l'essai se fait dans la machine QEMU
annoncée. QEMU local, notamment avec émulation logicielle ARM, n'est pas présenté comme une barrière contre du
code inconnu : les fichiers utilisés sont ceux relus du TP et le code de l'élève.
Les consignes sans `sudo`, sans partage et sans port de F05 restent entières.

La liaison statique d'abord et les indices de diagnostic dynamique restent ceux de F05.
Le site n'interprète pas une réponse fausse comme une preuve de machine mal réglée. L'élève voit ce qui est essayé,
ce qui ne l'est pas, et la simulation proche s'il ne peut pas pratiquer sur Linux.
Le guide gardé peut se lire hors ligne ; une image ou un outil absent exige une connexion, sans prétendre que
le cache du cours contient un environnement exécutable.
Les [règles communes de composants et de focus](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-composants-focus.md)
s'appliquent aussi aux guides : clavier, lecteur d'écran, texte agrandi et reflow à 320 CSS px/zoom,
en complément du cas 360 px des fiches LAB-003. Ce n'est pas un nouveau seuil propre aux TP.

## 4. Réussites, versions et données : ne pas étendre le format MVP en silence

F01/F02/F03 restent des exercices vérifiés : **20 points**, une fois, selon DEC-021/052.
Un TP de F05 est une autre nature de réussite : **40 points**, une fois ; il ne devient jamais obligatoire pour
terminer une leçon. Lire une trace, parcourir des étapes ou compiler sans la vérification prévue ne crée pas
automatiquement une réussite pédagogique.

Le [modèle de données](../05_DATA_MODEL/modele-de-donnees.md) ne stocke pas encore les TP.
Avant leur activation, définir et vérifier ensemble nature, identifiant stable, version, unicité et dates de
réussite, lecture/écriture, migrations, export/import, calcul des points et historique.
Garder les acquis et leurs points après retrait du TP. La participation d'un TP à la régularité reste à arbitrer
avec les documents concernés, pas déduite du mot « apprentissage ».
Une ancienne page ne doit pas écrire dans un format qu'elle ne comprend pas ; un import ne doit pas jeter un
acquis TP inconnu pour redevenir lisible.

Ce travail s'ajoute aux extensions des critères pour F01/F02 et pour l'état d'un réseau en F03.
Ne pas forcer ces états dans les fichiers du terminal simulé ni y enregistrer du code ou des trames personnelles.
Les essais en cours restent isolés par activité et onglet, sans export de leurs saisies ; rechargement, indices,
corrigé et réussite en attente suivent EDU-002 et les garanties déjà acceptées.

## 5. Service distant : deux accords nécessaires, aucune ouverture ici

Un service n'est pas la prochaine dépendance technique des simulations ou des guides locaux.
Il faut d'abord les trois réponses positives documentées d'OPS-001-F04 : besoin réel non couvert localement,
responsable et remplaçant, financement et réserve. Ensuite les conditions d'ouverture OPS, **et** les quatorze
preuves F05, sont cumulatives. Une preuve manquante interdit l'ouverture selon DEC-052/054.

**Architecture de frontière, si elle est autorisée ultérieurement :**

```text
Pages de cours statiques et progression locale
             |
       demande explicite
             v
Admission du laboratoire, distincte des comptes
             |
             v
VM jetable par essai, virtualisation matérielle
  [émulation ARM éventuelle à l'intérieur]
             |
       résultat limité et contrôlé
             v
Affichage comme texte ; vérification pédagogique distincte
```

Le laboratoire n'a ni les sessions ni les secrets du service de comptes : compte d'hébergement, réseau et adresse
séparés selon OPS. L'identification et l'admission propres au laboratoire restent à concevoir ; ne pas transmettre
la session du compte comme raccourci ni inventer ici une API, des jetons ou un fournisseur.
Le noyau d'un conteneur partagé n'est pas la barrière acceptée. L'émulation ARM à l'intérieur n'est pas cette
barrière non plus : c'est la VM extérieure avec virtualisation matérielle qui répond au minimum de F05.

| Frontière à prouver avant ouverture | Référence à satisfaire, pas configuration livrée |
| --- | --- |
| Essais et accès séparés | VM neuve, disparition des fichiers, refus d'accès à un autre essai, au serveur et aux comptes |
| Ressources et sortie | Quotas CPU/mémoire/disque/processus/durée, inactivité, fréquence et budget ; résultat traité comme dangereux |
| Aucun réseau ni secret dans la VM | Refus des sorties et adresses internes, images préparées ; pas de téléchargement libre depuis le code soumis |
| Cycle de vie exploitable | Images et isolation à jour, surveillance et alertes essayées, destruction, durée de garde annoncée et effacement |
| Contrôle et arrêt | Revue extérieure, nouvelle vérification après changement important, arrêt d'urgence et dégradation sans toucher aux cours |

Le serveur de contrôle et sa surveillance sont distincts du réseau interdit à la VM ; ne pas accorder une sortie
Internet à la charge de travail pour simplifier l'exploitation.
Journaux et fichiers produits ne deviennent jamais du HTML actif ou un programme ouvert par le site.
Les durées courtes des artefacts d'essai F05 sont à décider séparément des journaux techniques d'OPS (30 jours,
adresses réseau 7 jours) ; ne pas sauvegarder les disques jetables comme des comptes.
Une fermeture ou un plafond atteint garde les cours accessibles ; l'arrêt du laboratoire ne supprime pas la
progression locale. Pas de reprise automatique d'une exécution abandonnée.

Fournisseur, chiffres des quotas, technologies, protocole et budget restent ouverts. Leur sélection et les
épreuves d'isolation appartiennent à un futur lot autorisé, jamais à un essai sur l'infrastructure de production.

## 6. Traçabilité et preuves futures

`LAB-003` → F01 à F05 → US01 à US05 ; les fiches définissent `TEST-LAB-003-01` à `TEST-LAB-003-29`.
Les preuves P01 à P10 suivantes sont locales à ce contrat, proposées et **non exécutées**.
Les tâches techniques T15 à T19 sont elles aussi proposées sous `LAB-003-F01` à `F05` ; elles prolongent
T01 à T14 des fiches et seront confirmées dans le plan de développement, sans nouvelle fonctionnalité WBS.

| Tâche future | Preuve : état initial → action → résultat attendu | Référence |
| --- | --- | --- |
| LAB-003-T15 : séparer les états et règles | P01 : choix capteur à `y`, bus baissé puis remonté → valeurs effectives et choix souhaité distingués, choix restauré ; comparer les cas à `conf` 6.12 → lignes et raisons prévues, aucune compilation navigateur | F01 ; TEST-LAB-003-01 et TEST-LAB-003-02 |
| LAB-003-T15 | P02 : deux lignes qui semblent justes avec `cat`, puis lecture partielle ; combinaison absente → effet distinct préparé pour chaque cas, au plus trois lectures, défaut de fiche sans fausse réussite ; aucun C exécuté dans le site | F02 ; TEST-LAB-003-06 et TEST-LAB-003-09 |
| LAB-003-T16 : borner le réseau fictif | P03 : route aller puis retour manquantes, port TCP fermé et UDP sans retour → causes et traces F03, pas de durée réelle ; adresse réelle saisie → aucune requête vers cette adresse | F03 ; TEST-LAB-003-12, TEST-LAB-003-13 et TEST-LAB-003-17 |
| LAB-003-T16 | P04 : préfixe invalide, passerelle hors lien, adresse doublée → saisie conservée, champ expliqué, pas d'envoi ; modèle incomplet → défaut technique, pas « ordinateur en panne » | F03 ; TEST-LAB-003-14 |
| LAB-003-T17 : préparer la pratique locale | P05 : TP sans essai réel, version, provenance ou reconstruction → publication refusée ; guide complet essayé sur système annoncé → rapport daté, module uniquement dans QEMU, pas d'installation lancée par la page | F05 ; TEST-LAB-003-23 et TEST-LAB-003-25 |
| LAB-003-T17 | P06 : téléphone, hors ligne, clavier/lecteur d'écran, 360 px puis 320 CSS px et zoom → guide compréhensible, simulation de repli, commande copiable sans exécution ; téléchargement manquant annoncé, leçon terminable sans TP | F04/F05 ; TEST-LAB-003-20 et TEST-LAB-003-27 |
| LAB-003-T18 : faire évoluer les acquis | P07 : exercice simulé puis TP réussi deux fois, export/import puis retrait → 20/40 points selon nature, une seule attribution par activité, acquis conservés ; ancien format et ancienne page → migration/protection avant écriture | F05 ; TEST-LAB-003-26 |
| LAB-003-T18 | P08 : saisie ou trace visible puis redémarrage, corrigé ou stockage refusé → comportement EDU-002, pas de fichiers système exportés ; lecture/essai sans vérification → aucun acquis inventé | F01/F02/F03 ; TEST-LAB-003-04 et TEST-LAB-003-09 |
| LAB-003-T19 : refuser une ouverture incomplète | P09 : retirer une preuve F05 ou OPS, dont besoin/remplaçant/budget/admission distincte → demande d'ouverture refusée, manque nommé ; guides locaux non bloqués par l'absence de serveur | F05/OPS ; TEST-LAB-003-28 et TEST-OPS-001-31 |
| LAB-003-T19 | P10 : uniquement dans un futur environnement d'essai autorisé, avec données fictives → vérifier séparation d'essais, quotas, absence de réseau/secret, résultats texte, effacement, alerte et arrêt → rapport, corrections et relecture extérieure avant décision ; cours et progression indépendants | F05/OPS ; TEST-LAB-003-29 et TEST-OPS-001-32 |

Les références techniques restent celles des fiches : Linux 6.12 pour noyau/pilotes, RFC et manuels réseau cités
dans F03 ; versions QEMU, compilateur et outils à fixer par l'essai F05.
Les pages de documentation variables de QEMU, v86 ou Pages seront revues et datées avant une recommandation.
Aucune vérification nouvelle de version externe, compilation, session QEMU, capture réseau, provision de VM
ou mesure de performance n'est revendiquée pour ce lot.

## 7. Arbitrages, relectures et passation

**Propositions de réalisation :** contrôleur d'exercice réutilisé avec règles séparées, états de simulation
distincts des fichiers du terminal, frontière d'admission du laboratoire indépendante du compte.
Ces propositions n'élisent aucun moteur, fournisseur ou nouveau format de progression. Les conditions de
non-ouverture, les mentions et les barèmes viennent déjà de DEC-052/054, pas d'une précaution ajoutée ici.

À préciser lors des lots correspondants : formats des trois fiches, limites et parcours du modèle réseau,
preuve de chaque combinaison pilote, schéma/migrations TP, mesures des guides et admission du service.
Ne pas livrer de champ vide, d'API factice ou de moteur générique pour anticiper ces travaux.
**Relectures :** six lectures croisées et contre-relectures ciblées, sans réserve bloquante restante.

| Mandats consultés | Constats et traitement |
| --- | --- |
| `ela-noyau` | Choix souhaités/effectifs, limites du petit modèle et comparaison future à `conf` conformes à F01 ; avis favorable. |
| `ela-pilotes` | Traces préparées, lectures partielles, module dans QEMU et absence de preuve réelle relus ; contre-relecture favorable. Le pilote de plateforme n'est pas ajouté au périmètre accepté du premier exemple caractère. |
| `ela-reseaux-embarques` | Distinction du service applicatif et du port explicitée, sans déduire HTTP ni élargir le modèle ; traitement confirmé en contre-relecture. L'extension des critères réseau par DEC-052 est déjà acceptée, pas à soumettre une seconde fois. |
| `ela-environnements-labs`, `ela-toolchains` | Mentions, pratique locale avant serveur, hôte/cible, construction du module et barrière distante distincte de l'émulation ARM conformes ; avis favorable. |
| `ela-exploitation`, `ela-securite-plateforme`, `ela-architecture` | Conditions cumulatives F05/OPS, séparation des comptes, durées de garde et arrêt indépendants des cours relus ; aucune ouverture ni technologie choisie. Avis favorable. |
| `ela-donnees`, `ela-exercices`, `ela-accessibilite`, `ela-recompenses` | Barèmes et futur format TP cohérents. Reflow 320 CSS px relié aux règles communes et tâches T15 à T19 explicitement proposées ; contre-relecture favorable. |

Ces avis ne valent pas validation humaine. Les dix preuves locales restent non exécutées ; relectures humaines,
mesures des guides, essais des fiches et preuves d'isolation restent à faire dans leurs lots autorisés.

**Base :** `f08e00a`, après les contrats locaux terminal et illustrations, non publiés. Une future PR devra garder
ce découpage et cibler la branche précédente tant que les lots antérieurs ne sont pas intégrés.
**Sortie du cadrage de phase 6 :** contrats MVP `LAB-001/002`, limites et conditions après lancement `LAB-003`
documentés comme propositions ; ni simulateurs ni isolation validés. Le modèle de données et les contrats MVP sont acceptés depuis (DEC-061) ; les propositions de ce
document, prévues après le lancement, ne le sont pas.
**Suite :** phase 7, référentiel pédagogique et relecture de la leçon témoin existante ; ne pas produire tout le
catalogue avant son essai débutant et sa relecture Linux. Aucune condition d'ouverture de laboratoire distant
n'est une dépendance de la rédaction de ce référentiel.
