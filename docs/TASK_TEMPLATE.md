# Modèle de tâche

Phase documentaire 11 · **Proposé le 31 décembre 2026** · À remplir avant de coder, depuis la ligne du
[backlog](IMPLEMENTATION_BACKLOG.md). La ligne du plan est répartie sur deux tableaux : résultat et dépendances,
puis tâches fonctionnelles et cas de recette.

La PR garde **toutes les rubriques et cases du [modèle du dépôt](../.github/PULL_REQUEST_TEMPLATE.md)** ; ce bloc s'y
ajoute.

```markdown
## Tâche <1.13> — <titre de la ligne du plan>

- **Tâches fonctionnelles :** <DOMAINE-000-T00>
- **Résultat attendu et limites :** <recopier la ligne du plan>
- **Dépend de :** <numéros>, tous faits
- **Fichiers :** <dossiers> ; sensibles (◆) : <oui | non>
- **Reçoit, rend, appelé par :** <contrat de la partie touchée>
- **Cas de recette et preuves P :** <TEST-…, P…>
- **Cas partiels :** <pour chacun : joué ici : … ; reste, en tâche 0.0 : …>
- **Taille et priorité :** <S | M | L>, <Critique | Haute | Normale | Personne>
- **À lire :** <fiches>, <contrats des laboratoires>, <modèle de données>, <partie de l'architecture> ; pour chaque
  `-Txx` et preuve P, le fichier qui la définit

### Déroulé
1. Écrire les essais justes et faux, et les voir échouer.
2. Écrire le code le plus simple qui les réussit.
3. Jouer les cas ; vérifier les [critères communs](ACCEPTANCE_CRITERIA.md).
4. Contrôles verts ; attendre les avis des spécialistes. Un point bloquant arrête le lot suivant ; un avis d'agent ne
   vaut pas validation humaine.

### À ajouter à la PR
- **Plan :** <1.13>, sous « Exigence / issue »
- **Résultat :** <ce qui marche, constaté comment>
- **Vérification :** <commandes et essais joués ; **non essayé** : …>
- **Identités :** auteur et committer humains ; commits sortants vérifiés
- **Relectures :** <profils, constats, traitement> ; <qui lit avant la fusion ; sur sa propre PR, « pas de relecture par
  une autre personne »>
- **À arbitrer :** <choix rencontrés>
- **Plan à jour :** « **Fait (PR nº N)** » écrit dans la ligne de la tâche (*proposé, à arbitrer*)
- **Prochaine tâche :** <numéro>
```

Un travail ne déclare joué que ce que ses fichiers permettent d'observer. Le reste est nommé, avec la tâche qui le
termine ; sans telle tâche, s'arrêter et marquer « À arbitrer ».
