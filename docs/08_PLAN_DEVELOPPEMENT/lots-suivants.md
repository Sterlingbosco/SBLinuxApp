# Lots 2 à 6 : du premier essai à la version 1.0.0

Phase documentaire 8 · **Accepté le 31 décembre 2026 (DEC-062), rien n'est développé** · Suite du
[plan de développement](plan-de-developpement.md), qui explique les colonnes et la règle « fini », et des
[lots 0 et 1](premier-lot.md).

**◆** : le fichier est sensible, le mainteneur lit la PR avant la fusion.
**Partielle** : la tâche ne termine pas encore la tâche fonctionnelle.
**partiels** : ces cas sont joués pour la partie possible, puis terminés par la tâche indiquée.
**P07**, par exemple, renvoie à une preuve numérotée du [contrat du terminal](../06_LABS/terminal-simule.md) ou
des [illustrations](../06_LABS/visualisations.md).

Ces tâches seront relues après le bilan de la preuve (1.44) : ce que la preuve apprend peut en changer la taille ou l'ordre.

## Lot 2 — Des contenus contrôlés

**Objectif :** refuser une erreur avant l'élève, pour chaque nature de contenu. Chaque contrôle est fini avant les contenus qui l'emploient ; la note de relecture (2.12) l'est avant la publication.

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **2.1** Suivre les identifiants et adresses | Une seule liste ; ligne supprimée, réutilisée ou en double refusée ; renvois fabriqués. | `outils/`, `contenu/identifiants.yaml` ◆ | 1.44 | L | Critique |
| **2.2** Contrôler les parcours | Une leçon dans un seul module, aucun prérequis en boucle, volumes et couverture du lancement. | `outils/` ◆ | 2.1 | M | Critique |
| **2.3** Finir le contrôle des leçons | Toutes les règles de TEST-OPS-001-52 à 55, avec exemple juste et faux. | `outils/` ◆ | 2.1 | M | Critique |
| **2.4** Contrôler les corrections | Passage à relire présent, erreur prévue jamais juste, textes complets. | `outils/` ◆ | 2.3 | M | Critique |
| **2.5** Contrôler un exercice de terminal | Rejouer le corrigé, une autre démarche et chaque erreur prévue. | `outils/` ◆ | 2.3 | M | Haute |
| **2.6** Contrôler les figures | Description, source, droits ; SVG sans contenu actif ni référence extérieure. | `outils/` ◆ | 2.3 | M | Critique |
| **2.7** Contrôler les projets | Étapes, critères, corrigés, grille, parties de la production. | `outils/` ◆ | 2.5 | M | Haute |
| **2.8** Contrôler notions et ressources | Longueur, source, langue, version, adresse `https`. | `outils/` ◆ | 2.1 | M | Normale |
| **2.9** Contrôler points et badges | Barème complet, badge lié à un module réel. | `outils/` ◆ | 2.2 | S | Normale |
| **2.10** Séparer textes et règles | Texte absent refusé ; langue inventée pour les essais, refusée à la publication. | `outils/`, `textes/fr/` ◆ | 2.3 | M | Haute |
| **2.11** Décrire un élément repris | Une fiche et un texte de licence par élément ; sans fiche, refus. | `licences/`, `outils/` ◆ | 2.3 | M | Critique |
| **2.12** Noter les relectures | Empreinte, « forme seulement », « retrait seulement », « même sens ». Seul le mainteneur accepte ces lignes. | `outils/`, `contenu/relectures.yaml` ◆ | 2.4, 2.11 | L | Critique |

**Fiches et recette du lot**

| Tâche | Exigences et tâches fonctionnelles | Cas de recette à réussir à la fin de la tâche |
| --- | --- | --- |
| 2.1 | OPS-001-T05, GAME-001-T06, CORE-001-T04 | TEST-OPS-001-21, 22 ; TEST-GAME-001-16 ; TEST-CORE-001-07 |
| 2.2 | EDU-001-T01, T06, T07 | TEST-EDU-001-01, 06, 07 |
| 2.3 | OPS-001-T04, EDU-002-T01, T05, T10 | TEST-OPS-001-18 à 20, 48, 51 à 55 ; TEST-EDU-002-01, 06, 17, 18 |
| 2.4 | EDU-002-T17 | TEST-EDU-002-34, 35 |
| 2.5 | LAB-001-T18, T27 | TEST-LAB-001-39 ; contrat du terminal, P11 |
| 2.6 | UI-001-T20, LAB-002-T05, T10, T21 | TEST-OPS-001-60 ; TEST-UI-001-56, 57, 59 ; TEST-LAB-002-11, 12, 23 à 26 ; contrat des illustrations, P09 |
| 2.7 | PROJ-001-T10 | TEST-PROJ-001-26 |
| 2.8 | EDU-003-T08, EDU-001-T09 | Partielle. Exemple juste et faux par règle ; la relecture des notions vient en 5.8 |
| 2.9 | GAME-001-T02, T08 | TEST-GAME-001-04, 05, 24 |
| 2.10 | I18N-001-T01, T02, T03 | TEST-I18N-001-04 à 07, 09 ; **partiels :** TEST-I18N-001-01, 02 (fin en 3.7) ; TEST-I18N-001-03, 08 (fin en 4.10) |
| 2.11 | OSS-001-T01 | TEST-OSS-001-01, 02 |
| 2.12 | OPS-001-T06 | TEST-OPS-001-23, 24, 30 |

## Lot 3 — Le parcours de l'élève

**Objectif :** trouver sa leçon, voir où il en est et garder ses acquis.

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **3.1** Afficher les parcours et le plan | Ordre, durée, prérequis conseillés, première leçon. Aucun blocage. | `src/pages/`, `src/gabarits/` ◆ | 1.44 | M | Critique |
| **3.2** Faire l'accueil | Première visite, reprise, points, états distincts : vide, attente, erreur. | `src/activites/`, `src/pages/` | 3.1 | L | Critique |
| **3.3** Uniformiser attentes et erreurs | Un message par cause, une action utile, sans dépendre de la couleur. | `src/gabarits/` ◆, `src/activites/` | 1.44 | M | Haute |
| **3.4** Finir panneaux et confirmations | Focus, Échap, retour au bouton, rien d'effacé par erreur. | `src/gabarits/` ◆ | 1.44 | M | Haute |
| **3.5** Faire le panneau Affichage | Taille du texte et animations, sans perdre un essai en cours. | `src/gabarits/` ◆ | 3.4 | M | Normale |
| **3.6** Exporter la progression | Fichier lisible, avertissements avant l'envoi vers l'appareil. | `src/activites/`, `src/donnees/` | 3.2 | M | Haute |
| **3.7** Importer une sauvegarde | Contrôler, montrer, puis ajouter après accord. Un refus ne change rien. | `src/activites/`, `src/donnees/` | 2.10, 3.6, 3.4 | L | Haute |
| **3.8** Effacer ou repartir de zéro | Confirmation claire, « Exporter d'abord », message si la suppression échoue. | `src/activites/` | 3.6, 3.4 | M | Haute |
| **3.9** Montrer barème et badges | Règles expliquées, badges obtenus ou non, reconnaissables sans couleur. | `src/pages/`, `src/activites/` | 3.2 | M | Normale |
| **3.10** Expliquer une page absente | Adresse inconnue, changée ou retirée ; navigation utilisable sans script. | `src/pages/`, `outils/` ◆ | 2.1, 3.1 | M | Haute |
| **3.11** Proposer l'installation | Volet discret, guide manuel, différence entre « installé » et « hors ligne ». | `src/gabarits/` ◆, `src/hors-connexion/` ◆ | 3.4 | M | Normale |
| **3.12** Relire un passage et revenir | Depuis une correction ; une nouvelle version du contenu garde les acquis. | `src/activites/` | 3.3 | M | Normale |

**Fiches et recette du lot**

| Tâche | Exigences et tâches fonctionnelles | Cas de recette à réussir à la fin de la tâche |
| --- | --- | --- |
| 3.1 | EDU-001-T02, T03, T05, UI-001-T03, T09 | TEST-EDU-001-02, 03, 05 ; TEST-UI-001-05 à 07, 26, 27 |
| 3.2 | USER-001-T01, T02, T03, T04 | TEST-GAME-001-01, 11, 19, 21 ; TEST-USER-001-01 à 16, 21, 55 ; TEST-CORE-001-42 |
| 3.3 | UI-001-T11, T12, T14, T15 | TEST-UI-001-32 à 34, 36, 37, 40, 43 à 45, 66 ; **partiels :** TEST-UI-001-21 (fin en 3.7) ; TEST-UI-001-24 (fin en 3.8) ; TEST-UI-001-65 (fin en 4.12) |
| 3.4 | UI-001-T07, T08, T10 | TEST-UI-001-19, 20, 22, 23, 25, 28 à 31, 60 à 62, 64 |
| 3.5 | USER-001-T14, T16, UI-001-T17 | TEST-USER-001-45 à 53 ; TEST-UI-001-03, 49 à 51, 63 |
| 3.6 | USER-001-T10 | TEST-USER-001-33 à 35, 60 |
| 3.7 | USER-001-T11, T12, T13 | TEST-EDU-002-59, 60, 63 ; TEST-GAME-001-14, 23 ; TEST-USER-001-36 à 42, 44, 59, 61 ; TEST-UI-001-21, 41 ; TEST-I18N-001-01, 02 ; **partiels :** TEST-USER-001-43 (fin en 3.8) |
| 3.8 | USER-001-T08, T09 | TEST-GAME-001-12 ; TEST-USER-001-28 à 30, 32, 43, 57, 58 ; TEST-UI-001-24 |
| 3.9 | GAME-001-T03, T09 | TEST-GAME-001-06, 07, 25, 26 |
| 3.10 | CORE-001-T03, EDU-001-T04, UI-001-T05 | TEST-CORE-001-05, 06, 08 ; TEST-EDU-001-04 ; TEST-UI-001-12, 13, 15 |
| 3.11 | CORE-001-T06, T07, T08 | TEST-CORE-001-11 à 20 |
| 3.12 | EDU-002-T19, T23 | TEST-EDU-002-40, 51 à 53, 57, 61 |

## Lot 4 — Découvrir, illustrer, faire un projet

**Objectif :** ajouter ce qui manque aux 32 leçons et aux deux projets.

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **4.1** Ajouter les exercices sans terminal | Ordre, lignes à repérer, texte à trous, mêmes règles de vérification. | `src/regles/`, `src/activites/` | 1.44 | L | Haute |
| **4.2** Ajouter l'exercice de lecture | L'élève compare lui-même ; rien n'est compté comme réussi. | `src/activites/` | 4.1 | S | Haute |
| **4.3** Comparer les mots cherchés | Accents, pluriels, noms de commandes, aide quand rien n'est trouvé. | `src/regles/` | 1.44 | M | Normale |
| **4.4** Faire la page de recherche | Index fabriqué, résultats annoncés, usage sans réseau. Les mots cherchés ne quittent pas l'appareil. | `outils/` ◆, `src/activites/`, `src/pages/` | 4.3, 2.8 | M | Normale |
| **4.5** Faire le glossaire | Liste, lettres, liens vers les leçons. | `src/pages/` | 2.8 | S | Normale |
| **4.6** Ouvrir une définition sur place | Sans quitter l'exercice, focus rendu au mot. | `src/gabarits/` ◆ | 4.5, 3.4 | M | Normale |
| **4.7** Faire la page des ressources | Version, langue, lien externe sûr, lien douteux retiré. | `src/pages/` | 2.8 | S | Normale |
| **4.8** Reconnaître étapes et projets | Une étape ou un projet terminé une seule fois. | `src/regles/` | 1.44 | M | Haute |
| **4.9** Afficher un projet et sa production | Étapes, grille, fichier composé avec les seules étapes réussies. | `src/pages/`, `src/activites/` | 4.8, 4.1, 2.7 | L | Haute |
| **4.10** Relier les projets au reste | Accueil, plan, fin de la leçon 14 ou 32. | `src/activites/` | 4.9, 3.2 | S | Normale |
| **4.11** Fabriquer une figure | Texte complet dans la page, image à part. Perdre l'image ne perd pas l'explication. | `src/gabarits/` ◆, `outils/` ◆ | 2.6 | M | Critique |
| **4.12** Parcourir le démarrage par étapes | Six cartes lisibles sans script ; « précédent » et « suivant » en plus. | `src/activites/` | 4.11 | M | Critique |
| **4.13** Montrer un Device Tree et le lien au noyau | Liste, repères et tableaux. Aucune analyse automatique. | `src/gabarits/` ◆ | 4.11 | M | Critique |
| **4.14** Simuler `cat`, `grep`, `find` | Formes acceptées seulement ; « aucune correspondance » distingué d'une erreur. Pas nécessaire à la preuve. | `src/regles/` | 1.44 | M | Haute |
| **4.15** Simuler `chmod` et `ps` | Droits en trois chiffres ; la liste de `ps` est dite fictive. | `src/regles/` | 4.14 | S | Haute |

**Fiches et recette du lot**

| Tâche | Exigences et tâches fonctionnelles | Cas de recette à réussir à la fin de la tâche |
| --- | --- | --- |
| 4.1 | EDU-002-T11, T15, T16 | TEST-UI-001-17 ; TEST-EDU-002-19 à 22, 28 à 31, 44 |
| 4.2 | EDU-002-T14 | TEST-EDU-002-05, 27 |
| 4.3 | EDU-003-T01, T02 | TEST-EDU-003-01 à 04 |
| 4.4 | EDU-003-T03, T04, T05 | TEST-EDU-003-05 à 12 |
| 4.5 | EDU-003-T07 | TEST-EDU-003-16, 17 |
| 4.6 | EDU-003-T06 | TEST-EDU-003-13 à 15 |
| 4.7 | EDU-001-T08 | TEST-EDU-001-08, 09, 11 ; **partiels :** TEST-EDU-001-10 (fin en 4.9) |
| 4.8 | PROJ-001-T07 | TEST-PROJ-001-17 à 22 |
| 4.9 | PROJ-001-T08 | TEST-CORE-001-21, 23 ; TEST-EDU-001-10 ; TEST-PROJ-001-23, 24, 27 |
| 4.10 | PROJ-001-T09 | TEST-I18N-001-03, 08 ; TEST-PROJ-001-25 |
| 4.11 | LAB-002-T17, T18, T20, UI-001-T16, T19 | contrat des illustrations, P01, 03, 04, 07, 08 ; TEST-UI-001-46 à 48, 54, 55 |
| 4.12 | LAB-002-T03, T04, UI-001-T18 | TEST-UI-001-52, 53, 58, 65 ; contrat des illustrations, P02 ; TEST-LAB-002-06 à 10 |
| 4.13 | LAB-002-T07, T09, T15 | contrat des illustrations, P10 ; TEST-LAB-002-14 à 16, 18, 21, 22, 36 à 38 |
| 4.14 | LAB-001-T10, T24 | contrat du terminal, P02, 07 ; TEST-LAB-001-12, 13, 16, 57 |
| 4.15 | LAB-001-T09, T10, T23 | contrat du terminal, P13 ; TEST-LAB-001-09, 11, 14, 15, 17, 31, 36, 43, 53 |

## Lot 5 — Écrire les cours

**Objectif :** 32 leçons et deux projets, d'après les plans de phase 7. Une PR par leçon, avec sa relecture.

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **5.1** Écrire Introduction à Linux | Leçons 1 à 6, dont la leçon témoin corrigée après son essai. | `contenu/fr/`, `contenu/identifiants.yaml`, `contenu/relectures.yaml` ◆ | 0.5, 1.44, 2.4, 3.1, 4.2, 4.4 | L | Critique |
| **5.2** Écrire Commandes Linux | Leçons 7 à 14 ; chaque corrigé rejoué par le contrôle. | `contenu/fr/`, `contenu/identifiants.yaml`, `contenu/relectures.yaml` ◆ | 5.1, 2.5, 4.15 | L | Critique |
| **5.3** Écrire Architecture Kernel | Leçons 15 à 21, sources Linux 6.12. | `contenu/fr/`, `contenu/identifiants.yaml`, `contenu/relectures.yaml` ◆ | 2.5, 4.1, 4.13, 4.15, 5.1 | L | Critique |
| **5.4** Écrire Démarrage | Leçons 22 à 27 et la figure du démarrage. | `contenu/fr/`, `contenu/identifiants.yaml`, `contenu/relectures.yaml` ◆ | 5.1, 4.1, 4.12 | L | Critique |
| **5.5** Écrire Device Tree | Leçons 28 à 32, figures ; extraits vérifiés avec `dtc`. | `contenu/fr/`, `contenu/identifiants.yaml`, `contenu/relectures.yaml` ◆ | 5.1, 4.1, 4.13 | L | Critique |
| **5.6** Écrire le projet 1 | Système fictif, quatre étapes, fiche. Une fois la relecture notée, le contenu passe à « à publier ». | `contenu/fr/projets/`, `contenu/identifiants.yaml`, `contenu/relectures.yaml` ◆ | 2.12, 4.9, 5.2 | L | Haute |
| **5.7** Écrire le projet 2 | Fichiers fournis passés à `dtc` et `dt-validate`. Une fois la relecture notée, le contenu passe à « à publier ». | `contenu/fr/projets/`, `contenu/identifiants.yaml`, `contenu/relectures.yaml` ◆ | 2.12, 4.9, 5.5 | L | Critique |
| **5.8** Écrire glossaire et ressources | 59 notions relues par une personne qui connaît Linux ; adresses ouvertes par une personne. Une fois la relecture notée, le contenu passe à « à publier ». | `contenu/fr/`, `contenu/identifiants.yaml`, `contenu/relectures.yaml` ◆ | 2.8, 2.12 | L | Haute |
| **5.9** Vérifier que les corrections aident | Des débutants essaient au moins une leçon par module ; leurs difficultés sont corrigées. Les leçons relues passent à « à publier ». | comptes rendus sans donnée personnelle | 2.12, 5.2, 5.3, 5.4, 5.5 | L | **Personne** |

**Fiches et recette du lot**

| Tâche | Exigences et tâches fonctionnelles | Cas de recette à réussir à la fin de la tâche |
| --- | --- | --- |
| 5.1 | EDU-002-T02, T03 | Partielle. Pour chaque leçon : contrôles du lot 2, plan de phase 7 suivi. Elle reste en brouillon jusqu'à sa relecture, notée avec 2.12 ; TEST-OPS-001-59 |
| 5.2 | EDU-002-T02, T03 | Partielle. Même chose ; TEST-LAB-001-09 rejoué avec la leçon 8 |
| 5.3 | EDU-002-T02, T03, LAB-002-T11, T13, T14 | Partielle. Même chose ; TEST-EDU-002-02, 03 |
| 5.4 | EDU-002-T03, LAB-002-T01, T02 | TEST-LAB-002-01 à 05 |
| 5.5 | EDU-002-T03, LAB-002-T06, T08, T11, T12, T13, T14 | TEST-EDU-002-04 ; TEST-LAB-002-13, 17, 19, 20, 27 à 35 |
| 5.6 | PROJ-001-T01, T02, T03 | TEST-PROJ-001-01 à 08 |
| 5.7 | PROJ-001-T04, T05, T06, LAB-002-T19 | TEST-PROJ-001-09 à 16 ; contrat des illustrations, P05, 06 |
| 5.8 | EDU-003-T08, EDU-001-T09 | TEST-EDU-003-18, 19 ; TEST-EDU-001-12, 13 |
| 5.9 | EDU-002-T20 | TEST-EDU-002-41, 42 |

**Une PR par leçon.** Une tâche de ce lot couvre un module entier. Chaque leçon a sa PR, nommée d'après la tâche et
le numéro de la leçon, par exemple « 5.2, leçon 9 ». Plans : [Introduction](../07_PEDAGOGIE/plans-introduction.md),
[Commandes Linux](../07_PEDAGOGIE/plans-commandes.md), [Architecture Kernel](../07_PEDAGOGIE/plans-kernel.md),
[Démarrage](../07_PEDAGOGIE/plans-demarrage.md), [Device Tree](../07_PEDAGOGIE/plans-device-tree.md).

## Lot 6 — Mettre en ligne

**Objectif :** publier les fichiers essayés, et savoir revenir en arrière.

| Tâche | Résultat attendu et limites | Fichiers | Dépend de | Taille | Priorité |
| --- | --- | --- | --- | --- | --- |
| **6.1** Afficher crédits et licences | Page fabriquée depuis les fiches ; retrait rapide d'un élément contesté. | `src/pages/`, `outils/` ◆ | 2.11 | M | Haute |
| **6.2** Écrire « Nouveautés » | Un seul texte pour le site et GitHub ; numéro choisi selon la règle. | `CHANGELOG.md`, `src/pages/` | 1.44 | S | Haute |
| **6.3** Compléter le guide et essayer issues, revue et fusion | « Lancer le site » essayé depuis un clone neuf, sous Windows et Linux. Modèles d'issue, revue et fusion essayés selon leurs cas. | `CONTRIBUTING.md` ◆ | 1.44 | M | Normale |
| **6.4** Fabriquer une fois et garder les fichiers | Empreintes comparées ; fabrication après la fusion, et les fichiers contrôlés partent sans nouvelle fabrication. | `.github/workflows/` ◆ | 2.12, 1.44 | M | Critique |
| **6.5** Contrôler une livraison | Contenus relus, volumes, failles, notes, anciens exports lisibles. | `outils/`, `.github/workflows/` ◆ | 6.4, 6.2 | M | Critique |
| **6.6** Approuver, envoyer, vérifier | Accord du mainteneur, envoi, contrôle des adresses, réparation essayée dans un dépôt temporaire. | `.github/workflows/` ◆ | 6.5 | L | Critique |
| **6.7** Contrôler chaque mois | Failles et adresses mortes signalées, sans commit ni message automatique. | `.github/workflows/` ◆ | 6.5 | M | Normale |
| **6.8** Régler nom, adresse et contact | Domaine, contact du projet, question à la Linux Foundation. Changer d'adresse après le lancement ferait perdre l'accès aux acquis. | audit, réglages du dépôt ◆ | — | M | **Personne** |
| **6.9** Faire la recette complète | Tous les cas du lancement joués ou expliqués, critères du cahier §16 vérifiés. Leçons, projets, notions et ressources relus et « à publier ». Lots sans relecture humaine lus (DEC-043). | compte rendu de recette, `docs/09_ASSURANCE_QUALITE/comptes-rendus/<numéro>.md` (DEC-063) | 3.5, 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 4.4, 4.6, 4.7, 4.10, 5.6, 5.7, 5.8, 5.9, 6.1, 6.3, 6.6, 6.7, 2.9, 2.10 | L | **Personne** |
| **6.10** Publier `1.0.0` | Version d'essai corrigée, accord propre à cette livraison (DEC-045), site vérifié en ligne. | étiquette, réglages ◆ | 6.8, 6.9 | M | **Personne** |

**Fiches et recette du lot**

| Tâche | Exigences et tâches fonctionnelles | Cas de recette à réussir à la fin de la tâche |
| --- | --- | --- |
| 6.1 | OSS-001-T02, T03, T04, T05 | TEST-OSS-001-03 à 10 |
| 6.2 | OSS-001-T14, T15 | TEST-OSS-001-34 à 39 |
| 6.3 | OSS-001-T07, T08, T09, T10, T11, T12, T13 | TEST-OSS-001-12 à 33 |
| 6.4 | OPS-001-T14 | TEST-OPS-001-41, 42 |
| 6.5 | OPS-001-T07, T08, T13 | TEST-OPS-001-25 à 28, 40, 49, 50 |
| 6.6 | OPS-001-T15, T16, OSS-001-T17, CORE-001-T01 | TEST-CORE-001-02 ; TEST-OPS-001-43 à 47 ; TEST-OSS-001-43 ; **partiels :** TEST-CORE-001-01 (fin en 6.10) |
| 6.7 | EDU-001-T10, OPS-001-T08 | TEST-OPS-001-29 ; TEST-EDU-001-14 |
| 6.8 | OSS-001-T06 | TEST-OSS-001-11 |
| 6.9 | TEST de chaque fiche du lancement | Tous les cas des fiches du lancement, d'après la stratégie de test (phase 9) |
| 6.10 | OSS-001-T16 | TEST-CORE-001-01 ; TEST-OSS-001-40 à 42, 44 à 46 |
