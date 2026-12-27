# Contribuer

Les contributions de conception, de pédagogie et de code sont les
bienvenues via une branche et une pull request (PR). Pour une erreur ou une
idée, ouvrir d'abord une issue. Corriger soi-même une faute de frappe ou un lien
mort, ou traiter une tâche de la [WBS](docs/01_WORK_BREAKDOWN_STRUCTURE.md),
peut se faire directement en PR. Le chemin complet est décrit dans
[issues, PR et revue](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-issues-pr-revue.md).
Ne pas mélanger une correction documentaire avec une décision d'architecture.

## Préparer un clone

Git est le seul prérequis pour la phase actuelle. À la racine du clone :

```sh
git config --local core.hooksPath .githooks
git var GIT_AUTHOR_IDENT
git var GIT_COMMITTER_IDENT
```

Si une identité est absente ou incorrecte, régler `user.name` et `user.email`
**localement** sur son propre nom/compte et une adresse vérifiée ou noreply
GitHub. Ne pas recopier l'identité du propriétaire. Le hook `commit-msg`
refuse les identités connues des deux assistants dans les auteurs,
committers et co-auteurs. Le workflow **Attribution** vérifie aussi les
commits envoyés ; une CI ne remplace pas une règle de protection de branche.
Le workflow **Contrôles du dépôt** refuse des profils d'agents qui ne
correspondent plus à leur catalogue. Après modification du catalogue, lancer
`python3 scripts/agents.py` (Windows : `py -3 scripts/agents.py`) et
versionner les deux formats produits.
Le [profil de protection](.github/main-protection.json) prévoit une PR et
les contrôles « Identités Git » et « Profils d'agents » obligatoires sur
`main`, y compris pour les administrateurs. Il ne nécessite pas de deuxième
mainteneur pour approuver sa propre PR. Versionner ce fichier ne l'active pas
sur GitHub : l'appliquer après la fusion d'un nouveau contrôle, jamais avant.

## Travailler avec Claude Code ou Devin

Lancer `claude` ou Devin à la racine du clone, sans clé dans le dépôt.
Claude charge `CLAUDE.md` et importe les mêmes règles que Devin.
Les deux skills du dépôt sont dans `.claude/skills/` ; essayer
`/academy-spec EDU-001-US01` ou `/academy-lesson introduction au noyau`.
La commande `devin skills list` permet de vérifier leur découverte si
l'import de la configuration Claude est actif. Aucun plugin cloud ni
collaborateur GitHub n'est nécessaire.

Pour demander un avis spécialisé, choisir un nom `ela-…` dans le
[catalogue des agents](docs/AGENT_CATALOG.md). Exemple : « Demande à
`ela-pwa` d'analyser la reprise hors ligne de CORE-001, sans modifier de
fichier. » Les deux outils disposent des mêmes mandats en lecture seule,
dans leurs formats natifs respectifs. Une skill décrit une méthode ; un
profil indique à quel spécialiste adresser une question.

Ne pas ouvrir d'assistant dans un dossier contenant la PR d'une autre personne
avant d'avoir lu ses [fichiers sensibles](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-issues-pr-revue.md#relire-selon-ce-qui-change).

L'attribution Claude est désactivée dans les réglages versionnés. L'option
native `attribution: false` de Devin CLI est un réglage **utilisateur** :
le dépôt ne modifie pas la configuration globale de la machine. Les règles
partagées et le hook s'appliquent au projet. Vérifier le message effectif
et les identités avant publication (`git log --format=fuller -1`).

## Soumettre une modification

1. Ouvrir une branche dédiée, par exemple `docs/edu-001-catalogue`. Une PR traite un seul sujet. Si une issue existe, écrire `Closes #` suivi de son numéro dans la description. Donner l'ID s'il est connu ; sinon, le mainteneur l'ajoute.
2. Pour un contenu, donner le niveau, la cible, la source primaire et les limites de simulation. Fournir une création originale, ou un élément repris selon les [règles de licence et de crédit](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-licence-attribution.md).
3. Vérifier les liens relatifs, les IDs et les décisions ; joindre le résultat à la PR. Pour du code futur, joindre les tests définis par sa spécification.
4. Avant de passer au lot suivant, lancer la [revue spécialisée de fin de lot](AGENTS.md) et attendre ses résultats. Par exemple, pour une leçon sur un capteur Linux, demander séparément un avis pédagogique et un avis technique. Indiquer dans la passation ce qui a été corrigé ou reste à arbitrer. Tant qu'un avis nécessaire manque ou qu'un blocage reste ouvert, ne pas engager le lot suivant. Sans ces outils, ouvrir simplement la PR : le mainteneur demande les avis.
5. Le mainteneur relit la PR et la fusionne quand les contrôles sont verts et les discussions réglées. Il relit aussi ses propres PR, sauf les lots de documentation couverts par son accord permanent (DEC-043) : la PR écrit alors « aucune relecture humaine avant fusion », et il lit le lot avant la mise en ligne. Cet accord ne couvre ni les fichiers sensibles, ni le travail d'une autre personne, ni une mise en ligne. S'il relit seul sa PR, elle écrit « pas de relecture par une autre personne ». Un cours est relu par une personne qui connaît le sujet avant sa publication.
6. Utiliser des versions sémantiques pour les futures releases et décrire leurs changements ; ne pas étiqueter un brouillon comme un MVP fonctionnel.

La discussion porte sur le contenu, pas sur les personnes. Expliquer un
désaccord avec un exemple reproductible. Voir aussi le [code de conduite](CODE_OF_CONDUCT.md).
