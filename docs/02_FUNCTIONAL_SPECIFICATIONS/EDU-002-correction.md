# EDU-002-F04 — Rédiger une correction qui aide à progresser

Phase documentaire 2 · **Règles acceptées, non développées** · Priorité Must · MVP.
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Décisions](../00_PROJECT_AUDIT.md) ·
[Cahier §1.4](../Cahier_de_charge.md) · [Règles du quiz](EDU-002-quiz.md) ·
[Règles de l'exercice](EDU-002-exercice.md).

**EDU-002-US04.** En tant que débutant qui s'est trompé, je veux comprendre ce qui ne
va pas dans ma réponse et savoir quoi relire, pour réussir ensuite sans recopier.
L'auteur d'une leçon doit savoir quels textes écrire, et à quoi reconnaître une
correction suffisante.

**Périmètre.** Les règles du quiz et de l'exercice disent **quand** une correction
s'affiche. Ce lot dit **ce qu'elle contient et comment l'écrire**. Il ne change ni la
notation ni les indices. L'événement de réussite relève de
[EDU-002-F05](EDU-002-reussite.md).

## Trois textes, trois moments

| Texte | Quand il s'affiche | Donne-t-il la solution ? |
| --- | --- | --- |
| **Message d'erreur** d'un exercice | Après « Vérifier », pour chaque critère non atteint | Non : l'apprenant va corriger son travail. |
| **Explication** d'une question de quiz | Après l'envoi, ou quand le corrigé du quiz est demandé | Oui, avec le raisonnement. |
| **Corrigé** d'un exercice | À la demande | Oui, avec le raisonnement. |

## Exemple : la première question de la leçon témoin

Le programme lit `8500`, en millièmes de degré. Quelle température afficher ?
L'auteur écrit quatre textes courts :

| Texte | Contenu |
| --- | --- |
| Explication générale | « L'unité est le millième de degré : 8 500 ÷ 1 000 = 8,5 °C. » |
| Erreur prévue `85` | « 85 correspond à une division par 100. » |
| Erreur prévue `8500` | « 8 500 est la valeur lue, pas encore convertie en degrés. » |
| Passage à relire | « À vous : interpréter une lecture » |

Le site les assemble selon la réponse :

| Réponse envoyée | Ce que lit l'apprenant |
| --- | --- |
| `85` | **Question 1 : faux.** 85 correspond à une division par 100. L'unité est le millième de degré : 8 500 ÷ 1 000 = 8,5 °C. *À relire : « À vous : interpréter une lecture ».* |
| `12`, erreur non prévue | **Question 1 : faux.** L'unité est le millième de degré : 8 500 ÷ 1 000 = 8,5 °C. *À relire : « À vous : interpréter une lecture ».* |
| `8,5` | **Question 1 : juste.** L'unité est le millième de degré : 8 500 ÷ 1 000 = 8,5 °C. *À relire : « À vous : interpréter une lecture ».* |

La réponse donnée et la bonne réponse s'affichent aussi, comme le demandent les règles
du quiz. Une réponse juste reçoit la même explication générale : celui qui a deviné
comprend pourquoi.

## Règles

### Ce que l'auteur écrit

Les champs à remplir sont dans [Les contenus](../05_DATA_MODEL/contenus.md) (DEC-061).

**Pour une question de quiz.** Une explication générale, qui donne la bonne réponse et
le raisonnement ; une phrase par erreur prévue ; un passage à relire.

**Pour un critère d'exercice.** Un rappel de ce qui est demandé et un passage à
relire, utilisés quand l'erreur n'est pas prévue. Pour une erreur prévue, un message
qui dit ce que le site constate et ce que demande la consigne.

**Pour un corrigé d'exercice.** Une solution complète, la raison de chaque étape et ce
qui reste libre. Exemple pour la leçon 8 : « `mkdir logs config`, puis
`touch config/reseau.conf`. Le répertoire `config` doit exister avant le fichier qu'il
contient. Créer les répertoires un par un donne le même résultat. »

**Pour un exercice de lecture.** Le site ne juge rien : l'apprenant doit pouvoir se
corriger seul. Le corrigé donne donc une réponse type, les points à retrouver dans une
réponse formulée autrement, et l'erreur la plus probable. Exemple pour la leçon témoin :
« À retrouver dans votre réponse : une division par 1 000 ; le capteur mesure, le pilote
expose la valeur, l'application l'affiche. »

### Quelles erreurs prévoir

L'auteur part de l'erreur la plus probable chez un débutant, pas de la plus originale.
Pour un quiz, le tableau fixe le minimum à écrire. Pour un exercice, une erreur prévue
suffit ; le tableau aide à choisir laquelle. Les exemples sont des illustrations : les
leçons citées ne sont pas encore rédigées.

| Forme de réponse | Erreurs à prévoir | Exemple de message |
| --- | --- | --- |
| Choix | Une phrase pour **chaque** mauvais choix | « Changer le capteur modifierait la mesure, pas le texte affiché. » |
| Valeur | L'oubli d'unité, le mauvais facteur ou la mauvaise base | Leçon 30 : « Ici, `48` est lu en décimal. Dans le nom du nœud, après `@`, l'adresse est écrite en hexadécimal, sans préfixe. Comparez avec la propriété `reg`. » |
| Association | La confusion la plus probable entre deux éléments | Quiz : « Pilote et application sont inversés : seul le pilote fait partie du noyau. » Exercice : « Deux paires sont à revoir. Quel élément fait partie du noyau ? » |
| Ordre | Une phrase pour deux étapes voisines dont l'ordre est obligatoire | Leçon 22 : « Le noyau est lancé avant d'avoir été chargé en mémoire. Quelle étape le charge ? » |
| Lignes à repérer | Une phrase pour une ligne oubliée, une pour la ligne en trop la plus tentante | Leçon 25 : « `rootwait` demande d'attendre que le support de stockage soit détecté ; il ne dit pas où se trouve le système racine. » |
| Texte court | L'autre élément de l'extrait que l'on peut citer par erreur | Leçon 14 : « Dans cet extrait, `systemd` signale l'échec ; ce n'est pas lui qui a échoué. Quel service nomme-t-il ? » |
| Terminal | Le bon nom avec le mauvais type ou au mauvais endroit, des droits incomplets, un mauvais répertoire courant | Leçon 8 : « `reseau.conf` existe, mais dans `/projet`. La consigne le demande dans `config`. » |

Si une question évalue l'écriture d'un nombre, par exemple convertir `0x48` en décimal,
recopier `0x48` serait accepté (DEC-011). Il faut alors un choix unique.

Sources consultées le 26 décembre 2026 :
[`rootwait`, Linux 6.12](https://docs.kernel.org/6.12/admin-guide/kernel-parameters.html) ;
[exemple `sensor@48` avec `reg = <0x48>`, Linux 6.12](https://github.com/torvalds/linux/blob/v6.12/Documentation/devicetree/bindings/hwmon/lm75.yaml) ;
[nom des nœuds, Devicetree Specification 0.4](https://github.com/devicetree-org/devicetree-specification/blob/v0.4/source/chapter2-devicetree-basics.rst).

### Comment l'écrire

**Décrire la réponse, pas la personne.** Le site connaît la réponse, pas le
raisonnement. Il écrit « 85 correspond à une division par 100 », et non « vous avez mal
lu la fiche ».

**Rester court.** Un message ou une explication tient en 60 mots environ. Il utilise
les mots de la leçon : s'il a besoin d'une notion nouvelle, c'est la leçon qu'il faut
compléter.

**Encourager sans minimiser.** Pas d'ironie, ni de « c'est simple » ou « il suffit
de ».

**Être exact.** Une affirmation technique s'appuie sur la leçon et ses sources. Si elle
dépend d'une carte, d'une version ou d'une distribution, elle le dit. Une sortie de
commande inventée est présentée comme un exemple.

| À éviter | À écrire |
| --- | --- |
| « Faux. La réponse est 8,5. » | « 85 correspond à une division par 100. L'unité est le millième de degré : 8 500 ÷ 1 000 = 8,5 °C. » |
| Dans un quiz : « Vous n'avez pas compris le rôle du pilote. » | « Votre réponse place le pilote en espace utilisateur. Dans le schéma, le pilote est à la ligne “Noyau Linux” ; c'est l'application qui lit la valeur en espace utilisateur. » |
| Dans un exercice : « Tapez `mkdir logs`. » | « `logs` existe, mais c'est un fichier. La consigne demande un répertoire. Recommencez l'exercice pour le remplacer. » |

### Comment le site choisit

**Un seul message par question ou par critère.** Si plusieurs erreurs prévues
correspondent, le site prend la première dans l'ordre fixé par l'auteur. L'auteur place
en tête une erreur qui oblige à recommencer.

**Association.** Dans un quiz, le site nomme chaque paire fausse, puisque la réponse est
envoyée. Dans un exercice, ce serait donner la solution : l'association forme un seul
critère, et le site indique seulement combien de paires sont à revoir.

**Aucun texte inventé.** Le site choisit parmi des textes écrits à l'avance et relus.
Il ne prétend pas deviner ce que pensait l'apprenant.

### Relire avant de publier

Le site peut contrôler que les textes obligatoires existent, que chaque passage à
relire se trouve dans la leçon et qu'une erreur prévue n'est pas aussi une réponse
acceptée. Le reste demande un relecteur, de préférence autre que l'auteur :

1. Le message parle-t-il de cette réponse, et pas seulement de la bonne ?
2. Un débutant peut-il dire, après lecture, ce qu'il doit changer ?
3. Tous les mots sont-ils expliqués dans la leçon ou dans une leçon précédente ?
4. Dans un exercice, la solution reste-t-elle à trouver ?
5. Si l'erreur ne peut pas être réparée, le message propose-t-il de recommencer ?
6. L'affirmation est-elle exacte pour la carte ou la version annoncée ?

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Corrigé du quiz demandé avant l'envoi | Chaque question affiche son explication générale et son passage à relire. Les réponses déjà données ne sont ni notées ni commentées. |
| Même erreur deux fois de suite | Même message. Dans un exercice, le rappel de l'indice reste affiché. |
| Passage à relire | Le lien mène à une section de la même leçon, même hors connexion. Juste après le titre du passage, un lien nomme le retour, par exemple « Revenir à la question 3 » ou « Revenir à l'exercice ». Le travail est conservé. |
| Source externe | Elle complète l'explication, sans jamais la remplacer. |
| Clavier et lecteur d'écran | Chaque message suit la question ou le critère dont il parle et le nomme. « Juste » et « Faux » sont écrits. Le lien place le focus sur le titre du passage ; le retour, sur le message quitté. |
| Écran de 360 px | Dans une phrase, une commande longue passe à la ligne. En bloc, elle défile dans son cadre, au doigt comme au clavier, sans faire défiler la page. |

## Recette future

Aucun de ces cas n'est encore développé ni exécuté. Tous portent sur l'exigence
`EDU-002`, fonction `EDU-002-F04`, histoire `EDU-002-US04`. Critère de la WBS :
réponse fausse expliquée, nouvelle tentative possible.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| EDU-002-T17 : contrôler les textes d'une correction | TEST-EDU-002-34 | Question à trois choix dont un mauvais choix n'a pas de phrase → demander la publication → refus nommant la question et le choix. |
| EDU-002-T17 | TEST-EDU-002-35 | Valeur attendue 72, avec `0x48` déclaré comme erreur prévue, ou passage à relire absent de la leçon → demander la publication → refus nommant le texte en cause. |
| EDU-002-T18 : afficher la correction adaptée | TEST-EDU-002-36 | Première question de la leçon témoin → les autres questions étant remplies, envoyer `85`, `12`, puis `8,5` dans trois tentatives → les trois textes de l'exemple, avec le lien. |
| EDU-002-T18 | TEST-EDU-002-37 | Association du quiz témoin, les autres questions étant remplies → inverser pilote et application, puis envoyer → question fausse, deux paires nommées, phrase sur cette confusion ; la paire juste n'est pas signalée. |
| EDU-002-T18 | TEST-EDU-002-38 | Leçon 8 → `mkdir logs config`, `touch reseau.conf`, puis vérifier → 1 critère sur 2, message sur l'emplacement, sans la commande à taper. |
| EDU-002-T18 | TEST-EDU-002-43 | Leçon 8 → `touch config reseau.conf`, `mkdir logs`, puis vérifier → un seul message pour le critère non atteint : `config` est un fichier, il faut recommencer. |
| EDU-002-T18 | TEST-EDU-002-44 | Exercice d'association, deux paires inversées → vérifier → « Deux paires sont à revoir », sans les nommer. |
| EDU-002-T18 | TEST-EDU-002-39 | Quiz témoin, `85` saisi à la première question → demander le corrigé → trois explications générales, aucun « juste » ni « faux », aucune phrase sur `85`. |
| EDU-002-T19 : relire un passage et revenir | TEST-EDU-002-40 | Leçon en cache, réseau coupé, clavier et lecteur d'écran à 360 px. Leçon 8 : créer seulement `log`, vérifier, suivre le lien du second critère, revenir → focus sur le titre, puis sur le message du second critère ; travail intact. Quiz témoin envoyé : même parcours depuis la question 3 → retour à la question 3, pas à la 2. Corrigé avec une commande plus large que l'écran → elle défile au clavier dans son cadre, la page ne défile pas. |
| EDU-002-T20 : vérifier qu'une correction aide | TEST-EDU-002-41 | Essai avec un débutant qui a répondu `85` → lui faire lire la correction, puis demander la température pour `12000` → il répond 12 °C et explique la division. |
| EDU-002-T20 | TEST-EDU-002-42 | Exercice de lecture, réponse juste formulée autrement que le corrigé → demander à un débutant de se corriger → il retrouve les points attendus et conclut sans aide. |

## Ce qui est décidé, ce qui peut changer

**Fixé auparavant :** une explication et un lien pour chaque question envoyée
([règles du quiz](EDU-002-quiz.md)) ; au moins une erreur prévue par exercice vérifié, et
jamais la solution dans ses messages ([règles de l'exercice](EDU-002-exercice.md)).

**Décidé ensuite (DEC-012) :** sept choix, à revoir si l'essai avec des débutants ou un
lot suivant montre un besoin.

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Quiz : une phrase par mauvais choix, au moins une erreur prévue pour les autres questions | L'apprenant lit une réponse à **son** erreur ; une phrase suffit. | Une seule explication par question, plus rapide à rédiger. |
| Erreur non prévue dans un quiz : explication générale seule | On ne peut pas prévoir toutes les réponses ; le raisonnement reste expliqué. | Ajouter une phrase comme « Cette réponse n'est pas celle attendue ». |
| Association d'un exercice : un seul critère, nombre de paires à revoir, sans les nommer | Avec deux catégories, nommer la paire fausse donne la réponse. | Nommer les paires, comme dans le quiz. |
| Textes écrits à l'avance et relus | Une explication fausse ferait plus de mal que pas d'explication. | Des explications générées, à étudier avec la vision à long terme du cahier (§19). |
| Un seul message par question ou par critère | Un débutant corrige une chose à la fois. | Afficher toutes les erreurs reconnues. |
| 60 mots environ par message | Lisible sur un téléphone ; à ajuster après l'essai. | Aucune limite. |
| Corrigé du quiz demandé avant l'envoi : réponses non commentées | La tentative n'est pas notée. | Commenter les réponses déjà données. |

## Passation

- La leçon témoin est alignée sur ce modèle : ce lot y ajoute les passages à relire,
  l'explication générale de la deuxième question et les points à retrouver.
- **`LAB-001-F04` :** reconnaître un élément du mauvais type ou au mauvais endroit, pour
  que le bon message s'affiche.
- **Leçon 25 :** afficher un paramètre par ligne et dire que la vraie ligne de commande
  tient sur une seule. **Leçon 29 ou 30 :** enseigner l'écriture de l'adresse après `@`.
- **Rédaction :** mesurer le temps passé sur une leçon complète avant d'en écrire
  plusieurs ; ces textes représentent une vraie charge.
- L'essai de la leçon témoin par un débutant peut servir à jouer
  `TEST-EDU-002-41` sur papier, sans attendre le site.

Lot suivant : [EDU-002-F05](EDU-002-reussite.md), événement de réussite.
