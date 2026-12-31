# LAB-001 — Contrat technique du terminal simulé

Phase documentaire 6 · **Accepté le 31 décembre 2026 (DEC-061), rien n'est développé** · MVP.
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Architecture](../04_ARCHITECTURE/architecture-du-code.md) ·
[Données](../05_DATA_MODEL/contenus.md).

**Acteur et objectif.** Un débutant manipule les fichiers d'une carte fictive, comprend le résultat d'une commande
et vérifie sa production, sans toucher à son ordinateur. Un auteur prépare un scénario reproductible.
**Prérequis.** Le scénario de la version affichée est entièrement chargé et contrôlé.
**Déclencheur.** Ouvrir une leçon Terminal, envoyer une ligne, vérifier ou recommencer.
**Résultat observable.** Un nouvel état virtuel, une sortie et un bilan distincts ; jamais une exécution Linux.

Ce contrat détaille les cinq fonctions acceptées, sans en créer une sixième :
[fichiers F01](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-systeme-fichiers.md),
[commandes F02](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-commandes.md),
[saisie F03](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-aide-historique.md),
[vérification F04](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-verification.md) et
[remise au départ F05](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-reinitialisation.md).
Ces fiches et DEC-011 à DEC-016 restent prioritaires. Les seuils et précisions nouveaux ci-dessous sont acceptés (DEC-061), comme les noms de champs du modèle de données.

## 1. Une règle, pas un petit Linux

Le moteur est une fonction TypeScript dans `src/regles/`, appelée par l'activité dans `src/activites/` (DEC-060).
Pas de bibliothèque, d'émulateur, de pseudo-terminal ni de processus. Dix commandes et leurs seules formes F02 :
`pwd`, `ls`, `cd`, `mkdir`, `touch`, `cat`, `grep`, `find`, `chmod`, `ps`.

| Partie | Reçoit | Rend ; ne fait pas |
| --- | --- | --- |
| Contrôle du scénario, commun à la fabrication et au navigateur | Données de l'exercice | Départ valide, ou erreurs nommant les champs ; n'invente pas de scénario vide |
| Analyse d'une ligne | Texte original | Commande et arguments, ligne blanche ou refus de syntaxe ; ne touche pas aux fichiers |
| Commande simulée | État, commande contrôlée | État, sortie, bilan et indicateur de changement ; n'appelle ni page, stockage, réseau ni horloge |
| Vérification | État complet, critères, champs de réponse | Champs à compléter, bilan ou impossibilité technique ; n'exécute pas la ligne en cours |
| Activité | Actions de l'élève et résultats des règles | Affichage, historique, focus ; seule à demander l'enregistrement d'une réussite |

La date, l'identifiant d'essai et l'appel à la progression restent hors du moteur. Aucune commande ne rapporte
de points et aucun appel à « Vérifier » ne change les fichiers.

## 2. Le départ et l'état vivant

Le fichier de l'activité transporte une liste d'entrées ordinaires, comme dans le modèle de données :

| Donnée | Contraintes du contrat |
| --- | --- |
| Identifiant et version de l'exercice | Ceux de l'activité et des critères chargés, sinon ouverture impossible |
| `utilisateur`, `groupes` | Identité fictive, sans privilège administrateur |
| `groupe-principal` | Membre de `groupes`, pour les créations F02 ; ne pas le déduire du groupe du parent |
| `repertoire` | Chemin absolu d'un répertoire existant et traversable au départ |
| `entrees` | Racine `/` unique ; chemin absolu canonique, type, propriétaire, groupe, droits ; texte pour un fichier |
| `processus` | Liste fictive si `ps` est employé : PID entier positif unique et texte de commande ; aucune lecture de `/proc` réel |

Le contrôle refuse un doublon, un parent manquant ou de type fichier, un nom interdit, des droits autres que
trois chiffres octaux, ou un répertoire courant inaccessible au départ. Les chemins déclarés sont canoniques :
ni `.` ni `..`, ni séparateur répété, ni `/` final hors racine. Les chemins **saisis**, eux, sont parcourus selon F01.
Les noms distinguent la casse ; pas de normalisation Unicode ni de changement automatique de majuscule.

Un nom d'entrée n'est ni vide, ni `.` ou `..`. Pour rester accessible avec les formes F02, il ne contient ni `/`,
espace ou tabulation, contrôle ASCII (U+0000 à U+001F et U+007F), guillemet, barre oblique inverse, ni caractère
`*`, `?`, `[`, `|`, `&`, `;`, `<`, `>`, `$` ou U+0060. Ce sont les limites des noms du scénario, pas celles de Linux.
Cela n'interdit pas `.` et `..` comme composants de navigation dans une commande.

**Groupe principal :** le [format des contenus](../05_DATA_MODEL/contenus.md) contient ce champ (DEC-061), nécessaire
pour respecter F02. Les exemples à un seul groupe gardent
le même sens. Les créations ont `755` ou `644`, même si le parent porte d'autres droits : convention de simulation,
pas une implémentation de `umask`, des ACL ou de tous les comportements Linux.

**En mémoire.** Un index `Map` relie les chemins canoniques aux entrées. Les noms `__proto__`, `constructor` ou
`toString` restent des noms, pas des propriétés d'un objet JavaScript. Les droits octaux sont interprétés en base 8,
jamais comme un nombre décimal. L'index n'est ni exporté ni enregistré dans IndexedDB.

Le départ contrôlé reste intact. L'essai possède sa copie ; les chaînes de texte peuvent être partagées puisqu'elles
ne sont pas modifiées. Chaque changement remplace les entrées concernées dans une copie de travail. Aucun état
mutable n'est partagé entre deux activités ou deux onglets.

### Parcourir un chemin

Partir de `/` pour un chemin absolu, du répertoire courant sinon. Examiner les composants dans leur ordre,
en contrôlant type et traversée avant de continuer. Ne jamais commencer par une simplification textuelle :
`absent/../logs` échoue sur `absent`, même si `logs` existe ; `fichier/..` échoue sur le type.
La racine n'a pas de parent extérieur.

Les opérations vérifient ensuite les droits exigés par F02 : `r` pour les noms de `ls`, traversée aussi pour
les détails et la descente de `find`, `r` sur le fichier pour le lire, `w` et `x` sur le parent pour créer.
Une seule classe de droits compte, propriétaire puis groupe puis autres, sans addition des classes.
Être propriétaire suffit à autoriser `chmod`. Pour `touch` sur un fichier existant, être propriétaire **ou**
avoir le droit effectif `w` suffit, sans changer le contenu, selon F02.
Le vérificateur, à la différence des commandes, inspecte l'état complet sans ces restrictions (DEC-014).

Un répertoire courant peut perdre son droit de traversée après `chmod`. `pwd` rend encore son chemin conservé ;
résoudre un composant relatif, y compris `..`, exige la traversée du répertoire courant, sans saut textuel vers son
parent. Un chemin absolu repart de `/` : il peut permettre d'en sortir ou de rétablir les droits si ses propres
accès sont permis. Les droits de lecture des noms et des détails de `ls` restent ceux de F02.

## 3. De la ligne au résultat

1. Garder le texte original pour l'historique. Une ligne composée d'espaces ou de tabulations ne fait rien.
2. Découper sur les seuls espaces et tabulations. Pas d'interpréteur de shell, ni de guillemets à retirer.
3. Contrôler **toute** la forme F02 avant d'appeler une commande : nom exact, arguments et options à leur place.
   Refuser retours à la ligne, contrôles ASCII hors tabulation, guillemets, redirections, tubes, séparateurs de commandes
   et expansions ; ne pas tenter de les exécuter autrement. Les noms exacts ne contiennent pas `*`, `?` ou `[`.
4. Pour un chemin, un argument nu commençant par `-` est refusé ; `./-notes` peut le désigner.
   Le `NOM` de `find -name` suit aussi le refus d'un nom nu en `-` : cette limite ne disparaît pas après l'option.
   `grep -F` cherche du texte littéral, pas une expression régulière.
5. Après seulement, exécuter sur l'état virtuel. `mkdir` et `touch` traitent les cibles de gauche à droite.
   Les succès précédents restent après une erreur de chemin ou de droits, et les cibles suivantes sont traitées.
6. Rendre le résultat à l'activité, sans écrire dans la page ni annoncer quoi que ce soit.

L'analyse contrôle aussi sa propre limite de ligne **avant le découpage**, même si elle est appelée sans
l'activité. Un appel direct au-dessus du seuil rend un refus de capacité sans exécution : le garde-fou de
l'interface ne suffit pas à garantir ce contrat.

Ainsi `mkdir a -p b` ne crée rien, alors que `mkdir a logs b`, avec un fichier `logs` au départ, crée `a` et `b`.
Une ligne valide syntaxiquement n'est pas forcément réalisable : cette différence doit rester visible.
Le chemin canonique sert à trouver les entrées ; le préfixe d'origine reste disponible pour afficher les résultats
de `find`, notamment `./` pour les enfants de `.`, conformément à F02.

### Résultat commun aux dix commandes

| Élément rendu | Sens |
| --- | --- |
| État | Le même si rien n'a changé ; sinon le nouvel état, sans mutation du départ |
| Sortie | Texte littéral, éventuellement vide ; jamais du HTML |
| Bilan | Code de résultat et données utiles au texte relu : cibles réussies/refusées et causes, ou résultat de lecture |
| Changement | Vrai seulement si les fichiers, droits ou répertoire courant ont effectivement changé |

Une absence de sortie ne suffit pas à qualifier le résultat. Distinguer création réussie sans sortie, fichier vide,
recherche sans correspondance, refus prévu et défaut technique. `touch` sur un fichier existant n'en change ni
texte ni date ; `chmod` avec les mêmes droits ne signale pas un changement de travail.
Les répétitions et refus ordinaires restent dans l'historique, comme F03 le demande.

Le moteur rend des codes et des données ; les textes de l'interface viennent des textes français relus.
Une erreur interne n'est pas un constat « faux » de l'exercice. L'activité conserve le travail et suit
[UI-001-F03](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-etats-erreurs.md), sans réussite transmise.

## 4. Limites du site, pas des limites de Linux

Ces valeurs répondent à la passation de F05 sur les lignes, sorties et arborescences trop grandes.
Elles devront être essayées sur les huit leçons, puis sur téléphone ; aucune mesure n'est revendiquée ici.

| Élément | Maximum | Au dépassement |
| --- | --- | --- |
| Fichier JSON produit pour l'activité, métadonnées et processus compris | 1 048 576 octets UTF-8, avant décodage JSON | Chargement refusé, pas de départ vide ; même contrôle du fichier produit à la fabrication |
| Ligne | 4 096 points de code Unicode | Pas d'envoi : saisie conservée, message local, aucune exécution ni entrée d'historique |
| Chemin canonique d'une entrée | 4 096 points de code | Départ refusé ou cible de création refusée ; pas de raccourcissement du nom |
| Entrées | 1 024, racine comprise | Scénario initial refusé ; pendant l'essai, création de la cible supplémentaire refusée, pas de suppression |
| Profondeur | 32 composants sous `/` | Même traitement qu'une limite de création ; le reste de la commande multi-cible continue |
| Texte de fichier | 65 536 points de code | Scénario initial refusé ; les commandes du MVP ne remplissent pas de fichier |
| Sortie d'une commande | 65 536 points de code | Lecture impossible à afficher entièrement : bilan explicite, pas de sortie tronquée prise pour une absence |

Les seuils sont inclusifs. Le comptage ne confond pas point de code, glyphe affiché et octet UTF-8.
Le YAML des auteurs est lu à la fabrication ; cette borne concerne le JSON qui en sort pour le navigateur,
pas la taille du YAML source avec ses commentaires.
Ils ne remplacent pas les limites de l'import de progression et n'effacent jamais un acquis.
Un refus de capacité sur une cible intervient comme les autres erreurs de cette cible ; il n'annule pas les
créations précédentes. Une lecture trop grande ne change pas l'état.

**Exception, précisée en F03 (DEC-061) :** une ligne trop longue n'est pas une ligne envoyée. Le refus intervient
avant le moteur ; ne pas la raccourcir silencieusement. Si une insertion ou un collage dépasserait ce maximum,
le refuser en entier, garder le brouillon antérieur et expliquer le refus. Le message ne prétend pas que la
commande est invalide sous Linux. Le champ reste utilisable et garde le focus ; message, lien au champ et annonce
suivent [F03](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-aide-historique.md).
Un collage multiligne est aussi refusé avant insertion : ne pas laisser le champ joindre silencieusement les
lignes avant que l'analyse puisse les contrôler. Le moteur refuse lui-même les retours à la ligne en appel direct.
**Une seule ligne avec son retour à la ligne final (DEC-062) :** une ligne copiée d'une leçon en porte souvent un. Ce
seul retour final est retiré, le reste entre dans le champ et rien n'est envoyé. La limite de 4 096 caractères se compte
après ce retrait. Deux retours, ou un retour au milieu du texte, sont refusés comme un collage multiligne. Les deux
caractères d'une fin de ligne Windows comptent pour un seul retour. C'est l'activité qui fait ce retrait : en appel
direct, le moteur refuse tout retour, même final.

**Fins de ligne d'une sortie (DEC-062) :** elles comptent dans les 65 536 caractères, chacune pour un caractère. Une
liste ou un résultat de recherche termine chaque ligne, la dernière comprise ; `cat` rend le texte du fichier tel quel.

Pas de retrait automatique d'anciennes commandes ou sorties : DEC-013 les conserve dans l'essai.
Le coût mémoire d'un long historique reste à mesurer ; si un plafond devient nécessaire, il demandera un
arbitrage explicite, pas une troncature cachée. Pas de délai arbitraire qui transforme une commande lente en réponse fausse.

## 5. Relier le moteur à l'exercice

**Charger.** Contrôler le fichier avant d'ouvrir une invite utilisable. Ressource absente hors ligne : connexion
nécessaire ; données incohérentes : exercice indisponible nommé, focus sur l'explication et retour à la leçon.
Pas de départ inventé. L'activité réutilise les fichiers de sa version, pas un nouveau scénario reçu entre-temps.

**Envoyer.** L'activité écarte les lignes blanches, suggestions, validation de composition de caractère et
demandes déjà en cours. Un geste d'envoi accepté produit une entrée, une sortie et un bilan. Deux envois
volontaires successifs restent deux entrées, même identiques. L'activité applique ensuite les focus F03 :
champ après Entrée, bouton après « Envoyer », une annonce du bilan, pas lecture automatique de toutes les sorties.

**Vérifier.** Prendre une vue cohérente de l'état et des champs. Un champ incomplet empêche toute évaluation.
Ne pas exécuter le brouillon. Appliquer les quatre sortes de critères et les six constats F04, leurs priorités et
leur ordre ; trier les candidats selon les points de code Unicode, sans tri dépendant de la langue.
Conserver le départ pour distinguer une création mal placée d'un élément déjà fourni.
Les constats produisent seulement les messages relus et les variables autorisées, jamais une commande inventée.

**Réussir.** Tous les critères atteints : une réussite d'exercice, jamais une trace de chaque commande.
L'activité appelle les données avec l'identifiant, la version, la date et le jour local prélevés une fois et le
repère d'effacement (DEC-060). Un refus de sauvegarde n'efface pas le bilan ; « Réessayer » réutilise les mêmes
valeurs. Le moteur ignore le stockage et la réussite reste distincte de la fin visuelle de l'essai.

**Recommencer.** Après la confirmation F05 si nécessaire, construire une nouvelle copie du départ conservé,
puis remplacer l'essai en une fois. En cas d'échec, garder l'ancien état, les champs et les traces intacts ;
fermer la confirmation et placer le focus sur le message d'échec, après le bouton utilisé, comme F05.
Vider les commandes, sorties et réponses ; refermer le corrigé, garder les indices ouverts et les acquis,
y compris une réussite en attente d'enregistrement. Ne pas toucher au quiz voisin. Une ancienne réponse
asynchrone de l'affichage ne doit pas réinjecter une sortie dans le nouvel essai.

Après réussite ou corrigé, garder les sorties et l'aide consultables ; aucune commande supplémentaire.
Quitter la page, la recharger ou la retrouver par Retour crée un nouvel essai, comme F05 le précise.
Les réglages d'affichage et la progression ne sont pas cet état vivant.

## 6. Frontières de sécurité et limites pédagogiques

- Ni shell, `eval`, code fourni par l'auteur, WebAssembly ou programme système pour interpréter une ligne.
  Pas de serveur ni d'image Linux. La règle ne possède aucune fonction d'accès au stockage ou au réseau.
- Les chemins ne sortent jamais de l'arbre virtuel, y compris `../../..`. Aucun lien symbolique, montage,
  fichier de périphérique ou privilège de `root` n'est simulé.
- Les fichiers de `/sys`, `/proc` et `/dev` sont des relevés fictifs. `ps` ne voit que les données du scénario.
  Ni journal personnel, ni presse-papiers lu automatiquement, ni secret à saisir.
- Toutes les données affichées, noms et erreurs compris, passent comme texte, pas dans `innerHTML`.
  Une expression de recherche n'est pas compilée en expression régulière.
- Les critères sont publics et modifiables avec les outils du navigateur : acceptation du MVP, pas certification
  ni isolation contre le propriétaire de l'appareil. Une future exécution réelle aurait une autre architecture.

La compatibilité enseignée est celle des formes F02, pas celle de Bash, de GNU ou d'une configuration BusyBox entière.
Le terminal ne modélise ni signaux, ni services, ni accès matériels réels, ni horodatages, ni permissions étendues.

## 7. Traçabilité et preuves à réaliser

Exigence `LAB-001` → F01 à F05 → histoires US01 à US05 → tâches techniques ci-dessous.
Les cas `TEST-LAB-001-01` à `TEST-LAB-001-57` restent définis dans les fiches fonctionnelles.
Les preuves P01 à P14 sont locales à ce document, **proposées et non exécutées** ; elles ne sont ni de nouvelles
fonctionnalités WBS, ni des tests applicatifs livrés.

| Tâche future | Preuve : état initial → action → résultat attendu | Contrat de référence |
| --- | --- | --- |
| LAB-001-T22 : contrôler le départ | P01 : racine doublée, parent fichier, nom contenant un contrôle ASCII, mauvais groupe principal ou version incompatible → charger → refus nommé, pas d'invite ; départ valide → copie indépendante | F01, TEST-LAB-001-02 |
| LAB-001-T23 : analyser puis appliquer | P02 : départ de la leçon 8 → `mkdir a -p b`, puis `mkdir a logs b` avec un fichier `logs` → aucun effet du premier ; `a` et `b` créés par le second, `logs` intact ; `find . -name -notes` → refus du nom nu | F02, TEST-LAB-001-10 |
| LAB-001-T23 | P03 : `logs` existe → chercher via `absent/../logs` et `fichier/..` → deux refus sans simplification anticipée ; `../../..` ne sort pas de la racine | F01, TEST-LAB-001-04 |
| LAB-001-T23 | P04 : `eleve`, membre de `capteurs`, propriétaire d'un parent `eleve:capteurs` en `575` → créer dedans → refus sans cumul ; fichier du propriétaire en `444` → `touch` réussit sans changer le texte ; deux départs distincts avec fichier d'autrui en `666` ou `444` → succès ou refus | F02, TEST-LAB-001-11 |
| LAB-001-T24 : borner sans tronquer | P05 : ligne de 4 096 points de code → admise à l'analyse ; insertion qui ferait 4 097 → insertion refusée entière, brouillon antérieur et fichiers intacts ; appel direct à l'analyse avec 4 097, ou avec `pwd` suivi d'un retour → refus sans action ; même essai avec caractères hors du plan de base | F03, TEST-LAB-001-55 et TEST-LAB-001-56 |
| LAB-001-T24 | P06 : 1 023 entrées et deux créations → première atteint 1 024, suivante refusée ; recommencer → départ inchangé ; profondeur 32 acceptée, 33 refusée | F01/F02, TEST-LAB-001-54 |
| LAB-001-T24 | P07 : lecture produisant exactement 65 536 points de code puis un de plus → sortie complète puis refus explicite, jamais « aucune correspondance » ; aucun fichier changé | F02, TEST-LAB-001-53 et TEST-LAB-001-57 |
| LAB-001-T25 : relier activité et règles | P08 : `pwd`, `touch` d'un fichier existant puis création → historique complet ; ancien bilan marqué dépassé seulement après le vrai changement ; suggestions, aide et composition ne soumettent rien | F03/F04, TEST-LAB-001-23 et TEST-LAB-001-37 |
| LAB-001-T25 | P09 : état complet, brouillon non envoyé → vérifier deux fois → même bilan, aucun effet ; leçon 8 : autre démarche juste → même réussite | F04, TEST-LAB-001-29 et TEST-LAB-001-30 |
| LAB-001-T26 : remettre au départ | P10 : deux onglets modifiés, indice ouvert et réussite non enregistrée → recommencer dans un onglet → seul son essai est remplacé ; indice et réussite en attente conservés, quiz intact ; échec du reset → travail intact | F05, TEST-LAB-001-44 et TEST-LAB-001-48 |
| LAB-001-T27 : publication et accès | P11 : corrigé, variante juste, erreurs prévues, départ → rejouer séparément à la fabrication et dans le navigateur → mêmes résultats et messages ; scénario incohérent refusé avant publication | F04, TEST-LAB-001-39 |
| LAB-001-T27 | P12 : exercice en cache, hors ligne, stockage refusé, clavier/lecteur d'écran et 360 px → commandes, aide et reset utilisables, une annonce utile par action, focus prévu, aucun accès hôte ni trace dans l'export ; répéter à 320 CSS px et avec zoom | F01/F03/F05, TEST-LAB-001-08, TEST-LAB-001-28 et TEST-LAB-001-50 |
| LAB-001-T23 | P13 : dans `/projet`, propriétaire du répertoire, `chmod 600 /projet` → `pwd` rend `/projet` ; `cd ..` et recherche d'un enfant par chemin relatif refusés sans changer le courant ; `cd /` réussit si `/` est traversable ; rétablir les droits par le chemin absolu permet de revenir | F01/F02, traversée et classe propriétaire |
| LAB-001-T24 | P14 : JSON produit de 1 048 576 octets UTF-8 puis un de plus, avec métadonnées et texte non ASCII → contrôle à la fabrication et avant décodage dans l'activité → accepté puis refusé ; aucun départ inventé. Chemin canonique de 4 096 points puis un de plus → admis puis refusé sans raccourcissement | F01, seuils acceptés (DEC-061) |

Le jeu de publication couvre les huit leçons Terminal : 7, 8, 9, 10, 11, 13, 14 et 21
([couverture](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-couverture-mvp.md)).
Il comprend une autre démarche juste quand elle existe et un exemple pour chaque erreur prévue, avec tous les
champs remplis. Le code et les jeux fictifs seront versionnés au premier lot d'implémentation, pas générés ici.

## 8. Choix acceptés et passation

| Choix retenu (DEC-061) | Raison | Alternative écartée |
| --- | --- | --- |
| Fonction pure et index `Map`, sans bibliothèque | Dix commandes, données bornées, mêmes règles à la fabrication et dans le navigateur | Système de fichiers virtuel ou shell existant, plus vaste que le périmètre |
| Groupe principal explicite dans le départ | Les créations respectent F02 avec plusieurs groupes | Donner ce sens au premier groupe de la liste |
| Limites de la section 4 et refus sans troncature | Préserver l'appareil et ne pas mentir sur une sortie partielle | Autres seuils après mesure mobile |
| Refus d'insertion trop longue avant envoi ; précision à F03 | Préserver le texte antérieur sans conserver une ligne géante dans l'historique | Refuser seulement à l'envoi, avec le texte complet conservé dans le champ |

Report fait dans F01, F02 et F03 (TEST-LAB-001-53 à 57). Ne pas modifier les règles
fonctionnelles silencieusement à l'implémentation.

**Relectures :** quatre lectures croisées et quatre contre-relectures du résultat, sans réserve bloquante restante.

| Mandats consultés | Constats et traitement |
| --- | --- |
| `ela-terminal-simule`, `ela-linux-utilisateur` | `touch` propriétaire ou droit effectif `w` complété ; courant devenu non traversable et refus du nom nu en `-` dans `find` précisés ; preuves P04 et P13 complétées. Contre-relectures favorables. |
| `ela-accessibilite`, `ela-exercices` | Focus sur le message après échec de remise au départ, annonce par action et collages sans transformation silencieuse explicités. Contre-relecture favorable. |
| `ela-securite-plateforme`, `ela-architecture`, `ela-performance-web`, `ela-donnees` | Noms interdits énumérés, JSON produit distingué du YAML, contrôle de longueur maintenu dans l'analyse même sans interface. Historique sans troncature et mesures non faites signalés. Contre-relecture favorable. |

Ces avis ne valent pas validation humaine. Avis humain Linux, essai débutant, clavier, lecteur d'écran, téléphone
et coût d'un long historique restent à réaliser sur le produit. Les 14 preuves locales restent non exécutées.

**Suite documentaire :** phase 6, Device Tree et autres laboratoires, en séparant les illustrations MVP des
activités après lancement. Le validateur pédagogique ne devient pas `dtc`, et aucun service distant n'est ouvert.
La phase 7 prépare ensuite le référentiel ; ce contrat ne remplace pas une leçon relue.

## Sources et niveau de preuve

Les références normatives sont les cinq fiches LAB-001, DEC-011 à DEC-016, DEC-060 et leurs sources.
Les dix formes et leurs différences avec Linux viennent de F02 ; les seuils et représentations internes de ce
document ne sont pas tirés d'un manuel Linux. Pas d'essai GNU, BusyBox, navigateur ou carte exécuté pour ce lot.
