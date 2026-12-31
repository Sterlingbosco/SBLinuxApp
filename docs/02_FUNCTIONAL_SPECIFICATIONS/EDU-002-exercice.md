# EDU-002-F03 — Faire un exercice, demander un indice, vérifier

Phase documentaire 2 · **Règles acceptées, non développées** · Priorité Must · MVP.
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Décisions](../00_PROJECT_AUDIT.md) ·
[Format d'une leçon](EDU-002-lecon.md) · [Règles du quiz](EDU-002-quiz.md) ·
[Exercices prévus au lancement](EDU-001-couverture-mvp.md).

**EDU-002-US03.** En tant que débutant qui vient de lire une explication, je veux
essayer une manipulation, obtenir de l'aide quand je bloque et savoir ce qui manque
à mon résultat, pour y arriver par moi-même. Le formateur doit voir quel objectif
l'exercice fait travailler et ce qui compte comme réussi.

**Périmètre.** Ce lot définit le contenu d'un exercice, ses critères, ses messages,
ses indices et la façon de recommencer. Pour un exercice dans le terminal, `LAB-001`
définira les commandes, la remise à zéro et la façon de comparer l'état du terminal
à ces critères. La rédaction des corrections relève de
[EDU-002-F04](EDU-002-correction.md), et ce que déclenche une première réussite, de
[EDU-002-F05](EDU-002-reussite.md).

## Deux familles d'exercices

Chaque leçon propose un exercice. La liste des leçons du lancement (DEC-006) en
distingue deux familles :

| Famille | Qui vérifie ? | Compte pour terminer la leçon (DEC-009) |
| --- | --- | --- |
| **Vérifié** : types Terminal et Exercice, 25 leçons | Le site compare le résultat à des critères. | Oui, avec le quiz |
| **Lecture** : 7 leçons, dont la leçon témoin | L'apprenant compare sa réponse au corrigé. | Non, seul le quiz compte |

Un exercice vérifié n'est pas un quiz : on y améliore son travail d'une vérification
à l'autre.

| | Quiz | Exercice vérifié |
| --- | --- | --- |
| Vérifier | Une fois par tentative | Autant de fois que nécessaire, sans perdre son travail |
| Indices | Aucun | Oui, à la demande |
| Réussir | 80 % de bonnes réponses | Tous les critères |

## Exemple : créer une arborescence (leçon 8)

**Départ.** Terminal simulé, dans le répertoire `/projet`, vide. **Consigne.** Créer
un répertoire `logs` et, dans un répertoire `config`, un fichier vide `reseau.conf`.

**Critères.** `/projet/logs` est un répertoire ; `/projet/config/reseau.conf` est un
fichier vide.

| Ce que fait l'apprenant | Réponse du site |
| --- | --- |
| `mkdir logs config`, puis `touch config/reseau.conf` | 2 critères sur 2 : **exercice réussi**. |
| `mkdir config`, `cd config`, `touch reseau.conf`, `cd ..`, `mkdir logs` | Même résultat, donc **réussi** aussi. Le chemin suivi n'est pas jugé. |
| `touch logs`, puis `mkdir config` et `touch config/reseau.conf` | 1 critère sur 2. « `logs` existe, mais c'est un fichier. La consigne demande un répertoire. Recommencez l'exercice pour le remplacer. » |
| Il demande un premier indice | « Une commande crée un répertoire, une autre un fichier vide. Laquelle faut-il pour chaque élément ? » |
| Il demande un second indice | « `mkdir` crée un répertoire et `touch` un fichier vide. Un répertoire doit exister avant ce qu'il contient. » |

Dans le troisième cas, le message propose de recommencer parce que `rm`, qui
supprimerait le fichier `logs`, ne fait pas partie des commandes prévues.

## Règles

### Ce que contient un exercice

**Contenu.** Un exercice a un identifiant stable, une version, sa leçon, sa famille,
au moins un objectif, un état de départ, une consigne, sa nature (documentaire ou
simulée au MVP), au moins un indice et un corrigé expliqué. Un exercice vérifié a
aussi des critères et au moins une erreur prévue, avec son message. Si la consigne
demande plusieurs étapes, chacune a son critère.

**Cohérence.** Le corrigé atteint tous les critères ; l'état de départ et les erreurs
prévues, non.

**État de départ d'un terminal.** L'exercice précise le répertoire courant, les
fichiers et les répertoires, avec leur contenu, leur propriétaire, leur groupe et
leurs droits. S'ils servent, il précise aussi l'utilisateur, ses groupes, son groupe principal (DEC-061) et les
processus visibles. Les fichiers à écrire sont dans
[Les contenus](../05_DATA_MODEL/contenus.md).

**Formes de réponse.** Un critère porte sur le résultat, jamais sur la suite de
commandes ou de clics :

- dans le terminal, sur l'état final : un fichier, un répertoire, des droits ou le
  répertoire courant ;
- dans un formulaire, sur la réponse : association, ordre, choix, valeur, texte court
  ou lignes à repérer. Une réponse de plusieurs lignes a un champ par ligne.

Une commande de lecture comme `grep` ou `ps` ne laisse pas de trace. L'exercice
demande alors de saisir ce qui a été trouvé dans un champ placé après le terminal,
quelle que soit la commande employée. Un extrait de Device Tree se complète avec des
champs ou des choix : le site ne corrige pas de code écrit librement.

### Quelles réponses sont acceptées

| Résultat | Règle |
| --- | --- |
| Fichier ou répertoire en plus | Accepté, sauf si la consigne l'interdit. |
| Droits d'un fichier ou d'un répertoire | Comparés en entier : `chmod 777` ne remplace pas les droits demandés. La consigne les précise donc tous. |
| Lignes à repérer | Il faut toutes les bonnes lignes et aucune autre. Tout cocher ne réussit pas. |
| Ordre | Si deux étapes n'ont pas d'ordre imposé entre elles, les deux ordres sont justes. |
| Valeur | Mêmes règles que le quiz, y compris l'hexadécimal : `0x48` vaut `72`. |
| Texte court | Le corrigé liste toutes les écritures justes, par exemple `sshd` et `sshd.service`. Les majuscules comptent, comme dans une commande Linux ; les espaces au début et à la fin sont ignorés. |

### Vérifier, être aidé, recommencer

**Essai.** Un essai part de l'état de départ. Il se termine par la réussite, par la
consultation du corrigé, par « Recommencer » ou par un rechargement de la page.

**Vérifier.** L'apprenant le demande lui-même. Dans un formulaire, une réponse
manquante ou une valeur qui n'est pas un nombre est signalée sans compter comme une
vérification. Le site indique ensuite, pour chaque critère, « Atteint » ou « Pas
encore atteint ». Si l'erreur est prévue, il l'explique. Sinon, il rappelle ce que
demande le critère et donne un lien vers le passage à relire. Dans les deux cas, il
ne donne pas la solution. Le travail reste en place et peut être corrigé puis vérifié
à nouveau, sans limite ni pénalité.

**Indices.** Ils sont disponibles dès le début, à la demande, un par un : le premier
oriente, le dernier explique la méthode. Aucun ne donne la réponse complète. Après
une vérification non réussie, le site rappelle qu'un indice existe, sans l'ouvrir.
Demander un indice n'empêche pas de réussir et ne retire rien.

**Corrigé.** Dans un exercice vérifié, le demander avant la réussite termine l'essai
sans réussite et verrouille le travail, comme pour le quiz. Le bouton l'annonce :
« Voir le corrigé et terminer cet essai ». Après la réussite, il s'affiche librement
et le travail reste visible ; « Recommencer » ouvre un nouvel essai.

**Recommencer.** Cette action est toujours disponible. Elle remet l'exercice, et lui
seul, dans son état de départ, corrigé masqué. Les indices déjà ouverts restent
lisibles. Si une réponse diffère du départ, le site demande d'abord : « Recommencer cet
exercice ? Vos réponses seront effacées. Vos réussites enregistrées et les indices
ouverts sont conservés. » Deux choix : « Garder mon travail » et « Recommencer
l'exercice ». Pas de confirmation si rien n'a changé, après une réussite ou après le
corrigé (DEC-041). Le terminal suit la même idée, détaillée dans
[LAB-001-F05](LAB-001-reinitialisation.md).

**Réussite.** L'exercice est réussi quand tous ses critères sont atteints lors d'une
même vérification. Une réussite n'est jamais retirée, ni par un échec ultérieur, ni
par une nouvelle version. Un résultat réussi est transmis à la progression une seule
fois par essai, avec l'identifiant et la version de l'exercice, la date et le jour local (DEC-050). Les
vérifications non
réussies, les indices ouverts et les commandes tapées ne sont pas transmis.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Exercice de lecture | Indices et corrigé sont accessibles librement. Pas de bouton « Vérifier », rien n'est transmis. |
| Exercice vérifié déjà réussi | Il l'indique et reste disponible pour s'entraîner, corrigé masqué. |
| Commande non prise en charge | Le terminal l'explique (`LAB-001`). Ce n'est ni une erreur de l'exercice ni une vérification. |
| Erreur impossible à réparer avec les commandes disponibles | L'auteur le prévoit : le message de cette erreur propose « Recommencer ». |
| Page rechargée ou quittée | L'exercice revient à son état de départ. Une réussite déjà enregistrée est conservée. |
| Hors connexion, leçon en cache | L'exercice, ses indices et sa vérification fonctionnent sans réseau. |
| Sauvegarde indisponible ou écriture refusée | L'exercice reste utilisable. Une réussite s'affiche avec la mention « Non enregistré sur cet appareil » ; elle sera perdue à la fermeture ou au rechargement de la page. |
| Exercice mis à jour pendant un essai | L'essai se termine avec la version affichée. La nouvelle version apparaît au prochain chargement. |
| Exercice ouvert dans deux onglets | Chaque onglet a son essai. Un échec dans l'un n'efface pas une réussite dans l'autre. |

### Clavier, lecteur d'écran et petit écran

| Élément | Comportement attendu |
| --- | --- |
| Écran de 360 px | Consigne, travail, vérification et indices se suivent verticalement, sans défilement horizontal de la page. Revenir à la consigne ne perd pas la saisie. |
| Remise en ordre | Boutons « Monter » et « Descendre » qui nomment l'étape. Après un déplacement, le focus reste sur l'étape et sa nouvelle position est annoncée. Jamais uniquement par glisser-déposer. |
| Association | Listes de choix, comme dans le quiz. |
| Lignes à repérer | Cases à cocher, avec le numéro et le texte de la ligne. |
| États | « Atteint », « Pas encore atteint » et la sélection ne sont jamais signalés par la seule couleur. |
| Position du focus | Après une vérification : le bilan, qui est annoncé. Après un refus : le premier champ à corriger, lu avec son message. Après un indice ou le corrigé : son titre. Après « Recommencer » : la consigne. |

**Limite affichée.** Un exercice de type Terminal porte la mention « Terminal
simulé » : aucune commande n'est exécutée sur un vrai système Linux.

## Recette future

Aucun de ces cas n'est encore développé ni exécuté. Tous portent sur l'exigence
`EDU-002`, fonction `EDU-002-F03`, histoire `EDU-002-US03`. Critère de la WBS :
réponse fausse expliquée, nouvelle tentative possible.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| EDU-002-T10 : contrôler le contenu d'un exercice | TEST-EDU-002-17 | Exercice sans indice, ou sans critère alors qu'il est vérifié → demander la publication → refus nommant l'exercice et ce qui manque. |
| EDU-002-T10 | TEST-EDU-002-18 | Corrigé qui n'atteint pas tous les critères, état de départ ou erreur prévue qui les atteint → demander la publication → refus nommant l'exercice et l'incohérence. |
| EDU-002-T11 : vérifier un résultat | TEST-EDU-002-19 | Leçon 8 → suivre chacune des deux démarches de l'exemple → réussite dans les deux cas, transmise avec l'identifiant, la version, la date et le jour local, sans les commandes. |
| EDU-002-T11 | TEST-EDU-002-20 | Leçon 8 → `touch logs`, le reste juste, vérifier → 1 critère sur 2, message sur le fichier, travail conservé, rien n'est transmis. |
| EDU-002-T11 | TEST-EDU-002-21 | Remise en ordre dont deux étapes sont interchangeables → vérifier un ordre, puis l'autre dans un nouvel essai → réussite dans les deux cas. |
| EDU-002-T11 | TEST-EDU-002-22 | Réponses acceptées `sshd` et `sshd.service` → saisir l'une, puis l'autre avec une espace finale dans un nouvel essai → atteint. Saisir `SSHD` → pas encore atteint. Laisser vide → champ signalé, sans vérification. Valeur attendue 72 → saisir `0x48` → atteint. |
| EDU-002-T11 | TEST-EDU-002-30 | Leçon 8 → créer seulement `log`, erreur non prévue, puis vérifier → critères rappelés avec un lien vers le passage à relire, sans la solution. |
| EDU-002-T11 | TEST-EDU-002-31 | Leçon 8 avec un fichier `notes.txt` en plus → réussite. Lignes à repérer, toutes cochées → pas encore atteint. Droits `640` demandés, `777` appliqués → pas encore atteint. |
| EDU-002-T12 : proposer des indices | TEST-EDU-002-23 | Exercice à deux indices → les demander, puis réussir → ils s'ouvrent dans l'ordre, aucun ne contient la solution complète, la réussite est normale. |
| EDU-002-T13 : recommencer et consulter le corrigé | TEST-EDU-002-24 | Essai en cours → demander le corrigé → travail verrouillé, aucune réussite. Recommencer → état de départ, corrigé masqué. |
| EDU-002-T13 | TEST-EDU-002-25 | Exercices de deux leçons modifiés, chacun dans son onglet → recommencer le premier → le second est inchangé. |
| EDU-002-T13 | TEST-EDU-002-64 | Exercice sans terminal, aucune réponse modifiée → recommencer → pas de confirmation, focus sur la consigne. Modifier une réponse, recommencer → confirmation, focus sur « Garder mon travail ». Ce bouton ou Échap → réponse intacte, focus sur « Recommencer ». Confirmer → départ, focus sur la consigne. Après une réussite ou le corrigé → pas de confirmation. |
| EDU-002-T13 | TEST-EDU-002-26 | Exercice réussi → recommencer, échouer, puis recharger la page → état de départ affiché, avec l'indication qu'il est déjà réussi. |
| EDU-002-T13 | TEST-EDU-002-32 | Exercice réussi en version 1, nouvel essai commencé → publier la version 2, puis vérifier → vérifié avec la version 1, réussite conservée, version 2 au prochain chargement. |
| EDU-002-T13 | TEST-EDU-002-33 | Exercice ouvert dans deux onglets → réussir dans l'un, puis échouer dans l'autre → une réussite transmise et conservée. |
| EDU-002-T14 : traiter un exercice de lecture | TEST-EDU-002-27 | Leçon témoin → ouvrir l'indice, puis le corrigé → rien n'est transmis ; le quiz seul termine la leçon. |
| EDU-002-T15 : rendre l'exercice accessible | TEST-EDU-002-28 | Clavier et lecteur d'écran à 360 px → déplacer une étape → nouvelle position annoncée. Associer et cocher des lignes → libellés lus. Oublier un champ et vérifier → focus sur ce champ et son message. Compléter et vérifier → bilan annoncé. Ouvrir un indice, le corrigé, puis recommencer → focus sur chaque titre, puis sur la consigne. |
| EDU-002-T16 : préserver l'exercice en mode dégradé | TEST-EDU-002-29 | Leçon en cache, réseau coupé, sauvegarde indisponible → réussir l'exercice → mention « Non enregistré sur cet appareil ». Recharger → exercice non réussi. |

## Ce qui est décidé, ce qui peut changer

**Décidé d'abord :** les deux familles et leur répartition entre les leçons (DEC-006) ;
un exercice vérifié doit être réussi pour terminer la leçon (DEC-009).

**Décidé ensuite (DEC-011) :** neuf choix, à revoir si l'essai avec des débutants ou
un lot suivant montre un besoin.

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Il faut atteindre tous les critères | Un résultat partiel ne répond pas à la consigne, et l'apprenant peut corriger. | Un seuil de 80 %, comme le quiz. |
| Les règles du quiz (DEC-008) s'étendent à l'exercice : le corrigé termine l'essai, une réussite n'est jamais retirée | Une seule règle à retenir ; on ne valide pas en recopiant. | Laisser le corrigé ouvert pendant l'essai. |
| Vérification illimitée, travail conservé | On apprend une manipulation en la corrigeant. | Un essai par vérification, comme le quiz. |
| Indices disponibles dès le début | Un débutant bloqué ne doit pas se tromper exprès pour être aidé. | Les débloquer après une première vérification. |
| Aucun effet des indices sur la réussite ou les XP | Demander de l'aide ne doit pas être pénalisé. | Réduire les XP (voir [le barème](GAME-001-bareme.md)). |
| Recharger la page remet l'exercice à zéro | Même règle que le quiz ; les exercices du MVP sont courts. | Conserver le travail en cours sur l'appareil. |
| Seules les réussites sont transmises | Une vérification non réussie fait partie du travail. | Compter les vérifications pour la révision ciblée (`USER-002-F02`). |
| Une valeur peut s'écrire en hexadécimal, dans l'exercice comme dans le quiz | Les adresses d'un Device Tree s'écrivent ainsi, et une même réponse est traitée de la même façon partout. | N'accepter que le format décimal. |
| Pas de code écrit librement | Une réponse juste mais écrite autrement serait refusée. | Analyser le code saisi, dans une version ultérieure. |

**Complété ensuite (DEC-041) :** confirmation avant de recommencer, seulement si une réponse diffère
du départ.

## Passation

- **`LAB-001` :** accepter les chemins absolus et relatifs, et plusieurs noms dans
  `mkdir` et `touch` ; reproduire l'échec de `mkdir logs` quand un fichier `logs`
  existe ; permettre à l'utilisateur simulé d'écrire dans `/projet` ; expliquer une
  option non prise en charge sans rien modifier ; annoncer la sortie des commandes au
  lecteur d'écran et permettre de quitter le terminal au clavier. `rm` n'est pas
  ajoutée (DEC-016) ; un besoin de réparer sans recommencer rouvrirait ce choix.
- **`USER-001` :** importer une ancienne sauvegarde ne doit effacer aucune réussite
  d'exercice.
- **[EDU-002-F05](EDU-002-reussite.md) :** une leçon terminée le reste quand son exercice
  de lecture devient un exercice vérifié (DEC-015).

Lot suivant : [EDU-002-F04](EDU-002-correction.md), rédaction des corrections.
