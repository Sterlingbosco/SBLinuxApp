# WBS fonctionnelle — phase documentaire 1

**Entrée :** [audit et décisions DEC-001 à DEC-005](00_PROJECT_AUDIT.md).
**Sortie :** périmètres de responsabilité et unités de spécification.
« MVP » indique une cible, jamais un statut d'implémentation. Un ID supprimé
est marqué retiré et n'est pas réaffecté. Les sous-éléments gardent l'ID de
leur exigence et ajoutent un suffixe (`LAB-001-F01`, par exemple).

| Domaine / lot | Unités à spécifier | Dépend de | Cible / preuve de sortie |
| --- | --- | --- | --- |
| A. Socle · CORE-001 | [F01 configuration et chemins Pages](02_FUNCTIONAL_SPECIFICATIONS/CORE-001-adresses.md) ; [F02 manifeste et installation](02_FUNCTIONAL_SPECIFICATIONS/CORE-001-installation.md) ; [F03 cycle de cache](02_FUNCTIONAL_SPECIFICATIONS/CORE-001-cache.md) ; [F04 récupération après mise à jour](02_FUNCTIONAL_SPECIFICATIONS/CORE-001-mise-a-jour.md) | OSS-001 pour la livraison | MVP : ouvrir une leçon sous le chemin du dépôt hors connexion après cache ; une mise à jour n'efface pas les acquis. |
| A. Interface · UI-001 | [F01 navigation desktop/mobile](02_FUNCTIONAL_SPECIFICATIONS/UI-001-navigation.md) ; [F02 composants et focus](02_FUNCTIONAL_SPECIFICATIONS/UI-001-composants-focus.md) ; [F03 états vides/erreurs](02_FUNCTIONAL_SPECIFICATIONS/UI-001-etats-erreurs.md) ; [F04 illustrations et mouvement réduit](02_FUNCTIONAL_SPECIFICATIONS/UI-001-illustrations-mouvement.md) | Personas et parcours du cahier §§2–3 | MVP : finir un quiz à 360 px et au clavier sans geste exclusif ni information donnée par la seule couleur. |
| B. Catalogue · EDU-001 | [F01 parcours → module → leçon, sans chapitre au lancement (DEC-061)](02_FUNCTIONAL_SPECIFICATIONS/EDU-001-catalogue.md) ; [F02 prérequis et ordre](02_FUNCTIONAL_SPECIFICATIONS/EDU-001-catalogue.md) ; [F03 ressources et versions](02_FUNCTIONAL_SPECIFICATIONS/EDU-001-ressources.md) ; [F04 catalogue FR](02_FUNCTIONAL_SPECIFICATIONS/EDU-001-couverture-mvp.md) | Référentiel du cahier §4 | MVP : quatre parcours, aucun prérequis introuvable et accès direct à la leçon suivante. |
| B. Leçon et découverte · EDU-002 / EDU-003 | [EDU-002-F01 format d'une leçon](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md) ; [EDU-003-F01 index de recherche](02_FUNCTIONAL_SPECIFICATIONS/EDU-003-recherche.md) ; [F02 glossaire et renvois](02_FUNCTIONAL_SPECIFICATIONS/EDU-003-glossaire.md) | EDU-001 | MVP : les 30 leçons minimales sont lisibles indépendamment des composants de navigation ; une recherche vide explique comment continuer. |
| C. Évaluation · EDU-002 | [F02 quiz et tentatives](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-quiz.md) ; [F03 exercice et indices](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-exercice.md) ; [F04 correction](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-correction.md) ; [F05 événement de réussite](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-reussite.md) | EDU-002-F01 | MVP : réponse fausse expliquée, nouvelle tentative possible ; distinguer consultation, tentative et validation. Évaluations de certification ultérieures. |
| D. Terminal · LAB-001 | [F01 système de fichiers virtuel](02_FUNCTIONAL_SPECIFICATIONS/LAB-001-systeme-fichiers.md) ; [F02 commandes autorisées](02_FUNCTIONAL_SPECIFICATIONS/LAB-001-commandes.md) ; [F03 prompt, historique et aide](02_FUNCTIONAL_SPECIFICATIONS/LAB-001-aide-historique.md) ; [F04 vérification de l'état attendu](02_FUNCTIONAL_SPECIFICATIONS/LAB-001-verification.md) ; [F05 réinitialisation](02_FUNCTIONAL_SPECIFICATIONS/LAB-001-reinitialisation.md) | Contrat d'exercice EDU-002-F03 | MVP : vérifier le résultat d'une manipulation plutôt que le seul texte tapé ; aucune commande exécutée sur l'hôte. |
| D. Visualisations · LAB-002 | [F01 séquence de démarrage](02_FUNCTIONAL_SPECIFICATIONS/LAB-002-demarrage.md) ; [F02 nœuds/propriétés DTS](02_FUNCTIONAL_SPECIFICATIONS/LAB-002-noeuds-proprietes.md) ; [F03 lien matériel/noyau](02_FUNCTIONAL_SPECIFICATIONS/LAB-002-materiel-noyau.md) | EDU-001, UI-001 | Illustrations dans les cours MVP ; simulation de panne et éditeur enrichi après validation d'un besoin. Un validateur pédagogique n'est pas `dtc`. |
| D. Labs avancés · LAB-003 | [F01 exercices Kernel](02_FUNCTIONAL_SPECIFICATIONS/LAB-003-noyau.md) ; [F02 drivers](02_FUNCTIONAL_SPECIFICATIONS/LAB-003-pilotes.md) ; [F03 réseau simulé](02_FUNCTIONAL_SPECIFICATIONS/LAB-003-reseau.md) ; [F04 comparaison émulation locale/labo isolé](02_FUNCTIONAL_SPECIFICATIONS/LAB-003-comparaison.md) ; [F05 compilation réelle](02_FUNCTIONAL_SPECIFICATIONS/LAB-003-compilation.md) | LAB-001, revue sécurité, budget d'exploitation pour F05 | Après MVP : distinguer manipulation simulée, VM et carte physique ; refuser l'exécution réelle tant que l'isolation n'est pas validée. |
| E. Motivation · GAME-001/002/003 | GAME-001-[F01 barème XP](02_FUNCTIONAL_SPECIFICATIONS/GAME-001-bareme.md) ; [F02 attribution unique](02_FUNCTIONAL_SPECIFICATIONS/GAME-001-attribution.md) ; [F03 badges](02_FUNCTIONAL_SPECIFICATIONS/GAME-001-badges.md). GAME-002-[F01 niveaux](02_FUNCTIONAL_SPECIFICATIONS/GAME-002-niveaux.md) ; [F02 défis guidés](02_FUNCTIONAL_SPECIFICATIONS/GAME-002-defis.md). GAME-003-[F01 régularité](02_FUNCTIONAL_SPECIFICATIONS/GAME-003-regularite.md) | EDU-002-F05, USER-001 | MVP : le même événement rejoué ne rapporte pas deux fois les XP. Défis, seuils de niveaux et streak spécifiés séparément. |
| F. Invité · USER-001 | [F01 tableau de bord et reprise](02_FUNCTIONAL_SPECIFICATIONS/USER-001-tableau-de-bord.md) ; [F02 sauvegarde locale versionnée](02_FUNCTIONAL_SPECIFICATIONS/USER-001-sauvegarde-locale.md) ; [F03 export/import](02_FUNCTIONAL_SPECIFICATIONS/USER-001-export-import.md) ; [F04 préférences](02_FUNCTIONAL_SPECIFICATIONS/USER-001-preferences.md) | Identifiants stables EDU-001 ; événements EDU-002 | MVP : rechargement et réimport conservent la progression ; un import invalide n'écrase rien. |
| F. Suite utilisateur · USER-002/003 | USER-002-[F01 notes et favoris](02_FUNCTIONAL_SPECIFICATIONS/USER-002-notes-favoris.md) ; [F02 historique et révisions](02_FUNCTIONAL_SPECIFICATIONS/USER-002-historique-revisions.md) ; [F03 page détaillée de progression](02_FUNCTIONAL_SPECIFICATIONS/USER-002-progression-detaillee.md) (cahier §3.5, DEC-017). USER-003-[F01 compte](02_FUNCTIONAL_SPECIFICATIONS/USER-003-compte.md) ; [F02 consentement et synchronisation](02_FUNCTIONAL_SPECIFICATIONS/USER-003-synchronisation.md) | USER-001 ; backend pour USER-003 | Après le parcours essentiel : deux clients peuvent résoudre un conflit sans perdre une tentative ; aucun service distant requis du visiteur MVP. |
| G. Projets · PROJ-001 | [F01 découverte d'un système](02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-decouverte-systeme.md) ; [F02 lecture/configuration d'un Device Tree](02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-device-tree.md) ; [F03 étapes, livrable et grille d'évaluation](02_FUNCTIONAL_SPECIFICATIONS/PROJ-001-regles-communes.md) | EDU-001, EDU-002, LAB-002 pour le support visuel | MVP : deux projets guidés, chacun avec production observable et corrigé. Les six autres projets du §8 restent au programme ultérieur. |
| H. Infrastructure · OPS-001 | [F01 contrôles de PR](02_FUNCTIONAL_SPECIFICATIONS/OPS-001-controles-pr.md) ; [F02 build et déploiement Pages](02_FUNCTIONAL_SPECIFICATIONS/OPS-001-mise-en-ligne.md) ; [F03 validation de contenu et dépendances](02_FUNCTIONAL_SPECIFICATIONS/OPS-001-contenu-dependances.md) ; [F04 stockage/API/observabilité futurs](02_FUNCTIONAL_SPECIFICATIONS/OPS-001-exploitation.md) | OSS-001 ; stack validée avant de compléter et développer F02 | Gouvernance dès le démarrage ; au MVP déploiement du seul artefact vérifié et sans secrets client. Backend/monitoring distant différés. |
| I. Contribution · OSS-001 | [F01 licence et attribution](02_FUNCTIONAL_SPECIFICATIONS/OSS-001-licence-attribution.md) ; [F02 issues/PR et revue](02_FUNCTIONAL_SPECIFICATIONS/OSS-001-issues-pr-revue.md) ; [F03 guide de contribution](02_FUNCTIONAL_SPECIFICATIONS/OSS-001-guide-contribution.md) ; [F04 versionnement et notes de livraison](02_FUNCTIONAL_SPECIFICATIONS/OSS-001-versions-livraison.md) | Décision du mainteneur | Dépôt utilisable depuis un clone neuf. Aucun auteur ou co-auteur assistant. Les sources externes restent créditées. |
| Transverse · I18N-001 | [F01 séparation langue/identité](02_FUNCTIONAL_SPECIFICATIONS/I18N-001-langue-identite.md) ; [F02 traduction et contrôle de parité](02_FUNCTIONAL_SPECIFICATIONS/I18N-001-traduction.md) | EDU-001 | FR au MVP, catalogue anglais ultérieur ; traduire un titre ne change pas la clé de progression. |

Le [contrat technique du terminal](06_LABS/terminal-simule.md), accepté par DEC-061, détaille `LAB-001-F01` à `F05`.
Il ne crée pas de nouvelle fonctionnalité.
Le [contrat technique des illustrations](06_LABS/visualisations.md) détaille de même `LAB-002-F01` à `F03`,
sans avancer les éditeurs ni les simulateurs reportés.
Les [frontières techniques de LAB-003](06_LABS/laboratoires-futurs.md) séparent les simulations futures, les guides
locaux et les conditions d'un éventuel service ; elles n'autorisent aucune exécution ni entrée dans le MVP.
Le [référentiel pédagogique proposé](07_PEDAGOGIE/referentiel-mvp.md), phase 7, rattache les productions des
32 leçons à `EDU-002-F01`, en s'appuyant sur `EDU-001-F02/F04`. Il prépare les plans détaillés et l'essai humain
du témoin sans compter ces plans comme des contenus publiés.
Les [plans Introduction](07_PEDAGOGIE/plans-introduction.md) détaillent les six premiers repères sous le même
`EDU-002-F01` ; ils ne remplacent ni les cours ni l'essai humain du témoin. Les
[plans Commandes Linux](07_PEDAGOGIE/plans-commandes.md) poursuivent ce travail pour les repères 7 à 14, les
[plans Architecture Kernel](07_PEDAGOGIE/plans-kernel.md) pour les repères 15 à 21, les
[plans Démarrage](07_PEDAGOGIE/plans-demarrage.md) pour les repères 22 à 27 et les
[plans Device Tree](07_PEDAGOGIE/plans-device-tree.md) pour les repères 28 à 32.
Le [plan de développement](08_PLAN_DEVELOPPEMENT/plan-de-developpement.md) accepté (DEC-062), phase 8, range les tâches
fonctionnelles du lancement en 107 tâches de travail. Leurs numéros (`1.13`) servent à ce plan seulement et ne
remplacent aucun identifiant de cette WBS.
La [stratégie de test](09_ASSURANCE_QUALITE/strategie-de-test.md), phase 9 (neuf choix acceptés, DEC-063), et sa
[matrice](09_ASSURANCE_QUALITE/matrice-de-tracabilite.md) relient chaque fonctionnalité du lancement à ses cas de
recette. La phase 9 a ajouté quatre cas aux fiches : TEST-OPS-001-56 à 59 ; TEST-OPS-001-60 (figures SVG) a suivi, puis TEST-OPS-001-61 et TEST-CORE-001-55 (DEC-064).
La [feuille de route](10_ROADMAP/feuille-de-route.md) acceptée (DEC-064), phase 10, range les fonctionnalités d'après le lancement.
Pour commencer à programmer, phase 11 : [contexte](PROJECT_CONTEXT.md), [règles](AGENT_RULES.md) et
[backlog](IMPLEMENTATION_BACKLOG.md), proposés.

## Ordre de spécification

1. **Première histoire (EDU-001-US01).** En tant que débutant, je choisis le parcours Introduction et ouvre la première leçon sans compte. Voir la [SFD catalogue](02_FUNCTIONAL_SPECIFICATIONS/EDU-001-catalogue.md) et son prolongement, le [format d'une leçon](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md), puis les règles [du quiz](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-quiz.md), [de l'exercice](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-exercice.md) et [des corrections](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-correction.md), et enfin [ce qui compte comme une réussite](02_FUNCTIONAL_SPECIFICATIONS/EDU-002-reussite.md). Ce sont des règles de conception, acceptées ou à relire selon le statut de chaque document, pas des fonctionnalités implémentées.
2. **Boucle d'apprentissage.** Spécifier EDU-002, LAB-001, USER-001 puis GAME-001 sur une même manipulation. Tester une erreur, sa correction et la reprise le lendemain avant de multiplier les cours.
3. **Lancement.** Étendre aux quatre parcours et deux projets ; spécifier recherche, PWA, mobilité et pipeline. Relier les critères du §16 à un inventaire du contenu et aux preuves de recette.
4. **Évolution.** Isoler les spécifications qui nécessitent du matériel, une compilation, un compte ou un service distant. Ne pas les faire entrer comme dépendances cachées du MVP.

## Exemple de traçabilité à reprendre en phase 2

| Exigence | Fonctionnalité | Histoire | Tâche future | Test futur / résultat attendu |
| --- | --- | --- | --- | --- |
| LAB-001 | LAB-001-F02 : commandes autorisées | LAB-001-US01 : repérer les fichiers de l'exercice | LAB-001-T01 : spécifier `ls` sur l'arborescence fournie | TEST-LAB-001-01 : `ls` ne liste que le répertoire courant ; un argument non pris en charge produit une explication sans changer d'état. |

**Questions pour les SFD :** quel événement marque une leçon comme terminée ?
Un prérequis non acquis bloque-t-il la navigation ou affiche-t-il un conseil ?
Quels seuils valident le quiz et le premier badge ? Ces règles modifient la
recette : les écrire, puis les faire relire avant d'implémenter les récompenses.
Réponses acceptées le 26 décembre 2026 : [DEC-007 à DEC-009](00_PROJECT_AUDIT.md),
et DEC-006 pour la [liste des leçons du lancement](02_FUNCTIONAL_SPECIFICATIONS/EDU-001-couverture-mvp.md).
