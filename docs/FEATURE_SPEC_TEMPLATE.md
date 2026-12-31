# Modèle de fiche de fonctionnalité

Phase documentaire 11 · **Proposé le 31 décembre 2026** · Copier ce bloc dans
`02_FUNCTIONAL_SPECIFICATIONS/`, sous le nom du domaine, puis le rattacher à la
[WBS](01_WORK_BREAKDOWN_STRUCTURE.md). Remplacer ce qui est entre chevrons ; effacer ce qui ne sert pas.

```markdown
# <DOMAINE-000-F00> — <Ce que l'élève peut faire>

**<Proposition à relire | Règles acceptées (DEC-000), non développées>.** WBS · Cahier §<n> · fiches liées

**<DOMAINE-000-US00>.** En tant que <acteur>, je veux <action>, pour <but>.

**Prérequis.** <ce qui doit exister ou être su>
**Déclencheur.** <l'action qui commence>
**Données.** <ce qui est lu et écrit>
**Périmètre.** <dedans ; dehors, et quelle fiche s'en charge>
**Parties touchées.** <pages, activités, règles, données, hors connexion, outils>
**Environnement.** <simulation | exécution isolée | matériel réel>, et sa limite dite à l'élève.

## Un exemple
<un parcours complet, avec les textes que l'élève voit>

## Règles
<une règle par puce, constatable>

## Quand quelque chose se passe mal
| Cas | Ce que voit l'élève | Ce qui est gardé |
| --- | --- | --- |
<entrée invalide ; stockage refusé ; contenu absent ; hors ligne ; reprise>

## Clavier, petit écran et lecteur d'écran
<ordre, annonces, rien qui dépende d'un geste ou d'une couleur>

## Recette (non exécutée)
| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| <DOMAINE-000-T00> | TEST-<DOMAINE-000-00> | <…> |

## Choix
| Choix proposé | Raison | Autre possibilité |
| --- | --- | --- |
<à arbitrer tant que le mainteneur n'a pas répondu>

## Relectures et passation
<profils consultés, constats, traitement ; prochain identifiant>
```

**Vérifier avant de proposer :** chaque histoire a au moins un cas ; chaque règle a un cas juste et un cas faux ; aucun
choix nouveau n'est présenté comme acquis ; les exemples techniques nomment leur version et leur source.
