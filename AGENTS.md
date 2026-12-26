# Consignes communes

- Commencer par le [README](README.md), les décisions de l'[audit](docs/00_PROJECT_AUDIT.md) et le lot de la [WBS](docs/01_WORK_BREAKDOWN_STRUCTURE.md). Les trois documents source restent des références ; consigner les arbitrages séparément.
- Travailler en français, sur un ID et une branche à la fois. Ne pas réécrire le travail d'un autre intervenant. Laisser dans la PR : ID, résultat, vérification et prochaine tâche.
- Pendant la conception, livrer des documents vérifiables, pas du code applicatif ni des répertoires vides. Demander un arbitrage pour un changement de périmètre ou d'architecture ; distinguer hypothèse et décision acceptée.
- Distinguer simulation, exécution isolée et matériel réel. Aucun shell hôte, secret, jeton ou progression personnelle dans le dépôt. Citer les sources et préciser les versions pour les exemples techniques.
- Claude et Devin sont des outils, jamais des identités du projet : ne pas les inviter, leur attribuer un commit, les ajouter aux co-auteurs, au texte d'attribution d'une PR ou à une liste de contributeurs. Ne pas employer de compte bot pour publier. Ne pas supprimer les crédits de personnes ou de ressources externes.
- Avant un commit, vérifier `git var GIT_AUTHOR_IDENT` et `git var GIT_COMMITTER_IDENT`. Utiliser uniquement l'identité humaine du contributeur actuel, jamais celle d'un autre mainteneur. Ne pas contourner les hooks. Avant un push, vérifier auteur, committer et trailers des commits sortants.
- Skills projet : `/academy-spec` pour passer d'une exigence à une spécification ; `/academy-lesson` pour préparer ou relire un contenu. Un seul exemplaire, dans `.claude/skills/`, partagé par les outils compatibles.
- Profils de conseil : choisir le spécialiste dans le [catalogue des agents](docs/AGENT_CATALOG.md) selon le livrable demandé. Leur rôle est d'analyser et de proposer, pas d'écrire, publier ou lancer la conception.
