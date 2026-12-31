# LAB-002 — Contrat technique des illustrations

Phase documentaire 6 · **Proposition à arbitrer, rien n'est développé** · Illustrations du MVP.
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Architecture](../04_ARCHITECTURE/architecture-du-code.md) ·
[Illustrations et mouvement](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-illustrations-mouvement.md).

**Acteur et objectif.** Un débutant lit une dépendance ou une relation matériel–logiciel sans devoir exécuter
Linux. Un auteur prépare le texte et le dessin qui l'expliquent.
**Prérequis.** Leçon publiée, ressources et contexte de la figure connus ; aucun outil, compte ou matériel requis.
**Déclencheur.** Atteindre le passage d'une leçon contenant une illustration.
**Résultat observable.** Explication lisible, y compris sans image ou script ; six cartes pour le démarrage,
une hiérarchie documentaire pour le DTS, deux figures distinctes pour le lien matériel–noyau.

Les règles acceptées de [F01 démarrage](../02_FUNCTIONAL_SPECIFICATIONS/LAB-002-demarrage.md),
[F02 nœuds et propriétés](../02_FUNCTIONAL_SPECIFICATIONS/LAB-002-noeuds-proprietes.md) et
[F03 matériel–noyau](../02_FUNCTIONAL_SPECIFICATIONS/LAB-002-materiel-noyau.md), DEC-038 à DEC-040,
DEC-058 à DEC-060 et UI-001 restent prioritaires. Ce document prépare leur réalisation ; il n'accepte pas les
choix encore proposés du [modèle de contenus](../05_DATA_MODEL/contenus.md).

## 1. Ce que le navigateur reçoit

**Choix proposé : fabriquer les explications en HTML, charger les SVG comme images.** Pas de modèle de matériel
à interpréter, de compilateur de DTS ni de bibliothèque graphique. Le dessin n'est pas la source du texte :
perdre l'image ne fait pas perdre l'information.

| Entrée éditoriale | Production à la fabrication | Lecture dans le navigateur |
| --- | --- | --- |
| Texte du passage, titre et contexte | HTML de la leçon | Lisible immédiatement, sans chargement de métadonnées supplémentaire |
| Nom court, légende et description de la figure | Texte adjacent à une image nommée | Description visible, pas cachée dans le SVG ou dans une fenêtre |
| SVG original ou repris avec droits établis | Fichier local référencé par la leçon | Image native, pas document actif dans `object` ou `iframe` |
| Six cartes de F01 | Six blocs numérotés et description complète | Lecture complète sans script ; navigation précédente/suivante après amélioration progressive |
| Extrait DTS et explications F02 | Texte échappé, liste imbriquée, repères expliqués | Ni arbre ARIA, ni analyse syntaxique ou sélection de nœud |
| Deux figures et tableaux F03 | Deux ensembles séparés ; version courte distincte | Pas de défilement d'étapes ni de simulation du bus |

Si la proposition de phase 5 est acceptée, les SVG et leurs métadonnées seront dans `contenu/fr/figures/`.
Le lien court `figure:` reste lui aussi proposé. Aucun dossier de contenu vide ni fichier de figure factice
n'est créé ici. La présente spécification n'ajoute ni registre de médias ni nouveau schéma général.

La fabrication vérifie les références puis assemble la page avec les ressources de sa version. Les gabarits
restent dans `src/gabarits/` ; les quelques interactions relèvent de `src/activites/` selon DEC-060.
Elles ne lisent pas la progression. Les contrôles éditoriaux restent dans la fabrication et les règles.
Aucune dépendance supplémentaire n'est proposée.

## 2. Un contexte explicite par représentation

L'auteur conserve l'objectif, le nom court, la légende, la description, les ressources nécessaires, les sources
et versions, les droits et la place dans le cours (UI-001-F04). Ces informations ne sont pas déduites d'un dessin.
Le contexte est visible dans la leçon ; ne pas ajouter un champ de données vide pour chaque hypothèse.

| Illustration | Contexte qui doit rester visible et cohérent |
| --- | --- |
| F01 | Exemple ARM32 avec SPL, U-Boot 2024.10, Linux 6.12 ; six cartes de référence ; hypothèses du chemin principal |
| Variante initramfs | Explication à part, pas septième carte ni option de simulateur ; `/init` peut précéder une racine persistante et son remplacement ne crée pas deux PID 1 |
| F02 | Extrait abrégé du fichier de départ nommé ; distinguer `carte.dtsi`, complément dans `boitier-07.dts` et résultat expliqué de leur assemblage |
| F03 figure 1 | Hypothèse de nœud activé explicitée, contrairement au `i2c0` désactivé dans le fichier initial du projet ; Linux 6.12 |
| F03 figure 2 | Deux pilotes supposés en place, lecture illustrative sous `/sys`, pas une mesure sur carte ; version courte de la leçon 15 avec son titre et son texte propres |

Une version courte et une version entière ne réutilisent pas aveuglément le même texte alternatif. Les légendes
expliquent la figure effectivement affichée ; elles ne décrivent pas un appel système absent de la version courte.

Pour F02, la hiérarchie, les références et les valeurs sont rédigées et relues, pas extraites automatiquement d'un
DTS arbitraire. La cohérence à contrôler est celle de F02 : parent qui définit `reg`, cellules du contrôleur pour
ses enfants, propriété `ranges` vide distincte d'une propriété absente, étiquette distincte de l'alias et du chemin.
Le texte abrégé n'est jamais annoncé compilable. Un aperçu de cours n'actualise pas la production du projet.

Pour F03, garder matériel, périphérique interne au noyau et pilote distincts. Les flèches expliquent une relation
ou le trajet de lecture, pas un chronogramme ni une preuve de fonctionnement. Le tableau des maillons manquants
reste documentaire : plusieurs causes peuvent donner la même absence, sans diagnostic automatique.
Ne pas recopier ici les exemples Linux : les fiches F01 à F03 et leurs sources versionnées restent la référence.

## 3. HTML initial et interactions limitées

### Démarrage

Le HTML initial contient les six cartes dans l'ordre et la description complète, sans boutons inopérants.
La mention « Exemple illustré : aucun démarrage réel » reste visible, avec ou sans script.
Le récit reste donc lisible quand les scripts sont refusés ou échouent.
L'interaction, une fois initialisée, montre l'étape 1 sur 6 et active les commandes F01. Ne masquer les cartes
non courantes qu'après installation des commandes ; un échec d'initialisation conserve la lecture complète.
Une initialisation tardive ne masque pas un élément focalisé et ne ramène pas la lecture au début : dans ce cas,
garder la présentation complète plutôt qu'imposer une navigation nouvelle.

Les activations changent ensemble rang, titre, acteur, texte et image de l'étape, sans déplacer le focus du bouton.
Aux bornes, pas de boucle ni retrait du bouton utilisé ; raison d'indisponibilité perceptible.
Une seule annonce utile par action, pas une annonce pour le rang puis une autre pour le même texte.
La description complète reste visible. Les cartes ne s'animent jamais, même sans réduction des animations.

Le rang ne vit que dans cette instance d'illustration. Réglage d'affichage, réessai d'image ou retour d'un autre
onglet le conservent ; une nouvelle ouverture repart au début. Il ne devient ni paramètre d'URL, ni préférence
enregistrée, ni information de progression ou d'export.

### Device Tree et matériel–noyau

Rendre F02 comme une liste imbriquée, un extrait de code nommé et des explications. `<`, `>` et `&` restent des
caractères de code. Pas de rôle `tree`, de sélection de nœud ou de touche fléchée capturée.
Les tableaux documentaires deviennent des blocs où chaque valeur garde son intitulé, à l'écran et à l'écoute.
Le code peut défiler dans son cadre accessible ; la page, elle, ne s'élargit pas.

F03 affiche simultanément les figures et leurs textes. Ne pas transformer ses lignes en étapes à parcourir.
« Matériel », « Noyau Linux » et « Espace utilisateur » restent nommés ; aucun sens porté par la seule couleur.
Le lecteur d'écran retrouve titre, nom court, tableau puis description ; ne pas lui faire relire toutes les
flèches du dessin en plus de cette explication.

Les réponses « Comparer avec l'explication » utilisent une partie native à ouvrir, telle que `details/summary`,
fonctionnant sans script. L'état ouvert/fermé est perceptible et le focus reste sur la commande.
Ouvrir cette explication n'est ni demander un corrigé d'exercice ni commencer une tentative.

### Isolation des évaluations et des liens d'aide

Lire, parcourir ou réessayer une image n'appelle aucune écriture de réussite, XP, badge ou « Reprendre ».
L'ouverture d'une leçon suit ses règles propres, indépendantes de ses figures.
Les figures et leurs explications ne sont pas insérées automatiquement dans toutes les aides d'un projet :

- F02 n'est pas proposée en aide à l'étape 1 du projet Device Tree ;
- F03 n'est pas proposée en aide au projet 1, étape 4, ni au projet 2 ;
- les renvois vers les leçons déjà acceptés restent disponibles, sans transformer les annotations en réponses
  des choix de l'exercice ni interdire l'accès libre au cours ;
- le projet garde ses fichiers initiaux pour l'étape 1 et sépare « Votre production » ; ces figures ne lisent
  ni ne remplacent cette production.

Un renvoi autorisé depuis un projet conserve la mention « (nouvel onglet) » et les règles de passage de
DEC-060 : focus sur le titre cible quand le contexte est disponible, ouverture ordinaire sinon.
Ne pas recréer un lien technique entre fenêtres pour contourner les limites déjà acceptées.

## 4. Image absente, réessai et version

Un échec d'image ne masque ni le titre, ni le contexte, ni la description. Afficher le message local UI-001-F04
et « Réessayer l'illustration ». Sans script, le texte demeure lisible ; ne pas afficher de bouton promettant
un réessai qui ne fonctionne pas.

Le réessai courant ne recharge que le fichier de la figure concernée, de la version déjà expliquée.
Pas de rechargement de page, de récupération d'un dessin « le plus récent » ou de nouvelle évaluation.
Une réussite place le focus sur le nom de la figure, lu une fois ; un nouvel échec le garde sur le bouton et
annonce l'erreur une fois, selon UI-001-F04. Une réponse devenue obsolète ne focalise pas une étape désormais
masquée et ne remplace pas son image courante.

Le réessai ne prépare pas le cache de la leçon. La version du contenu et les URL de ses fichiers sont celles de
la construction ; les chemins respectent la base du site (CORE-001-F01), sans domaine ni préfixe du dépôt codés
en dur. Une figure remplacée à la publication ne doit pas changer derrière l'URL d'une ancienne page.

La liste de préparation hors connexion contient toutes les images nécessaires, y compris les six cartes de
F01 et la variante utilisée par la leçon. Du texte lisible n'autorise pas l'annonce « disponible sans connexion »
s'il manque une ressource nécessaire. Vérifier dans le contexte navigateur ou application courant :
pas de transfert de cache supposé entre eux.
CORE-001-F03/F04 et DEC-060 choisissent les versions ; l'activité d'illustration n'a pas son propre cache ni
de politique de suppression. Un vieux fichier devenu introuvable laisse le texte lisible et l'erreur locale,
sans effacer la progression pour le récupérer.

## 5. Fabrication, sécurité et publication

La référence SVG reste un fichier image servi par le site, pas du XML injecté dans la leçon. Les identifiants de
figures sont résolus contre les contenus connus, jamais transformés en URL fournie librement par l'apprenant.
Contrôler à la fabrication l'absence de script, gestionnaire d'événement, `foreignObject`, animation, ressource
ou référence externe, y compris dans les styles ; ne pas s'en remettre uniquement au mode image du navigateur.
Les liens de sources restent des liens de référence, sans chargement automatique d'image, police ou page tierce.
Une œuvre reprise garde auteur, licence, attribution et modifications ; citer un manuel n'autorise pas à copier
ses illustrations. Pas d'image ni de paquet tiers ajouté dans ce lot.

| Contrôle automatique à préparer | Relecture qui ne peut pas être remplacée par ce contrôle |
| --- | --- |
| Référence locale résolue, fichier présent, titre, rôle et description informative présents | Équivalence du dessin et du texte, relations et unités justes |
| Six cartes F01, rangs et textes associés ; pas de ressource d'une autre construction | Chargement/lancement distingués, hypothèses et variante comprises |
| Rôle informatif, variantes attendues et liens d'aide autorisés explicités dans les contenus | Pas de solution donnée par une aide, une légende ou un texte alternatif |
| SVG sans contenu actif ou ressource externe | Lisibilité, sens des traits et frontières, droits de redistribution |

Pour ces figures explicatives, le rôle est informatif : les déclarer décoratives pour supprimer leur description
est une erreur de contenu. Une icône purement décorative suit les règles UI-001, sans fabriquer d'information.
Les contrôles nouveaux seront écrits dans un lot de code ultérieur. La publication reste soumise aux relectures
humaines prévues par OSS-001 ; ce contrat et des contrôles verts ne rendent pas les leçons « à publier ».

## 6. Traçabilité et preuves futures

`LAB-002` → F01/F02/F03 → US01/US02/US03. Les tests `TEST-LAB-002-01` à `TEST-LAB-002-38` des fiches restent
la référence fonctionnelle. Les preuves P01 à P10 ci-dessous sont locales à ce document, proposées et non exécutées.
Pas de nouvelle fonctionnalité WBS, de simulateur ou d'évaluation ajouté.

| Tâche future | Preuve : état initial → action → résultat attendu | Référence |
| --- | --- | --- |
| LAB-002-T17 : fabriquer les représentations | P01 : scripts refusés → ouvrir F01/F02/F03 → six cartes et récit, parenté et code, deux figures expliquées lisibles ; aucune commande inerte | F01/F02/F03 ; TEST-LAB-002-09 et TEST-LAB-002-22 |
| LAB-002-T17 | P02 : affichage amélioré F01 → parcourir 1 à 6, tenter de dépasser une borne, modifier l'affichage → rang et contenu cohérents, focus conservé, pas de boucle ; init tardive avec focus dans une carte → carte non masquée | F01 ; TEST-LAB-002-06 |
| LAB-002-T18 : conserver le contexte documentaire | P03 : extrait F02, état initial du projet puis production modifiée → lire le cours → même extrait initial nommé, aucune production injectée, `reg` lu selon son parent ; absence de contexte → refus à la publication | F02 ; TEST-LAB-002-14 et TEST-LAB-002-19 |
| LAB-002-T18 | P04 : figure F03 du contrôleur activé face au départ désactivé, puis version courte → lire → hypothèse explicite ; titre et description propres à chaque représentation, aucun appel système ajouté à la version courte | F03 ; TEST-LAB-002-29 et TEST-LAB-002-33 |
| LAB-002-T19 : relier sans évaluer | P05 : exercice voisin saisi → parcourir F01, ouvrir la réponse guidée puis réessayer une image → saisie, acquis et « Reprendre » intacts ; seuls l'affichage et la lecture ont changé | F01/F02/F03 ; TEST-LAB-002-20 et TEST-LAB-002-35 |
| LAB-002-T19 | P06 : aides des projets protégés → contrôler liens, annotations et alternatives → aucune figure interdite proposée ; liens de cours acceptés maintenus, fichiers évalués toujours distincts de la production | F02/F03 ; TEST-LAB-002-19 et TEST-LAB-002-34 |
| LAB-002-T20 : réessayer sans mélanger les versions | P07 : image absente, réponse saisie → réessayer → même URL de version et même travail ; succès/échec → focus UI-001-F04 ; changer d'étape pendant l'attente → réponse obsolète sans retour forcé | UI-001-F04 ; TEST-UI-001-55 |
| LAB-002-T20 | P08 : une image nécessaire manque hors ligne ; autre version publiée → lire puis préparer l'unité → texte conservé, pas de complétude mensongère ni de mélange ; recommencer dans l'autre contexte navigateur/application | CORE-001 ; TEST-LAB-002-10 et TEST-LAB-002-23 |
| LAB-002-T21 : contrôler avant publication | P09 : description manquante, image active, média externe ou droits absents → fabrication/revue → défaut nommé avant publication ; données cohérentes → contrôles puis relecture humaine distincts, sans prétendre à une compilation DTS | UI-001-F04 ; TEST-UI-001-57 |
| LAB-002-T21 | P10 : clavier, lecteur d'écran, 360 px « Très grande », puis 320 CSS px/zoom, 768/1024/1440 px → listes et valeurs comprises, code défilant dans son cadre, Tab libre, annonce par action et pas de dépendance à la couleur ; noter chaque configuration séparément | F01/F02/F03 ; TEST-LAB-002-21 et TEST-LAB-002-36 |

Aucune figure, interface, compilation `dtc`/`dt-validate`, session navigateur ou exécution de noyau n'a été réalisée
pour ce lot. Les références techniques sont celles des fiches : U-Boot 2024.10, Linux 6.12, Devicetree Specification
0.4 et les bindings qu'elles citent ; aucune mise à jour implicite de ces versions.

## 7. Arbitrages, relectures et passation

| Proposition technique | Motif | Alternative |
| --- | --- | --- |
| HTML initial complet et SVG en image native | Explication indépendante des scripts et absence de contenu SVG injecté | Dessin SVG intégré au HTML, avec vérifications et gestion des noms supplémentaires |
| Amélioration progressive de F01 seulement | C'est la seule navigation par étapes acceptée ; F02/F03 restent fixes | Tout laisser visible sans navigation, à arbitrer par rapport à F01 |
| Pas de modèle DTS ni de moteur de graphe | Les extraits sont connus et le MVP est documentaire | Parseur, éditeur ou diagramme interactif, hors du périmètre accepté |

Ces choix de réalisation sont proposés, pas une DEC nouvelle. Après accord, reporter les précisions de rendu
dans les gabarits et contrôles prévus ; ne pas créer une API ou un service pour trois illustrations.
**Relectures :** quatre lectures croisées et une contre-relecture, sans réserve bloquante restante.

| Mandats consultés | Constats et traitement |
| --- | --- |
| `ela-demarrage`, `ela-device-tree` | Contextes, versions, six cartes, variante initramfs, sources de départ et restrictions d'aide conformes aux fiches acceptées. Avis favorables, aucune exécution réelle demandée comme preuve de ce document. |
| `ela-accessibilite`, `ela-labs-visuels`, `ela-ux-navigation` | HTML initial, listes, alternatives et réessai relus. Deux omissions corrigées : mention d'absence de démarrage réel toujours visible et acteur mis à jour avec l'étape ; contre-relecture favorable. |
| `ela-architecture`, `ela-pwa`, `ela-securite-plateforme`, `ela-licences` | SVG en image native, ressources locales/versionnées, cache complet distinct du texte lisible, droits et absence d'accès à la progression vérifiés sur la spécification. Avis favorable. |

Ces avis ne valent pas validation humaine ni recette navigateur. Les dix preuves locales restent non exécutées ;
visuels, clavier, lecteur d'écran, téléphone et relectures humaines restent à réaliser.

**Base du lot :** `023dc39`, contrat terminal local non publié. Une future PR de ce lot devra cibler sa branche
tant qu'il n'est pas intégré, ou être replacée sur `main` après son intégration ; ne pas inclure le terminal
comme une modification nouvelle de `LAB-002`.
**Suite :** phase 6, frontière des laboratoires après lancement (`LAB-003`) et de l'exécution isolée, sans ouvrir
de service distant ni implémenter les éditeurs reportés. Les besoins futurs de DTS se distinguent de `dtc`,
de la validation des bindings et de l'essai sur une carte.
