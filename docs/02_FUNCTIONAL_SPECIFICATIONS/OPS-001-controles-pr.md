# OPS-001-F01 — Contrôler une PR avant de la fusionner

**Règles acceptées. Deux contrôles existent déjà ; le reste n'est pas développé.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §§11 et 12](../Cahier_de_charge.md) ·
[Issues, PR et revue](OSS-001-issues-pr-revue.md) · [Guide de contribution](../../CONTRIBUTING.md) ·
[Versions et livraison](OSS-001-versions-livraison.md).

**OPS-001-US01.** En tant que contributeur, je veux savoir vite ce qui ne va pas et comment le corriger, pour
ne pas attendre une relecture pour un lien cassé.

**OPS-001-US02.** En tant que mainteneur, je veux savoir ce qu'un contrôle vert garantit et ce qu'il ne
garantit pas, pour fusionner sans me tromper.

**Prérequis.** Une PR vers `main`. Pour essayer avant l'envoi : Git et Python 3.
**Déclencheur.** Ouvrir une PR, y envoyer une modification, ou fusionner dans `main`.
**Données.** Les fichiers et les commits de la PR. Aucun secret, aucune donnée d'élève.

**Périmètre.** Les contrôles automatiques d'une PR et leur protection. La fabrication et la mise en ligne
relèvent de `OPS-001-F02` ; les règles de contenu du site et les bibliothèques, de `OPS-001-F03`.

## Un exemple

Lina ajoute une définition. Son lien vers une leçon contient une faute.

1. Elle ouvre sa PR. C'est sa première : le mainteneur lit les changements, puis autorise les contrôles.
2. « Documents » devient rouge et affiche : « docs/…/EDU-003-notions.md, ligne 42 : le fichier
   `lecon-noyeau.md` n'existe pas. Vérifiez le nom ou le dossier. »
3. Lina corrige et envoie. Le mainteneur relit et, si GitHub le demande, autorise de nouveau. Les
   contrôles deviennent verts.
4. Le mainteneur lit la PR. Un contrôle vert dit que les liens internes existent, pas que la définition est
   juste.

## Ce qui est contrôlé

### Pendant la conception

| Contrôle | Ce qu'il vérifie | État |
| --- | --- | --- |
| « Identités Git » | Aucun assistant auteur, *committer* ou co-auteur, dans chaque commit de la PR | En place, obligatoire |
| « Profils d'agents » | Les profils correspondent au catalogue | En place, obligatoire |
| « Documents » | Liens internes, identifiants, espaces et marques de conflit | **Accepté, à développer** |

**« Documents » vérifie :**

- **liens internes,** images comprises : le fichier visé est suivi par Git, avec les mêmes majuscules. La partie
  visée après `#` existe : c'est un titre, écrit comme GitHub le transforme, ou un repère `<a id="…">` ;
- **identifiants :** un test ou une décision n'est **défini** qu'une fois ; s'il est cité en entier, il existe ;
- **texte :** aucun espace ni tabulation en fin de ligne, même pour un retour à la ligne Markdown ; aucune marque
  de conflit Git oubliée (`<<<<<<<` ou `>>>>>>>`). La fin de ligne Windows ne compte pas.

| Précision | Règle |
| --- | --- |
| Test défini | Dans une fiche de `docs/02_FUNCTIONAL_SPECIFICATIONS/`, une case de tableau ne contient que son identifiant. |
| Décision définie | Première case de sa ligne dans le tableau de l'[audit](../00_PROJECT_AUDIT.md), §5. |
| Cité | Toute autre mention complète. Une forme courte, comme « TEST-46 », n'est pas vérifiée. |
| Fichiers lus | `.md` pour les liens et les identifiants ; tous les fichiers de texte pour le reste. Images ignorées. |
| Bloc de code | Liens et identifiants ignorés ; espaces et marques de conflit vérifiés. |
| Code dans une phrase | Liens ignorés ; identifiants complets vérifiés. |
| `Cahier_de_charge.md`, `recommandation.md` et `autres_recommandations.md`, dans `docs/` | Espaces non vérifiés, car on ne modifie pas ces documents source. Le reste est vérifié. |
| Exigences, histoires et tâches | Non vérifiées ; elles restent à la relecture. |

Il ne visite pas les adresses externes : un site en panne ne doit pas bloquer une PR. Elles ont leur contrôle
mensuel ([DEC-029](EDU-001-ressources.md)).

### Ce que vert veut dire

| Contrôle vert | Garantit | Ne garantit pas |
| --- | --- | --- |
| Identités Git | Aucune identité connue d'assistant | Que l'auteur est bien la personne annoncée |
| Profils d'agents | Profils conformes au catalogue | Que leurs consignes sont bonnes |
| Documents | Liens internes et identifiants cohérents | Un contenu juste, un test exécuté, une adresse externe valide |

### Quand le site aura du code

Les contrôles demandés par le cahier §11.2 s'ajoutent avec le premier code (DEC-059), dans cet ordre :
installation avec npm, sans changer les versions choisies ni lancer de script ; types, avec TypeScript ;
règles d'écriture du code, avec ESLint et Prettier ; tests unitaires puis d'intégration, avec Vitest ;
fabrication du site, avec Astro ; contrôles de sécurité, dont `npm audit`. Types, écriture et tests
donnent chacun leur résultat, même si l'un échoue ; la fabrication attend leur réussite. Les essais dans un
navigateur, au clavier et hors ligne, emploient Playwright et axe ; leur place est fixée avec le premier code.
Le déploiement ne se fait jamais depuis
une PR.

**Pas de contrôle vide en attendant.** Un contrôle vert qui ne vérifie rien trompe tout le monde.

## Un message qui aide

Chaque erreur donne le fichier, la ligne, le problème et quoi faire. Un contrôle montre **toutes** les erreurs
qu'il trouve, pas seulement la première. Le message est écrit en français simple, et le résultat ne dépend pas
de sa couleur.

**Le même contrôle sur son ordinateur et sur GitHub.** Il ne demande que Python 3, sans rien installer, et ne
modifie aucun fichier. Seul le début de la commande change : `python3` sous Linux et macOS, `py -3` sous
Windows. Un fichier pas encore ajouté à Git a son propre message. Sans Python, on envoie la PR et GitHub fait
le contrôle. Ne pas lancer cette commande dans la PR d'une autre personne avant d'avoir lu ses scripts.

## Des contrôles fiables

- **Un contrôle obligatoire se lance pour chaque PR.** Pas de filtre selon les fichiers : GitHub garderait la
  PR en attente. Pas de condition qui le saute : GitHub compterait « sauté » comme une réussite.
- **Vert veut dire « vérifié ».** Si le contrôle ne trouve aucun fichier ou aucun commit à lire, il échoue.
  À corriger : « Identités Git » réussit encore si la liste des commits est vide.
- **Le résultat porte sur la PR à jour avec `main`.** Si `main` avance, on met la PR à jour et tout repart. Les
  contrôles repartent aussi si la PR change de branche d'arrivée.
- **Après la fusion, les contrôles repassent sur `main`.** S'ils échouent, on répare avant toute autre fusion
  et rien n'est mis en ligne. C'est une règle à suivre, accord permanent compris :
  GitHub ne bloque pas les autres PR pour cela.
- **Pas de double travail.** Aujourd'hui, une branche du dépôt lance chaque contrôle deux fois : à l'envoi et
  dans la PR. **Règle (DEC-046) :** dans la PR, puis sur `main` seulement. Une branche sans PR n'est
  alors plus contrôlée : lancer la commande chez soi ou ouvrir une PR en brouillon.
- **Une durée limitée,** cinq minutes pendant la conception. Avec les essais en navigateur, la limite sera fixée après
  mesure au bilan de la preuve (DEC-063). Un nouvel envoi arrête le contrôle devenu inutile
  de la même PR. Sur `main`, aucun contrôle n'est arrêté par le suivant. « Identités Git » n'a pas encore de
  durée limitée.

## Protéger les contrôles

**La limite à connaître :** une PR est contrôlée avec ses propres fichiers. Elle peut donc modifier un contrôle
et le rendre toujours vert. Aucun réglage de cette fiche ne l'empêche complètement.

Trois protections se complètent :

1. **Lire les fichiers sensibles.** Avant de croire un contrôle vert, le mainteneur regarde la liste des
   fichiers changés. Si un [fichier sensible](OSS-001-issues-pr-revue.md#relire-selon-ce-qui-change) en fait
   partie, il lit chaque ligne. **Sous accord permanent,** l'assistant vérifie cette liste ; un seul fichier
   sensible, et la PR attend le mainteneur (DEC-043).
2. **Demander sa relecture automatiquement.** `.github/CODEOWNERS`, un fichier qui associe des
   dossiers à une personne, nomme le mainteneur pour ces fichiers :
   GitHub lui demande alors un avis sur la PR d'une autre personne. C'est un rappel, pas un blocage. Il ne
   remplace pas la lecture de la liste, car un brouillon ou sa propre PR ne déclenche pas cette demande.
3. **Donner le moins de droits possible.** Lecture seule, aucun secret, jeton non gardé après la copie des
   fichiers. Jamais `pull_request_target`, un déclencheur qui donne plus de droits, pour exécuter les fichiers
   d'une PR.

**Les fichiers d'une PR sont des données.** « Documents » les lit sans rien exécuter. Il ne sort pas du dépôt,
même par `../` ou un lien symbolique, et refuse un texte de plus de 1 Mo au lieu de l'ignorer. Il affiche
le nombre de fichiers, de liens et d'identifiants lus. Un nom de fichier ou un texte affiché ne peut
pas être pris pour une commande par GitHub Actions.

**Autres réglages :**

- **Autoriser les contrôles de chaque personne extérieure,** après lecture des changements. Aujourd'hui, GitHub ne
  le demande que la première fois. Chaque nouvel envoi se relit avant de croire son résultat, même si GitHub ne
  redemande pas l'autorisation.
- **N'accepter un résultat que de GitHub Actions.** « Identités Git » accepte encore un résultat venu d'une
  autre source ; « Profils d'agents » non.
- **Outils extérieurs fixés à un commit précis,** comme aujourd'hui. Leur mise à jour est relue par le
  mainteneur, deux fois par an avec la revue des versions (DEC-029), et tout de suite pour une faille. Il
  vérifie que le commit vient du dépôt officiel de l'outil et consulte ses annonces de sécurité. Pas de compte
  automatique pour ouvrir ces PR.
- **Détection des secrets par GitHub :** déjà active, y compris à l'envoi. Elle ne connaît ni tous les
  secrets, ni les données personnelles : la relecture reste nécessaire. En cas d'alerte, suivre
  [Sécurité](../../SECURITY.md).

### Une personne qui s'appelle Claude ou Devin

Le contrôle refuse aujourd'hui le prénom seul, même avec l'adresse d'une personne. **Règle (DEC-046) :** accepter
exactement « Claude » ou « Devin », avec une adresse complète qui n'est pas une adresse connue d'assistant. Tous
les autres noms refusés aujourd'hui le restent : « Claude Code », « Claude Opus », « Devin AI », `claude[bot]`…
Le contrôle affiche chaque commit accepté ainsi.

**Ce que l'on perd :** un assistant qui signerait « Claude » avec une adresse inconnue, ou celle d'une
personne, passerait. Le mainteneur le voit en relisant les commits. Sous accord permanent, l'assistant vérifie
auteur, *committer* et co-auteurs avant l'envoi (AGENTS.md) ; le mainteneur a accepté le risque restant.

## Ajouter un contrôle obligatoire

1. L'ajouter par une PR, lue par le mainteneur, avec un exemple juste et un exemple faux. Il doit être vert sur
   tout le dépôt. La même PR met à jour [le profil de protection](../../.github/main-protection.json).
2. Fusionner, puis vérifier qu'il se lance sur une autre PR.
3. Le rendre obligatoire dans les réglages GitHub. Les PR déjà ouvertes se mettent à jour avec « Update branch ».

Dans l'autre ordre, toutes les PR attendraient un contrôle qui n'existe pas.

- **Renommer :** ajouter le nouveau nom à côté de l'ancien, le rendre obligatoire, puis retirer l'ancien.
- **Retirer :** le mainteneur enlève l'obligation juste avant de fusionner la PR qui supprime le contrôle. Aucune
  autre fusion entre les deux, accord permanent compris.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| PR en conflit avec `main` | GitHub ne lance pas les contrôles. Le guide explique comment résoudre le conflit. |
| Contrôle interrompu, GitHub en panne | Pas de résultat, donc pas de fusion. Relancer plus tard ; ne pas retirer l'obligation, même pour une correction urgente. Seule exception à « pas de fusion sans contrôle » : une correction de sécurité préparée en privé, contrôlée sur l'ordinateur puis sur `main` ([DEC-056](OPS-001-mise-en-ligne.md)). La protection de `main` reste en place même dans ce cas. |
| `[skip ci]` dans le message d'un commit | GitHub ne lance rien et la PR attend. Envoyer un commit sans cette mention. |
| Contrôle rouge à tort | Le signaler. Corriger le contrôle dans une PR séparée, lue par le mainteneur, avec l'exemple qui posait problème. |
| Même commit, tantôt vert, tantôt rouge | Relancer une seule fois pour comprendre, garder les deux résultats, ouvrir une issue et réparer. Un vert obtenu ainsi ne suffit pas pour fusionner. |
| Lien ou identifiant d'exemple, dans un bloc de code | Ignoré par « Documents ». |
| Fichier déplacé | Tous les liens cassés sont affichés en une fois. |
| Petit écran, lecteur d'écran | Le nom du contrôle, son état et les erreurs se lisent en texte. |

## Traçabilité et recette future

`OPS-001` → `OPS-001-F01` → `OPS-001-US01` (T01) et `OPS-001-US02` (T02, T03). Critère de la WBS : gouvernance
dès le démarrage. **Aucun de ces essais n'est encore exécuté.** Les tests 06 à 11 et 13
se font dans un dépôt d'essai avec les mêmes réglages.

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| OPS-001-T01 : contrôler les documents | TEST-OPS-001-01 | Trois erreurs : fichier absent, partie absente, majuscule fausse → contrôler → trois messages avec fichier, ligne et solution ; échec. Les corriger → réussite. Fichier visé présent mais pas ajouté à Git → message qui le dit. Repère `<a id="…">` présent → accepté ; absent → erreur. |
| OPS-001-T01 | TEST-OPS-001-02 | Test défini deux fois, décision citée mais absente, marque de conflit, espace en fin de ligne → contrôler → chaque défaut nommé. Doivent rester verts : définition en troisième colonne, test cité dans une autre fiche, titres accentués ou répétés, lien d'exemple dans un bloc de code, espaces du cahier. |
| OPS-001-T01 | TEST-OPS-001-03 | Même version du dépôt sous Linux, macOS, Windows et GitHub → lancer la commande propre au système → même résultat, aucun fichier modifié. Dossier sans document → échec, pas de vert. |
| OPS-001-T01 | TEST-OPS-001-04 | Adresse externe en panne → contrôler → aucun effet. |
| OPS-001-T01 | TEST-OPS-001-05 | Personne débutante, message d'erreur de lien → corriger sans aide → contrôle vert. |
| OPS-001-T02 : lancer les contrôles | TEST-OPS-001-06 | PR d'une branche du dépôt et PR d'un *fork* → envoyer deux fois de suite → un seul résultat par contrôle pour le dernier envoi, ancien arrêté. Pour le *fork*, après autorisation. Fusionner → contrôles sur `main` ; s'ils sont rouges, seule la réparation est fusionnée. Contrôle qui ne finit pas → arrêté après la durée limite (cinq minutes pendant la conception), sans vert. |
| OPS-001-T02 | TEST-OPS-001-07 | PR qui ne change qu'une image, puis PR qui ne change qu'un texte → tous les contrôles obligatoires se lancent, aucun « sauté ». PR contenant un commit d'assistant, dirigée vers une autre branche puis vers `main` → contrôle relancé, échec. |
| OPS-001-T02 | TEST-OPS-001-08 | Contrôle rouge, absent ou annulé, puis `main` qui avance → essayer de fusionner, mainteneur compris → refus dans les quatre cas. |
| OPS-001-T03 : protéger les contrôles | TEST-OPS-001-09 | PR d'une autre personne qui rend « Documents » toujours vert → relecture demandée au mainteneur, fichier visible dans la liste, PR non fusionnée malgré le vert. |
| OPS-001-T03 | TEST-OPS-001-10 | Deuxième PR d'une personne extérieure → contrôles en attente d'autorisation. Autorisés → lecture seule, aucun secret disponible. Nouvel envoi → noter si GitHub redemande l'autorisation ; changements relus dans tous les cas. |
| OPS-001-T03 | TEST-OPS-001-11 | Résultat vert « Identités Git » publié avec l'interface de GitHub et un jeton d'essai, jamais enregistré dans un dépôt → essayer de fusionner → refus. |
| OPS-001-T03 | TEST-OPS-001-12 | Commits de « Claude » avec une adresse personnelle, de « Claude Code », puis d'une adresse d'assistant sous un autre nom → premier accepté et affiché, deux autres refusés. Refusés aussi : « Claude Opus », `claude[bot]`, « Claude » sans adresse. Même résultat pour le *committer* et le co-auteur. |
| OPS-001-T03 | TEST-OPS-001-13 | Ajouter un contrôle obligatoire selon les trois étapes → aucune PR ouverte ne reste bloquée sans explication. Le renommer, puis en retirer un → `main` toujours protégée par les autres. |
| OPS-001-T02 | TEST-OPS-001-14 | Liste de commits vide → « Identités Git » échoue. Commit de départ introuvable → tout l'historique est lu, ou l'échec est expliqué. |
| OPS-001-T03 | TEST-OPS-001-15 | PR verte avec une définition fausse et un test seulement prévu → demander au mainteneur ce que le vert prouve → il ne conclut ni que le contenu est juste, ni que le test a réussi. |
| OPS-001-T01 | TEST-OPS-001-16 | Lien vers `../../`, lien symbolique qui sort du dépôt, fichier de plus de 1 Mo, nom contenant `::error::` → erreur claire ; rien lu hors du dépôt, rien exécuté. |
| OPS-001-T03 | TEST-OPS-001-17 | Lot de documentation sous accord permanent auquel s'ajoute un fichier sensible → l'assistant ne fusionne pas et demande la lecture du mainteneur. |
| OPS-001-T02 | TEST-OPS-001-58 | Fichier d'essai où une partie du code en appelle une que l'architecture interdit → lancer les contrôles → refus qui nomme le fichier et la règle ; sans cet appel, vert (DEC-060). |

## Décisions

**Déjà fixé :** PR et vérifications automatiques (cahier §11), fiabilité et absence de
secrets (§12, NFR-05 et NFR-06 ; les autres exigences viendront avec le code) ; assistants jamais auteurs
(DEC-005) ; contrôle
mensuel des adresses (DEC-029) ; fichiers sensibles et `pull_request_target` (DEC-043) ; mise en ligne décidée
par le mainteneur (DEC-045).

**Hypothèse :** peu de PR extérieures ; un seul mainteneur.

**Accepté ensuite (DEC-046) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Nouveau contrôle « Documents », obligatoire : liens, identifiants, espaces | Ces erreurs sont fréquentes et faciles à trouver. | Continuer à la main. |
| Un script Python sans installation, le même partout | Python sert déjà pour les profils. | Outil spécialisé à installer. |
| Contrôles dans la PR, puis sur `main`, sans doublon ; `main` rouge réparée avant toute autre fusion | Résultats plus clairs, erreurs qui ne s'empilent pas. | Garder le double lancement. |
| Autorisation demandée pour toute personne extérieure, pas seulement la première fois, **ce qui précise DEC-043** | Le mainteneur lit avant que le code s'exécute. | Garder le réglage actuel. |
| `CODEOWNERS` pour les fichiers sensibles, comme rappel | Une modification de contrôle se voit mieux. | Lecture de la liste seulement. |
| « Identités Git » accepté seulement s'il vient de GitHub Actions | Même règle pour tous les contrôles. | Garder toute source. |
| Prénom « Claude » ou « Devin » seul accepté, sauf avec une adresse connue d'assistant, **ce qui assouplit le contrôle de DEC-005** | Ne pas refuser une vraie personne. | Garder le refus et l'expliquer. |
| Aucune fusion sans contrôle, même urgente ou pendant une panne de GitHub (seule exception : DEC-056) | Une exception prise dans l'urgence est la plus risquée. | Exception décidée par le mainteneur, écrite, puis réglage rétabli. |
| Outils extérieurs mis à jour deux fois par an, sans compte automatique | Suit la règle « pas de compte bot ». | PR automatiques de GitHub. |

## Revue spécialisée

**Consultés :** `ela-ci-pages`, `ela-securite-plateforme`, `ela-exigences`, `ela-gouvernance` et `ela-recette`.
Aucun point bloquant ; contre-relecture favorable des cinq, dernières précisions reprises ensuite.

| Constat | Traitement |
| --- | --- |
| Contrôle rouge dès le premier jour à cause du cahier ; « défini » trop vague | Règles précisées. Un prototype, non conservé dans le dépôt, n'y signale rien à tort ; la détection des erreurs reste à tester (TEST-01 et 02). |
| Fichiers d'une PR lus sans précaution | Lecture sans exécution, limitée au dépôt (TEST-16). |
| Accord permanent et fichiers sensibles non reliés | Liste vérifiée avant chaque fusion (TEST-17). |
| Vert possible sans rien vérifier | Défaut actuel signalé (TEST-14) ; ce que vert garantit est écrit. |
| Protection perdue en renommant un contrôle ; branche d'arrivée changée | Ordres précisés (TEST-07 et 13). |
| Prénom accepté : noms à refuser et risque incomplets | Complétés (TEST-12). |

## Passation

- **Suite de DEC-046 :** une PR lue par le mainteneur, car ce sont des fichiers sensibles : commande de contrôle des
  documents, contrôles GitHub (durée, liste vide, toutes les erreurs affichées), `CODEOWNERS`, contrôle
  d'attribution, profil de protection avec la source GitHub Actions. Relancer aussi quand la
  branche d'arrivée, le titre ou la description change, sans jamais sauter. Avis sécurité et contrôles demandés. Les
  réglages GitHub changent ensuite.
- **Dans cette PR aussi, `CONTRIBUTING.md` :** commande de contrôle ; prénom accepté ; autorisation ; règles de
  version acceptées ; PR de livraison et étiquette hors de l'accord permanent (DEC-045).
- **Reports faits dans les fiches (DEC-046) :** autorisation et règle de relance dans `OSS-001-F02` ; prénom dans `OSS-001-F03` et son
  TEST-OSS-001-29.
- **`OPS-001-F02` :** fabrication et mise en ligne, seulement pour un commit de `main` dont les contrôles sont
  verts ; commandes à écrire avec le premier code.
- **`OPS-001-F03` :** règles de publication des leçons, glossaire, projets, adresses, licences, secrets et
  bibliothèques ; accord entre numéro, étiquette et `CHANGELOG.md` ; contrôle mensuel des adresses externes.
- **Premier lot de code (DEC-059) :** commandes de types, d'écriture du code et de tests, lançables sur son
  ordinateur.

**Suite :** `OPS-001-F03`, pour la partie qui ne dépend pas des outils.

## Sources

Consultées le 27 décembre 2026.

- GitHub, [contrôles obligatoires](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks) :
  contrôle filtré en attente, contrôle sauté compté comme réussi.
- GitHub, [déclencheurs](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) :
  aucun contrôle `pull_request` si la PR est en conflit.
- GitHub, [usage sûr d'Actions](https://docs.github.com/en/actions/reference/security/secure-use) : droits
  limités, outils fixés à un commit.
- GitHub, [réglages d'Actions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository) :
  autorisation des contrôles venus d'un *fork*.
- GitHub, [`CODEOWNERS`](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) :
  relecture demandée, sauf pour un brouillon.
- État du dépôt relevé le même jour avec l'interface de GitHub : contrôles obligatoires et leur source,
  autorisation à la première contribution, droits en lecture, détection des secrets active.
