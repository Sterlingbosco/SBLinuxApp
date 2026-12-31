# Backlog de développement

Phase documentaire 11 · **Proposé le 31 décembre 2026** · Comment trouver la prochaine tâche.

**Les tâches ne sont pas recopiées ici :** une copie vieillirait. Les 107 tâches du lancement, ordonnées, avec leurs
dépendances, leurs cas de recette et leurs fichiers, sont dans :

- [lots 0 et 1](08_PLAN_DEVELOPPEMENT/premier-lot.md) : accords, puis la preuve ;
- [lots 2 à 6](08_PLAN_DEVELOPPEMENT/lots-suivants.md) : contrôles, parcours, exercices, cours, mise en ligne ;
- [plan](08_PLAN_DEVELOPPEMENT/plan-de-developpement.md) : ordre des lots, chemin le plus long, points d'arrêt.

Après le lancement, le backlog est celui de la [feuille de route](10_ROADMAP/feuille-de-route.md#backlog-après-le-lancement) ;
ses tâches seront écrites à l'ouverture de chaque étape.

## Choisir la prochaine tâche

1. Parcourir les tableaux **de haut en bas** : leur ordre respecte les dépendances.
2. Savoir ce qui est fait (*proposé, à arbitrer*) : la PR qui termine une tâche écrit « **Fait (PR nº N)** » dans sa
   ligne, comme « Fait (DEC-062) » pour 0.3. Sans cette marque dans `main`, la tâche n'est pas faite.
   Pour un accord, la PR qui enregistre la décision écrit « **Fait (DEC-NNN)** ».
3. Prendre la première tâche non faite dont **toutes** les dépendances le sont et qui n'a pas de PR ouverte. Sauter une
   tâche **Personne** : elle n'arrête que ce qui en dépend.
4. Si les PR ouvertes ne sont pas consultables, demander avant de commencer.
5. Une tâche **L** est examinée pour être coupée (`1.34a`, `1.34b`) ; elle n'est faite que quand toutes ses parties le
   sont.
6. **S'arrêter** devant un [point d'arrêt](08_PLAN_DEVELOPPEMENT/plan-de-developpement.md#points-darrêt), et le dire.

## Avant le premier code

**Aujourd'hui aucune tâche de code ne peut être prise :** la première, 1.1, attend l'accord 0.4.

| Tâche | Attend |
| --- | --- |
| 0.1 Contrôle des documents | La lecture de la PR nº 39 par le mainteneur |
| 0.2 Catalogue et format de leçon | L'accord du mainteneur |
| 0.3 Précisions du terminal | Faite (DEC-062) |
| 0.4 Début du code | L'accord écrit du mainteneur |
| 0.5 Essai de la leçon témoin | Une personne débutante et une relectrice ; ne bloque que les cours |

Cet état est celui du 31 décembre 2026 : le vérifier dans le [README](../README.md).
