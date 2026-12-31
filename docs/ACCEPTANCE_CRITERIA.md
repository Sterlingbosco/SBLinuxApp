# Critères d'acceptation communs

Phase documentaire 11 · **Proposé le 31 décembre 2026** · À vérifier pour toute tâche, en plus de ses propres cas.

Ces critères **rassemblent des règles déjà acceptées** ; la source citée fait foi. Un critère sans objet est noté tel,
avec sa raison.

| Sujet | Critère | Source |
| --- | --- | --- |
| Résultat | Le résultat de la tâche se constate et ses limites sont respectées | [Plan](08_PLAN_DEVELOPPEMENT/plan-de-developpement.md#quand-une-tâche-est-elle-finie-), DEC-062 |
| Essais | Chaque règle programmée a un essai juste et un faux ; les cas de la tâche sont joués ; un cas partiel est terminé par la tâche qui le porte | [Stratégie](09_ASSURANCE_QUALITE/strategie-de-test.md), DEC-062 |
| Contrôles | Verts, sans règle affaiblie pour y arriver | DEC-062, [`OPS-001-F01`](02_FUNCTIONAL_SPECIFICATIONS/OPS-001-controles-pr.md) |
| Architecture | Chaque partie n'appelle que ce qu'elle a le droit d'appeler ; aucun paquet dans le navigateur | [Architecture](04_ARCHITECTURE/architecture-du-code.md#les-parties-et-leurs-liens), DEC-060 |
| Relecture | Spécialistes consultés et constats traités ; un fichier sensible (◆) est lu par le mainteneur avant la fusion | Règles communes, DEC-043 |
| Erreurs | Un échec prévu a son message ; le travail de l'élève et ses acquis sont gardés | [Architecture](04_ARCHITECTURE/architecture-du-code.md#quand-quelque-chose-échoue), DEC-060 |
| Clavier et écran | Tout se fait au clavier ; focus visible ; à 360 px, puis 320 px et zoom 400 %, la page ne défile pas horizontalement. Un cadre nommé (code, terminal, tableau, schéma) peut défiler, au clavier et au toucher, et Tab en sort | [`UI-001-F02`](02_FUNCTIONAL_SPECIFICATIONS/UI-001-composants-focus.md) |
| Accessibilité | Aucun défaut signalé par axe, sauf exception écrite ; aucune information donnée par la seule couleur | DEC-063, `UI-001` |
| Sécurité | Tout texte reçu reste un texte ; aucun chargement d'un autre site ; aucun secret | [Architecture](04_ARCHITECTURE/architecture-du-code.md#sécurité), DEC-060 ; règles communes |
| Données | Aucun acquis perdu, sauf effacement confirmé par l'élève ; un format inconnu n'est pas modifié | [Modèle](05_DATA_MODEL/progression.md), DEC-061 |
| Hors ligne | Ce qui est annoncé « Disponible » s'ouvre réseau coupé | [Hors connexion](04_ARCHITECTURE/hors-connexion-et-onglets.md) |
| Poids | Au plus 60 ko de scripts compressés pour une leçon avec quiz et terminal, scripts communs compris : un repère, pas une mesure | DEC-059 |
| Textes | Textes du site dans `textes/fr/`, contenus dans `contenu/fr/` ; aucun écrit en dur dans le code | DEC-048, DEC-060 |
| Contenu | Source et version citées ; simulation, sortie inventée et sortie d'outil annoncées | Règles communes, DEC-061 |
| Droits | Création originale, ou fiche et crédit pour chaque élément repris | [`OSS-001-F01`](02_FUNCTIONAL_SPECIFICATIONS/OSS-001-licence-attribution.md) |
| Passation | La PR dit l'identifiant, le résultat, la vérification et la prochaine tâche | Règles communes |

## Ce qui n'est pas une preuve

- Un essai vert qui n'a jamais été vu échouer.
- « Aucun défaut axe » pris pour une conformité.
- WebKit pris pour un iPhone ; un ordinateur ralenti pris pour un téléphone.
- L'avis d'un assistant pris pour une relecture humaine.
