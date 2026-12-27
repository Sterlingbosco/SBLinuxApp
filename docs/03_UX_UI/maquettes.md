# UI-001 — Maquettes des écrans du lancement

Phase documentaire 3 · **Choix acceptés (DEC-057), rien n'est développé** · Prévu pour la première version,
indispensable (MVP, Must). [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §5](../Cahier_de_charge.md) ·
[Méthode, §7](../recommandation.md) · [Décisions](../00_PROJECT_AUDIT.md).

**But.** Voir chaque page avant de la construire : ce qu'elle montre, dans quel ordre, et ce que fait l'élève.

**Ce que ces dessins disent :** l'ordre des blocs, les titres, les boutons et leurs textes. **Ce qu'ils ne disent
pas :** les couleurs, la police et les espaces. Ce sera le lot suivant, l'identité visuelle.

**Règle de lecture.** Une fiche est le document qui décrit les règles d'une partie du site. Les fiches de la
[phase 2](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-navigation.md) font foi : si un dessin contredit une fiche, le
dessin est faux. Les codes DEC renvoient aux décisions déjà prises. Les textes de leçon, de parcours et de
chapitre sont des exemples ; `...` coupe un texte.

**Les signes :** `[ … ]` un bouton, `→` un lien, `( )` un choix, `(•)` le choix sélectionné, `[ Choisir : … ]` une
liste à ouvrir, `[____]` un champ à remplir, `·` une séparation. Chaque dessin a sa description écrite juste
après.

## Un exemple : Samir, dix minutes dans le bus

1. Samir ouvre le site sur son téléphone. L'accueil lui propose « Aller au quiz : Créer une arborescence ».
2. Il arrive directement au quiz, répond et envoie. Une réponse est fausse : l'explication dit pourquoi.
3. Il recommence et réussit : « Quiz réussi. Leçon terminée. 30 points gagnés. »
4. Juste sous ce message, il choisit « Leçon suivante ». Rien ne s'ouvre tout seul.

Il a vu l'[accueil](#accueil), puis le [quiz](#quiz), qui se trouve dans la page de la [leçon](#lecon).

**Et sur ordinateur : Awa cherche une commande.**

1. Awa fait un exercice dans le terminal simulé. Elle a oublié une commande.
2. En haut de la page, elle choisit « Rechercher (nouvel onglet) » et tape « droits ».
3. Elle lit l'explication, puis revient à l'onglet de l'exercice : ses commandes sont toujours là.
4. Elle vérifie son exercice. Un critère manque : le bilan dit lequel.

Si le navigateur a rechargé l'onglet, l'exercice repart du début. Les réussites enregistrées restent.

## Le plan du site

```text
Accueil ............ Reprendre, Votre progression, Points et badges, Sauvegarde
Parcours
  Plan d'un parcours (modules et leçons, projets à leur place)
    Leçon .......... cours, exercice, quiz
    Projet
      Étape
Recherche
Glossaire
Ressources
Comment gagner des points ?
Crédits et licences (avec « Vos données »)
Nouveautés
Page introuvable, ou contenu retiré
```

La méthode demande aussi d'autres écrans. Voici où ils se trouvent :

| Écran demandé | Au lancement |
| --- | --- |
| Accueil public et tableau de bord | Une seule page : [accueil](#accueil). Elle change selon la progression. |
| Catalogue | Page [Parcours](#parcours). |
| Module | Une partie du plan de parcours, sans page à elle (DEC-034). |
| Laboratoire, terminal | Dans l'[exercice](#exercice) d'une leçon ou l'[étape](#projet) d'un projet. |
| Éditeur Device Tree | Des champs et des choix à compléter, pas un éditeur libre (DEC-011). |
| Progression, badges | Sur l'accueil (DEC-017). |
| Paramètres | Panneau [« Affichage »](#affichage) (DEC-020). |
| Profil | Aucun : pas de compte (DEC-001). |
| Parcours, leçon, quiz et projet | Dessinés plus bas. |
| Composants, états, accessibilité, animations | Déjà décrits dans les fiches UI-001-F02 à F04. |

## Le cadre commun

### Sur téléphone, 360 px

```text
+--------------------------------------+
| Embedded Linux Academy               |
| → Rechercher          [ Affichage ]  |
+--------------------------------------+
|                                      |
|  (contenu de la page, une colonne)   |
|                                      |
+--------------------------------------+
| [ Installer le site ]                |
| → Crédits et licences                |
| → Nouveautés · version 1.0.0         |
+--------------------------------------+
| → Accueil   → Parcours   [ Menu ]    |
+--------------------------------------+
```

**En mots.** En haut : le nom du site, qui mène à l'accueil, puis « Rechercher » et « Affichage ». Au milieu : la
page. Puis le bas de page commun. En bas de l'écran : « Accueil », « Parcours » et « Menu ».

« Menu » ouvre, dans cet ordre : Glossaire, Ressources, Sauvegarde, « Comment gagner des points ? ».

- **Nouvel onglet.** Depuis une leçon ou une étape, le texte devient « Rechercher (nouvel onglet) ». Il passe à la
  ligne si besoin. Même mention pour Glossaire, Ressources, Crédits et licences et Nouveautés. Depuis la page d'un
  projet, seul Glossaire s'ouvre ainsi.
- **La barre du bas ne cache jamais un champ ni un bouton.** Elle reste collée en bas de l'écran tant que ses
  trois accès tiennent sur une ligne et que « Menu » est fermé. Clavier du téléphone ouvert, texte sur plusieurs
  lignes, fenêtre peu haute (téléphone couché) ou « Menu » ouvert : elle se range à la fin de la page. Le focus,
  c'est-à-dire l'endroit où agit le clavier, et la saisie ne changent jamais. Le passage lu reste aussi à l'écran,
  sauf quand l'élève ouvre « Menu » : l'écran montre alors le bouton et ses liens. Fermer « Menu » ramène au
  passage lu.
- **L'en-tête.** La ligne « Rechercher » et « Affichage » reste visible en haut de l'écran ; le nom du site défile
  avec la page. Si la fenêtre est peu haute, si cette ligne en prend plusieurs ou si « Affichage » est ouvert,
  tout défile : l'écran montre alors le panneau, et l'élève revient au passage lu en le fermant. La ligne reste
  alors affichée avec ce passage jusqu'au prochain défilement. À essayer sur téléphone : si la place manque
  encore, revoir la règle du retour au passage lu avant de développer.
- **Ni l'en-tête ni la barre du bas ne cachent un titre, un lien, un champ ou un bouton qui reçoit le focus,** ni
  le titre du passage demandé.

### Sur ordinateur

```text
+--------------------------------------------------------------------------+
| Embedded Linux Academy                    → Rechercher   [ Affichage ]   |
+----------------------+---------------------------------------------------+
| → Accueil            |                                                   |
| → Parcours           |   (contenu de la page, une colonne                |
| → Glossaire          |    de lecture, pas toute la largeur)              |
| → Ressources         |                                                   |
| → Sauvegarde         |                                                   |
| → Comment gagner     +---------------------------------------------------+
|   des points ?       | [ Installer le site ]                             |
|                      | → Crédits et licences → Nouveautés · version 1.0.0|
+----------------------+---------------------------------------------------+
```

**En mots.** Les six mêmes liens sont à gauche, à côté du contenu. Il n'y a ni barre du bas, ni « Menu ».

Le passage d'une forme à l'autre dépend de la place, pas de l'appareil
([UI-001-F01](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-navigation.md)). **Les écrans suivants sont dessinés sur
téléphone, sans le cadre commun.** Sur ordinateur, l'ordre des blocs est le même.

### Ordre de lecture et titres

- **Au clavier et au lecteur d'écran :** deux raccourcis d'abord, « Aller au contenu » et « Aller à la
  navigation », visibles quand on les atteint ; puis l'en-tête, le contenu et le bas de page. La navigation est
  lue avant le contenu sur ordinateur, et à la fin de la page sur téléphone, comme on la voit.
- **À l'arrivée,** la lecture commence au titre de la page, ou au passage demandé.
- **Un seul titre de niveau 1 par page :** son nom. Niveau 2 : les parties de l'accueil et d'un projet, les
  modules d'un plan, les passages d'une leçon, l'exercice, le quiz, le titre des résultats de recherche, les
  lettres du glossaire, les groupes de ressources. Niveau 3 : chapitres, questions, étapes d'un projet, chaque
  résultat, notions, fiches de ressources et résumé d'import.

<a id="affichage"></a>

### Le panneau « Affichage »

```text
| [ Affichage ]  (ouvert)              |
|  Taille du texte                     |
|   (•) Normale                        |
|   ( ) Grande                         |
|   ( ) Très grande                    |
|  Animations                          |
|   (•) Comme sur l'appareil           |
|   ( ) Toujours réduites              |
|  [ Rétablir les réglages d'origine ] |
```

**En mots.** Deux groupes de choix. Taille du texte : Normale, Grande, Très grande. Animations : Comme sur
l'appareil, Toujours réduites. Puis « Rétablir les réglages d'origine ». Le panneau s'ouvre sous son bouton et
pousse la page vers le bas. Il ne couvre rien, ne recharge rien et n'a pas de bouton « Enregistrer ». Le focus
reste sur « Affichage », dont l'état ouvert est lu ; Échap ferme et y revient
([USER-001-F04](../02_FUNCTIONAL_SPECIFICATIONS/USER-001-preferences.md)).

<a id="accueil"></a>

## Accueil

**Objectif :** savoir quoi faire maintenant, en un seul bouton.

### Première visite

```text
| Votre apprentissage                  |
| Apprenez le Linux® embarqué pas à    |
| pas, sans compte ni matériel.        |
|                                      |
| Commencer                            |
|   Reconnaître un système embarqué    |
|   Pour terminer la leçon :           |
|   l'exercice et le quiz.             |
|   [ Commencer la leçon ]             |
|                                      |
| Les parcours                         |
|   → Commencer Introduction à Linux   |
|   → Commencer Commandes Linux        |
|   → Commencer Architecture Kernel    |
|   → Commencer Bootloader et Device   |
|     Tree                             |
|   → J'ai une sauvegarde à importer   |
|   → Comment gagner des points ?      |
|                                      |
| Sauvegarde                           |
|   [ Importer une sauvegarde ]        |
```

**En mots.** Une phrase d'accueil, une première leçon, les quatre parcours, puis l'import. Aucun zéro n'est
affiché : ni « 0 point », ni « 0 leçon ». « J'ai une sauvegarde à importer » mène au bouton du bas. Le ® est
demandé à la première apparition de « Linux »
([OSS-001-F01](../02_FUNCTIONAL_SPECIFICATIONS/OSS-001-licence-attribution.md)).

### Le lendemain

```text
| Votre apprentissage                  |
|                                      |
| Reprendre                            |
|   Créer une arborescence             |
|   Exercice réussi. Pour terminer la  |
|   leçon, il reste le quiz.           |
|   [ Aller au quiz ]                  |
|                                      |
| Votre progression                    |
|   7 leçons terminées sur 32          |
|   Introduction à Linux               |
|     Terminé, 6 sur 6                 |
|   Commandes Linux                    |
|     En cours, 1 sur 8                |
|     → Continuer Commandes Linux      |
|     → Commencer le projet :          |
|       Découvrir un système           |
|   Architecture Kernel                |
|     À commencer, 0 sur 7             |
|     → Commencer Architecture Kernel  |
|   Bootloader et Device Tree          |
|     À commencer, 0 sur 11            |
|     Module Démarrage, 0 sur 6        |
|     Module Device Tree, 0 sur 5      |
|     → Commencer Bootloader et Device |
|       Tree                           |
|                                      |
| Points et badges                     |
|   310 points (XP)                    |
|   → Comment gagner des points ?      |
|   First Boot : module Introduction à |
|   Linux terminé                      |
|                                      |
| Sauvegarde                           |
|   Votre progression est enregistrée  |
|   dans ce navigateur, sur cet        |
|   appareil.                          |
|   Votre progression est gardée par   |
|   ce navigateur, qui peut l'effacer, |
|   par exemple après une longue       |
|   absence. Exportez-la pour en avoir |
|   une copie.                         |
|   Sur un appareil partagé, les       |
|   autres utilisateurs de ce          |
|   navigateur peuvent voir et         |
|   modifier votre progression.        |
|   Ce fichier contient vos leçons,    |
|   dates, résultats et questions      |
|   manquées...                        |
|   [ Exporter ma progression ]        |
|   [ Importer une sauvegarde ]        |
|   [ Effacer ma progression ]         |
|   Accueil, parcours et recherche :   |
|   Disponible sans connexion dans ce  |
|   navigateur ou cette application.   |
```

**En mots.** Quatre parties, toujours dans cet ordre : reprendre, progression, points et badges, sauvegarde. Le
bouton de reprise est la première action ; il est lu avec sa leçon : « Aller au quiz : Créer une arborescence ».
La sauvegarde explique d'abord où est la progression et ce qui peut l'effacer, puis propose d'exporter, d'importer
et d'effacer. « Effacer » est loin du bouton de reprise. Les états sont écrits, pas seulement colorés.

Règles : [tableau de bord](../02_FUNCTIONAL_SPECIFICATIONS/USER-001-tableau-de-bord.md) ·
[sauvegarde](../02_FUNCTIONAL_SPECIFICATIONS/USER-001-sauvegarde-locale.md) ·
[export et import](../02_FUNCTIONAL_SPECIFICATIONS/USER-001-export-import.md).

### Ajouter une sauvegarde

```text
| Sauvegarde                           |
|   [ Importer une sauvegarde ]        |
|                                      |
|   Ajouter cette sauvegarde ?         |
|   Sauvegarde du 26 décembre 2026.    |
|   Elle ajoute 5 leçons terminées,    |
|   1 exercice réussi et le badge      |
|   First Boot.                        |
|   Grâce à elle, « Créer une          |
|   arborescence » sera aussi terminée.|
|   Rien de ce qui est sur cet         |
|   appareil ne sera retiré.           |
|   N'ajoutez que votre propre         |
|   sauvegarde : deux progressions     |
|   réunies ne peuvent plus être       |
|   séparées.                          |
|   [ Annuler ]                        |
|   [ Ajouter à ma progression ]       |
```

**En mots.** Le résumé dit la date de la sauvegarde, ce qu'elle ajoute, que rien ne sera retiré et qu'on ne peut
plus séparer deux progressions. Puis « Annuler » et « Ajouter à ma progression ». Il s'affiche dans la page, sous
le bouton. Ce n'est pas une fenêtre. Rien n'est ajouté avant la confirmation.

<a id="parcours"></a>

## Parcours et plan d'un parcours

**Objectif :** choisir un cours, puis voir son ordre.

```text
| Parcours                             |
| → Glossaire   → Ressources           |
|                                      |
| Introduction à Linux                 |
|   Débutant · 6 leçons                |
|   Comprendre de quoi est fait un     |
|   système Linux embarqué.            |
|   Première leçon : Reconnaître un    |
|   système embarqué                   |
|   Terminé, 6 sur 6                   |
|   → Voir le plan : Introduction à    |
|     Linux                            |
|                                      |
| Commandes Linux                      |
|   Débutant · 8 leçons · 1 projet     |
|   ...                                |
```

```text
| → Parcours                           |
| Commandes Linux                      |
|   Se servir du terminal pour lire et |
|   ranger des fichiers.               |
|   Débutant · durée indicative        |
|   Prérequis conseillé :              |
|   → Introduction à Linux             |
|   [ Continuer Commandes Linux ]      |
|                                      |
| Module Commandes Linux               |
|   1 sur 8 terminée                   |
|   Se repérer et ranger               |
|     → Se repérer dans l'arborescence |
|       Terminée                       |
|     → Créer une arborescence         |
|       Exercice réussi, reste le quiz |
|   Lire et chercher                   |
|     Connexion nécessaire             |
|     → Lire et rechercher             |
|       À faire                        |
|   ...                                |
|   Projet : Découvrir un système      |
|     À commencer, 0 étape sur 4       |
|     → Commencer le projet :          |
|       Découvrir un système           |
```

**En mots.** Le premier dessin est la liste des parcours : public, nombre de leçons, objectif, première leçon,
état et lien vers le plan. Le second est un plan : objectif, prérequis, bouton pour continuer, puis le module, ses
chapitres et l'état de chaque leçon. Le module est un cadre ouvert, pas un bouton : seuls les liens s'ouvrent. Le
projet est à sa place, après la leçon qu'il suit, et n'est pas compté parmi les leçons. « Prérequis conseillé » ne
bloque rien. « Connexion nécessaire » est écrit avant le lien, et seulement sans réseau.

Règles : [catalogue](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-catalogue.md) ·
[cartes de modules](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-composants-focus.md).

<a id="lecon"></a>

## Leçon

**Objectif :** lire, essayer, vérifier, puis passer à la suite.

```text
| → Introduction à Linux               |
| → Module Introduction à Linux        |
|                                      |
| Du capteur à l'écran : qui fait quoi |
| sous Linux ?                         |
|   10 minutes · Niveau 0, débutant    |
|   Disponible sans connexion dans ce  |
|   navigateur ou cette application.   |
|                                      |
| À la fin, vous pourrez               |
|   · dire qui mesure, qui transmet et |
|     qui affiche une température ;    |
|   · convertir en degrés Celsius la   |
|     valeur lue par le programme.     |
| Prérequis : aucun                    |
| [ Dans cette leçon ]  (fermé)        |
|                                      |
| Pourquoi l'écran affiche-t-il        |
| 23,5 °C ?                            |
|   Texte. Un noyau (mot souligné)     |
|   gère le matériel...                |
|   +------------------------------+   |
|   | Noyau : partie du système... |   |
|   | → Expliqué dans la leçon     |   |
|   |   « Noyau, GNU, distri-      |   |
|   |   bution... » (nouvel onglet)|   |
|   | → Voir dans le glossaire     |   |
|   |   (nouvel onglet)            |   |
|   | [ Fermer ]                   |   |
|   +------------------------------+   |
|   (schéma, puis son texte)           |
|   Exemple concret : ...              |
|   À retenir : ...                    |
|                                      |
| À vous : ...           (exercice)    |
| Quiz : ...             (quiz)        |
| En résumé                            |
| Pour aller à la source               |
|   → Naming and data format standards |
|     for sysfs files, Linux 6.12, en  |
|     anglais (site externe, nouvel    |
|     onglet)                          |
|     Où trouver l'unité des           |
|     températures.                    |
|                                      |
| Quitter cette page remet le quiz ou  |
| l'exercice au début. Les réussites   |
| déjà enregistrées restent.           |
| → Retour au plan                     |
| → Leçon précédente : Noyau, GNU,     |
|   distribution : qui fournit quoi ?  |
| → Leçon suivante : Linux de bureau   |
|   et Linux embarqué                  |
```

**En mots.** D'abord où l'on est, puis ce que l'on va apprendre, le cours avec son schéma, un exemple concret et
un point à retenir, l'exercice, le quiz, le résumé, les sources et la suite. Une définition s'ouvre dans la page,
juste après le paragraphe ; le focus va au nom de la notion, et « Fermer » ou Échap ramène au mot.

- « Dans cette leçon » est une liste de passages, fermée au départ. S'en servir garde l'essai en cours.
- Le schéma a toujours son texte. S'il s'agit d'étapes, comme le
  [démarrage](../02_FUNCTIONAL_SPECIFICATIONS/LAB-002-demarrage.md), les boutons « Étape précédente » et « Étape
  suivante » sont dessous.
- Après les leçons 14 et 32, un lien vers le projet suit « Leçon suivante » ou « Retour au plan ».
- Leçon déjà terminée : à l'ouverture, on lit sous le titre « Leçon terminée. Tout ce qu'elle demande est
  acquis. », puis la suite.
- Un tableau, un schéma ou du code trop large défile dans son cadre. La page, elle, ne défile pas de côté.

**Écart accepté au cahier §5.3 (DEC-057).** Le cahier place le résumé avant le quiz. Ici, il vient après, comme
dans le [format de leçon](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md) et la
[leçon témoin](../02_FUNCTIONAL_SPECIFICATIONS/exemples/lecture-temperature.md) : les réponses ne sont pas
rappelées juste avant les questions. L'élève peut toujours relire le cours. **Limite :** après un quiz réussi, il
peut passer à la suite sans lire le résumé. Le résumé ne contient donc aucune notion nouvelle, et « À retenir »
reste dans le cours. À observer pendant l'essai.

<a id="exercice"></a>

## Exercice dans le terminal

**Objectif :** essayer sans risque et savoir ce qui manque.

```text
| Exercice : créer une arborescence    |
|   Créez un répertoire logs et, dans  |
|   un répertoire config, un fichier   |
|   vide reseau.conf.                  |
|                                      |
|   Terminal simulé. Vous pouvez       |
|   relire cette leçon sans perdre     |
|   votre essai. Il sera effacé si     |
|   vous rechargez la page ou si vous  |
|   en ouvrez une autre à sa place.    |
|                                      |
|   +------------------------------+   |
|   | /projet $ mkdir logs config  |   |
|   | Bilan : ...                  |   |
|   +------------------------------+   |
|   Commande, dans /projet             |
|   [ touch reseau.conf_____________ ] |
|   [ Envoyer ]     [ Compléter ]      |
|   [ Commande précédente ]            |
|   [ Commande suivante ]              |
|   [ Aide ]                           |
|                                      |
|   [ Vérifier l'exercice ]            |
|   [ Demander un indice ]             |
|   [ Recommencer ]                    |
|   [ Voir le corrigé et terminer cet  |
|     essai ]                          |
```

**En mots.** La consigne, le rappel, les commandes déjà envoyées, le champ, ses boutons, puis les actions de
l'exercice. Le champ porte une étiquette avec le répertoire courant. Dessous : « Envoyer », « Compléter »,
« Commande précédente », « Commande suivante », « Aide ». Puis « Vérifier l'exercice », « Demander un indice »,
« Recommencer », « Voir le corrigé et terminer cet essai ». Tous les boutons marchent au doigt.

- L'indice et le corrigé s'ouvrent sous leur bouton ; le focus va à leur titre.
- Après un envoi par Entrée, le focus reste dans le champ ; par « Envoyer », sur ce bouton.
- Tab sort du terminal et ne complète jamais.

Après « Vérifier l'exercice », le bilan s'affiche sous ce bouton :

```text
|   1 critère sur 2                    |
|   /projet/logs est un répertoire     |
|     Atteint                          |
|   /projet/config/reseau.conf est un  |
|   fichier vide                       |
|     Pas encore atteint. reseau.conf  |
|     existe, mais dans /projet. La    |
|     consigne le demande dans config. |
|   [ Revenir à la commande ]          |
|   Un indice est disponible.          |
```

**En mots.** Le total reçoit le focus et est lu une fois. Puis chaque critère, avec « Atteint » ou « Pas encore
atteint » et son explication. Enfin, « Revenir à la commande » et le rappel qu'un indice existe.

Quand tout est atteint :

```text
|   2 critères sur 2                   |
|   Exercice réussi. 20 points gagnés. |
|   Pour terminer la leçon, il reste le|
|   quiz.                              |
|   → Aller au quiz                    |
```

**En mots.** Le total, la réussite, les points, ce qui reste, puis le lien pour continuer. Si le corrigé est
demandé avant la réussite, il s'affiche, le travail est bloqué et « Recommencer » reste possible.

**Recommencer** ouvre une fenêtre s'il y a un travail à perdre :

```text
| +----------------------------------+ |
| | Recommencer cet exercice ?       | |
| | Les fichiers, les commandes et   | |
| | les réponses de cet exercice     | |
| | seront effacés. Vos réussites    | |
| | enregistrées et les indices      | |
| | ouverts sont conservés.          | |
| | [ Garder mon travail ]           | |
| | [ Recommencer l'exercice ]       | |
| +----------------------------------+ |
```

**En mots.** La fenêtre demande « Recommencer cet exercice ? » et dit ce qui sera effacé, puis ce qui est
conservé. Le choix sans risque vient en premier et reçoit le focus : la touche Entrée l'active. Le reste de la
page est inaccessible et Tab passe d'un bouton à l'autre. Échap et le bouton Retour gardent le travail et ramènent
au bouton de départ ; un appui à côté ne fait rien. Après « Recommencer l'exercice », le focus va au titre de la
consigne.

Les autres fenêtres gardent cette règle, avec leurs propres choix, dans cet ordre :

- effacer sa progression : « Garder ma progression », « Exporter d'abord », « Effacer ma progression » ;
- repartir de zéro : « Garder les données », « Télécharger les données telles quelles », « Repartir de zéro » ;
- ouvrir la nouvelle version : « Rester ici », « Recharger la page ».

**Sans terminal,** le cadre des commandes est remplacé par des champs, des listes de choix ou des boutons pour
ordonner. Un extrait de Device Tree se complète ainsi, champ par champ. Le rappel avant de quitter est alors celui
du quiz. Pour un exercice de lecture, comme dans la leçon ci-dessus, il n'y a pas de bouton « Vérifier » : l'élève
ouvre l'indice s'il le souhaite, puis « Comparer avec le corrigé ». Seul le quiz termine la leçon.

Règles : [exercice](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-exercice.md) ·
[terminal](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-aide-historique.md) ·
[vérification](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-verification.md) ·
[recommencer](../02_FUNCTIONAL_SPECIFICATIONS/LAB-001-reinitialisation.md).

<a id="quiz"></a>

## Quiz

**Objectif :** vérifier ce que l'on a compris, puis comprendre ses erreurs.

```text
| Quiz : Du capteur à l'écran...       |
|   3 questions. Il faut 3 réponses    |
|   justes pour réussir. Vous pouvez   |
|   recommencer autant que voulu.      |
|   Quitter cette page remet le quiz   |
|   ou l'exercice au début. Les        |
|   réussites déjà enregistrées        |
|   restent.                           |
|                                      |
|   Question 1 sur 3                   |
|   Même carte, même unité : le        |
|   programme lit 8500. Quelle         |
|   température afficher ?             |
|   Température, en °C                 |
|   [ 85____ ]                         |
|                                      |
|   Question 2 sur 3                   |
|   Qui fait quoi ?                    |
|   Dialogue avec le composant sur le  |
|   bus I²C                            |
|   [ Choisir : capteur, pilote,       |
|     application ]                    |
|   ...                                |
|   Question 3 sur 3                   |
|   On veut afficher « Température :   |
|   23,5 degrés » au lieu de           |
|   « 23,5 °C ». Que faut-il           |
|   modifier ?                         |
|   ( ) le capteur                     |
|   ( ) le pilote                      |
|   ( ) l'application                  |
|                                      |
|   [ Envoyer mes réponses ]           |
|   [ Voir le corrigé et terminer      |
|     cette tentative ]                |
```

Après l'envoi :

```text
| Quiz : Du capteur à l'écran...       |
|   2 sur 3                            |
|   À revoir : convertir la valeur lue |
|                                      |
|   Question 1 : faux                  |
|   Votre réponse : 85 °C              |
|   Bonne réponse : 8,5 °C             |
|   85 correspond à une division par   |
|   100. L'unité est le millième de    |
|   degré : 8 500 ÷ 1 000 = 8,5 °C.    |
|   → À relire : « À vous :            |
|     interpréter une lecture »        |
|                                      |
|   Question 2 : juste                 |
|   ...                                |
|   [ Recommencer ]                    |
```

**En mots.** Toutes les questions sont sur la même page et partent ensemble. Après l'envoi, le score vient en
premier et reçoit le focus, puis chaque question avec la réponse donnée, la bonne réponse et l'explication.
« Faux » et « juste » sont écrits. Dans le cours, un lien « Revenir à la question 1 » suit le titre du passage
relu.

S'il manque une réponse, ou si une valeur n'est pas un nombre, rien n'est envoyé : le message nomme la question, à
côté du champ concerné, qui reçoit le focus. Les autres réponses restent en place. Après « Recommencer », le focus
va à la première question.

Quand c'est réussi, la suite vient avant les explications :

```text
| Quiz : Du capteur à l'écran...       |
|   3 sur 3                            |
|   Quiz réussi. Leçon terminée.       |
|   30 points gagnés.                  |
|   → Leçon suivante : Linux de bureau |
|     et Linux embarqué                |
|   (explications des questions)       |
|   [ Recommencer ]                    |
```

**En mots.** Score, message, suite, explications, puis « Recommencer ». La suite dépend de ce qui reste : « Aller
à l'exercice », « Leçon suivante », ou « Retour au plan » s'il n'y a pas de leçon suivante. Après la leçon 14 ou
32, un second lien mène au projet.

| Autre cas | Ce que l'on voit |
| --- | --- |
| Corrigé demandé avant l'envoi | Explications sans score, réponses bloquées, `[ Commencer une nouvelle tentative ]` |
| Quiz réussi une nouvelle fois | « Quiz réussi. Vous l'aviez déjà réussi. » |
| Échec après une réussite | « 1 sur 3. Votre réussite est conservée. » |

Règles : [quiz](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-quiz.md) ·
[correction](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-correction.md) ·
[réussite](../02_FUNCTIONAL_SPECIFICATIONS/EDU-002-reussite.md).

<a id="projet"></a>

## Projet et étape

**Objectif :** mener un travail plus long, en plusieurs fois.

```text
| → Commandes Linux                    |
| Projet : Découvrir un système        |
|   En cours, 2 étapes sur 4           |
|   [ Continuer : étape 3 ]            |
|                                      |
| Le contexte                          |
|   Système fictif, terminal simulé... |
| Pour vous aider                      |
|   → Lire et rechercher               |
| Ce qui est demandé                   |
|   → Étape 1. Où sont les fichiers ?  |
|     Ce que vous montrez : se repérer |
|     dans les fichiers d'un système   |
|     Ce que le site vérifie : ...     |
|     État : Réussie                   |
|   → Étape 2. ...                     |
|   → Étape 3. Quel matériel ?         |
|     ...                              |
|     État : À faire                   |
|   → Étape 4. ...                     |
|   Ce projet vous entraîne. Il ne     |
|   certifie pas un niveau.            |
| Votre production                     |
|   Fiche du système                   |
|   Fichiers : (rempli)                |
|   Périphériques : À compléter        |
```

**En mots.** L'état et l'action d'abord, puis le contexte, l'aide, la grille et la production. La grille est une
suite de blocs sur téléphone. Sur ordinateur, c'est un tableau.

Une **étape** reprend l'écran d'[exercice](#exercice), avec un lien de retour au projet en haut. Une différence :
une leçon à relire s'ouvre ailleurs, avec « Relire la leçon… (nouvel onglet) ». Juste avant ce lien, une phrase
dit comment revenir et prévient que l'étape repart du début si le navigateur la recharge. Après la réussite :

```text
|   Étape 3 réussie. La rubrique       |
|   Périphériques de votre fiche est   |
|   remplie. Étapes réussies : 3 sur 4.|
|   → Étape suivante : Qui fait quoi ? |
|   → Voir la fiche                    |
```

**En mots.** Le message reçoit le focus et est lu une fois. Il nomme l'étape, la rubrique remplie et le total.
Puis « Étape suivante » et « Voir la fiche ».

Règles : [projets](../02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-regles-communes.md).

## Recherche, glossaire, ressources

**Objectif :** retrouver une explication, un mot ou une source sans perdre son travail.

```text
| Rechercher                           |
|   Que cherchez-vous ?                |
|   [ CHMOD__________ ] [ Rechercher ] |
|                                      |
|   2 résultats pour « CHMOD »         |
|   → chmod · Commande                 |
|     Changer les droits d'un fichier. |
|     Expliquée dans la leçon « Qui    |
|     peut lire ce fichier ? ».        |
|   → Qui peut lire ce fichier ?       |
|     Leçon, parcours Commandes Linux  |
|     Lire les droits d'un fichier,    |
|     puis les corriger.               |
```

```text
| Glossaire                            |
|   Aller à une lettre                 |
|   → A  → B  → C  → D ...             |
|   D                                  |
|   Droits                             |
|     Aussi appelés : permissions      |
|     Définition, exemple              |
|     → Expliqué dans la leçon « Qui   |
|       peut lire ce fichier ? »       |
```

```text
| Ressources                           |
|   Utilisées dans les cours           |
|   Documentation du noyau Linux       |
|     Projet du noyau Linux ·          |
|     en anglais ·                     |
|     version des cours : 6.12         |
|     → Ouvrir la version des cours    |
|       (site externe, nouvel onglet)  |
|     Citée par : → Du capteur à       |
|     l'écran                          |
|   Pour aller plus loin               |
|   ...                                |
|   → Signaler un lien (site externe,  |
|     nouvel onglet)                   |
```

**En mots.** Trois listes verticales. La recherche commence par le champ « Que cherchez-vous ? » ; ensuite, le
nombre de résultats reçoit le focus. Un résultat dit son type et sa phrase. Le glossaire commence par ses
lettres ; chaque notion a ses autres noms, sa définition et sa leçon. Une fiche de ressource donne sa langue et sa
version avant le lien. Sans résultat, la page propose un mot proche, les cours et le glossaire.

Règles : [recherche](../02_FUNCTIONAL_SPECIFICATIONS/EDU-003-recherche.md) ·
[glossaire](../02_FUNCTIONAL_SPECIFICATIONS/EDU-003-glossaire.md) ·
[ressources](../02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md).

**Trois pages de texte** complètent le site : « Comment gagner des points ? », avec le tableau du
[barème](../02_FUNCTIONAL_SPECIFICATIONS/GAME-001-bareme.md) ;
[« Crédits et licences »](../02_FUNCTIONAL_SPECIFICATIONS/OSS-001-licence-attribution.md), avec « Vos données » ;
[« Nouveautés »](../02_FUNCTIONAL_SPECIFICATIONS/OSS-001-versions-livraison.md), la version affichée d'abord. Un
titre, des parties courtes, pas de dessin à part.

## Quand quelque chose manque

Un problème local s'explique sur place. Il ne remplace jamais toute la page.

| Situation | Où ? | Ce que l'on voit |
| --- | --- | --- |
| Attente de plus d'une seconde | À la place du contenu attendu | « Chargement de votre progression… », jamais un zéro |
| Page trop longue à venir, 30 secondes | Au même endroit | « Le chargement prend plus de temps que prévu. Vous pouvez attendre ou relancer. » `[ Relancer le chargement ]` |
| Réussite non enregistrée | Sous le score ou le bilan | « Non enregistré sur cet appareil » `[ Réessayer ]`, lu « Réessayer d'enregistrer » |
| Progression illisible | À la place de « Reprendre » | « Votre progression ne peut pas être lue sur cet appareil. » `[ Réessayer ]`, « Autres solutions », lien vers les parcours |
| Stockage inaccessible | Au même endroit | Même message, `[ Réessayer ]` et lien vers les parcours, sans « Autres solutions » |
| Progression d'une version plus récente | Au même endroit | « Votre progression a été enregistrée par une version plus récente du site. Rechargez la page. » Ni réessai, ni effacement |
| Leçon non gardée, sans réseau | Avant son lien | « Connexion nécessaire » ; le lien reste utilisable |
| Préparation hors connexion ratée | Sous le titre de la leçon | « L'enregistrement hors connexion n'a pas abouti. » `[ Réessayer la préparation ]` |
| Page non gardée, sans réseau | À la place de la page | « Une connexion est nécessaire pour ouvrir cette page. » `[ Réessayer ]` |
| Exercice impossible à vérifier | Près de « Vérifier l'exercice » | « La vérification n'a pas pu être effectuée. Votre travail est conservé dans cette page. » `[ Réessayer la vérification ]` |
| Sauvegarde refusée | Sous « Importer une sauvegarde » | La raison, puis « Votre progression n'a pas changé. » |
| Aucun cours publié | À la place de la liste | « Aucun parcours publié », sans bouton « Commencer » |
| Tout est terminé | Dans « Reprendre » | « Toutes les leçons publiées sont terminées », lien pour réviser, projets restants avec leur lien |
| Recherche sans résultat | Sous le champ | « Aucun résultat pour… », un mot proche s'il existe, liens vers les cours et le glossaire |
| Le site ne démarre plus après une mise à jour | À la place de la page | « Le site n'a pas pu démarrer après la mise à jour. Réessayez sans effacer les données du site. » `[ Réessayer l'ouverture ]` |
| Nouvelle version prête | Au début du contenu | « Une nouvelle version du site est prête… » `[ Ouvrir la nouvelle version ]` |

Et si la page elle-même n'existe pas :

```text
| Cette page n'existe pas.             |
|   Vérifiez l'adresse, ou cherchez le |
|   sujet.                             |
|   → Rechercher                       |
|   → Voir les parcours                |
```

**En mots.** L'en-tête et la navigation restent là. Pour un contenu retiré, le titre devient « Cette leçon n'est
plus publiée. », son remplacement vient en premier et la page rappelle : « Votre progression est conservée. »

Règles : [états et erreurs](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-etats-erreurs.md) ·
[adresses](../02_FUNCTIONAL_SPECIFICATIONS/CORE-001-adresses.md) ·
[hors connexion](../02_FUNCTIONAL_SPECIFICATIONS/CORE-001-cache.md) ·
[mise à jour](../02_FUNCTIONAL_SPECIFICATIONS/CORE-001-mise-a-jour.md).

## Vérifier ces maquettes avant de développer

**Rien n'a encore été essayé.** Montrer les dessins, sur papier ou à l'écran, à une personne qui débute et ne
connaît pas le projet. Montrer un dessin à la fois, sans le texte « En mots ». Expliquer seulement les signes,
avec la liste donnée au début de cette page. Avant la tâche du quiz, lui faire lire la leçon témoin. Donner ces
tâches sans l'aider :

| Tâche | Réussi si… |
| --- | --- |
| « Vous revenez le lendemain. Que faites-vous ? » | Elle montre le bouton de « Reprendre ». |
| « Où trouver le sens du mot *noyau* pendant un exercice ? » | Elle touche le mot souligné dans le cours, ou ouvre le glossaire. Elle sait que son exercice n'est pas perdu. |
| « L'exercice dit 1 critère sur 2. Que manque-t-il ? Que pouvez-vous faire ? » | Elle dit que le fichier n'est pas dans `config`. Elle sait qu'elle peut corriger, ou demander un indice. |
| « Vous avez réussi l'exercice. La leçon est-elle finie ? » | Elle répond non et montre « Aller au quiz ». |
| « Le quiz dit 2 sur 3. Que s'est-il passé ? Et si le programme lisait 12000 ? » | Elle dit que la première réponse était fausse, puis répond 12 °C en expliquant la division par 1 000. |
| « Vous avez réussi le quiz. Que faites-vous ? » | Elle montre « Leçon suivante ». Noter si elle cherche ou lit le résumé. |
| « Où en êtes-vous dans ce projet ? » | Elle dit 2 étapes sur 4 et montre « Continuer : étape 3 ». |
| « Vous changez de téléphone. Comment garder vos acquis ? » | Elle trouve « Sauvegarde », puis « Exporter ma progression ». |
| « Il est écrit : Non enregistré sur cet appareil. Que faites-vous ? » | Elle choisit de réessayer, sans recharger la page. |

Noter ce qui l'a fait hésiter, pas son nom. Si une tâche échoue, corriger le dessin et le faire essayer à une
autre personne. Cet essai vérifie que l'on comprend les écrans, pas que l'on apprend Linux.

**Sans les dessins.** Lire à une autre personne, dans l'ordre, les titres, messages et boutons de chaque écran,
puis son texte « En mots ». Lui demander les mêmes tâches.

Les tests du site fini restent ceux des fiches, surtout TEST-UI-001-01 à TEST-UI-001-45.

## Choix acceptés (DEC-057)

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Barre du bas collée à l'écran, rangée en fin de page quand la place manque ou que « Menu » est ouvert | Toujours sous le pouce, sans cacher un champ. | Barre toujours en fin de page. |
| « Rechercher » et « Affichage » toujours visibles en haut, sauf si la place manque | L'aide reste à portée ; on voit à la fois le bouton et le passage lu. | Tout l'en-tête défile ; il faut alors changer la règle du retour au passage lu (UI-001-F02). |
| Navigation lue à la fin de la page sur téléphone, **ce qui précise `USER-001-F01`** | L'ordre lu est celui que l'on voit ; un raccourci y mène. | Navigation lue avant le contenu, alors qu'elle est affichée en bas. |
| Une seule colonne de lecture, terminal sous la consigne, même sur ordinateur | Même ordre partout ; un seul écran à concevoir. Limite : une longue consigne peut sortir de l'écran pendant la saisie. | Consigne à gauche, terminal à droite sur grand écran. |
| Résumé après le quiz, **écart au cahier §5.3** | Les réponses ne sont pas rappelées juste avant les questions. Comme la leçon témoin. Limite : un élève qui réussit peut sauter le résumé. | Résumé avant le quiz, comme le cahier. |
| « Dans cette leçon » fermé au départ | Le cours commence plus haut sur téléphone. | Liste toujours ouverte. |
| Toutes les questions du quiz sur une page | On peut revenir sur une réponse avant l'envoi. Il n'y a qu'un envoi par tentative, mais autant de tentatives que voulu. | Une question par écran. |
| Titre de l'accueil « Votre apprentissage » et phrase « Apprenez le Linux® embarqué pas à pas, sans compte ni matériel. » | Dit ce que fait le site et ce qu'il ne demande pas. | Nom du site en titre. |
| Titre « Les parcours » sur l'accueil, à la première visite, **ce qui complète `USER-001-F01`** | Sépare la première leçon de la liste des cours. | Liste sans titre. |
| Phrase en tête du quiz : « 3 questions. Il faut 3 réponses justes pour réussir. Vous pouvez recommencer autant que voulu. » | Règle connue avant de répondre. | Règle affichée seulement avec le score. |
| Bas de page : « Installer le site », « Crédits et licences », « Nouveautés » | Réunit trois accès déjà acceptés, dans un ordre fixe. | Les mettre dans « Menu ». |
| Dessins en texte dans le dépôt | Se lisent, se comparent et se corrigent dans une proposition de modification, sans logiciel. | Fichiers d'un outil de dessin. |

## Relectures

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-exigences` | **Bloquant :** la suite manquait après un quiz réussi. États et textes oubliés. | Suite dessinée avant les explications ; textes des fiches repris. |
| `ela-ux-navigation` | En-tête et barre du bas mal définis ; pas d'exemple sur ordinateur ni d'état vide. | Règles, exemple et états ajoutés. |
| `ela-accessibilite` | Ordre de lecture, titres et focus absents ; descriptions incomplètes. | Partie « Ordre de lecture et titres », descriptions complétées. |
| `ela-pedagogie` | Limite du résumé après le quiz non dite ; essai trop loin de l'apprentissage. | Limite écrite, tâches ajoutées. |

Contre-relecture favorable des quatre profils. Dernières retouches reprises de leurs textes, sans nouvelle
relecture. Le mainteneur a accepté les choix (DEC-057). Aucun essai n'a été fait.

## Passation

- **Identité visuelle, lot suivant de la phase 3 :** couleurs avec leurs contrastes, police, espaces, aspect des
  boutons, états et cadres de code.
- **DEC-003 :** ces écrans ne choisissent aucun outil. La barre du bas et le clavier virtuel sont à essayer sur de
  vrais téléphones.
- **Après le lancement :** notes, révisions, défis, niveaux et anglais auront leurs écrans avec leur lot.

**Suite :** identité visuelle, puis architecture (phase 4, DEC-003).
