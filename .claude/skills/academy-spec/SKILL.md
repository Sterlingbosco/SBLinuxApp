---
name: academy-spec
description: "Spécifier ou relire un lot de la WBS Embedded Linux Academy : histoire utilisateur, règles, erreurs, traçabilité et critères de recette."
---

1. Retrouver l'ID dans `docs/01_WORK_BREAKDOWN_STRUCTURE.md`. Lire les sections correspondantes du cahier et les décisions de `docs/00_PROJECT_AUDIT.md`. Si l'ID manque, proposer son rattachement avant d'en inventer un.
2. Dans la SFD du domaine, préciser acteur, objectif pédagogique, prérequis, déclencheur et données nécessaires. Décrire le résultat observable, pas une bibliothèque.
3. Écrire le scénario nominal et les alternatives : entrée invalide, catalogue ou stockage indisponible, reprise, clavier et mobile. Pour un lab, nommer le type d'environnement et ses limites.
4. Relier `exigence → fonctionnalité → histoire → tâche → test → critère`. Donner un cas concret avec état initial, action et résultat attendu. Marquer les tests futurs comme tels.
5. Séparer décisions acceptées, hypothèses réversibles et arbitrages du mainteneur. Livrer le document et le prochain ID ; ne pas transformer une demande de spécification en implémentation.
