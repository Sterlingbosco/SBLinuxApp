# OPS-001-F03 — Contrôler le contenu et les bibliothèques avant de publier

**Règles acceptées (DEC-047), non développées.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §§11, 12 et 16](../Cahier_de_charge.md) ·
[Contrôles d'une PR](OPS-001-controles-pr.md) · [Versions et livraison](OSS-001-versions-livraison.md) ·
[Issues, PR et revue](OSS-001-issues-pr-revue.md).

**OPS-001-US03.** En tant qu'auteur d'une leçon, je veux savoir ce qui manque avant sa publication, pour
l'écrire en plusieurs fois sans rien oublier.

**OPS-001-US04.** En tant que mainteneur, je veux que le site refuse un contenu incomplet, non relu ou
dangereux, pour ne pas compter sur ma seule attention.

**Prérequis.** Le [format des contenus](../05_DATA_MODEL/contenus.md) (DEC-061). Pour les
bibliothèques, les outils choisis (DEC-059, [choix des outils](../04_ARCHITECTURE/choix-des-outils.md)).
**Déclencheur.** Une PR, une livraison, ou le contrôle mensuel.
**Données.** Contenus, identifiants déjà publiés, relectures, sources, bibliothèques et leurs licences.

**Périmètre.** Réunir les règles de publication déjà acceptées et dire quand elles s'appliquent. Les contrôles
généraux d'une PR sont dans [F01](OPS-001-controles-pr.md) ; la fabrication et la mise en ligne, dans `F02`.

## Un exemple

Sam écrit la leçon « Lire les messages du noyau ».

1. **Il ouvre une PR avec un brouillon.** Il manque le quiz. Le contrôle « Contenu » est vert et liste
   « À compléter avant publication : quiz ». Le brouillon peut entrer dans `main`.
2. **Il termine et demande la publication dans une autre PR.** Le contrôle est rouge : « Leçon
   `demarrage-messages-noyau` : la source 2 n'a ni version ni date de consultation. » Il la corrige.
3. **Une personne qui connaît Linux relit la leçon, son quiz et son exercice.** La relecture est notée : tout
   devient vert, la PR est fusionnée. La leçon sera en ligne à la prochaine version.
4. **Plus tard, Sam améliore une explication.** Sa nouvelle PR est rouge : « relecture à refaire ». Pendant ce
   temps, `main` et le site gardent l'ancien texte.

## Brouillon, à publier, retiré

| État dans `main` | Ce qui est demandé |
| --- | --- |
| **Brouillon** | Identifiant correct et unique, droits en règle, aucun secret ni contenu actif. Le reste peut manquer : c'est une liste « À compléter », pas un refus. |
| **À publier** | Contenu complet **et relu**. Un seul défaut refuse la PR. |
| **Retiré** | Identifiant, adresse, titre et raison gardés. Jamais donnés à un autre contenu. |

- **`main` ne contient donc aucun texte « à publier » non relu.** Le site est fabriqué en entier à partir d'un seul
  état de `main`. Un nouveau contenu attend comme brouillon ; la modification d'un contenu publié attend dans sa PR.
- **Un brouillon jamais mis en ligne n'apparaît pas dans le site,** ni son titre, ni son adresse, ni son texte. Le
  dépôt est public : il reste lisible sur GitHub.
- **Un contenu déjà mis en ligne, puis repassé en brouillon ou retiré,** garde la page qui l'explique,
  et son titre là où DEC-030 le permet. Dans la liste des identifiants, il est « retiré » jusqu'à son retour. Il peut revenir avec le même identifiant s'il s'agit du même contenu.
- **« À publier » n'est pas « en ligne ».** Le contenu attend la prochaine version (DEC-045).
- **Par langue (DEC-048) :** l'état « brouillon » ou « à publier », la relecture et son empreinte valent pour une
  langue. L'identifiant et la version restent communs. Au lancement, seul le français existe.

## Ce qui refuse une publication

Les règles sont dans leur fiche. Ce tableau dit seulement où les trouver ; en cas de doute, la fiche décide.

| Sujet | Exemple de refus | Règles complètes |
| --- | --- | --- |
| Adresses et liens | Lien vers une page absente ; ligne disparue de la liste des adresses | [CORE-001-F01](CORE-001-adresses.md) |
| Installation et fichiers gardés | Icône absente ; image oubliée dans une leçon hors ligne | [CORE-001-F02](CORE-001-installation.md), [F03](CORE-001-cache.md) |
| Catalogue | Prérequis ou leçon suivante introuvable | [EDU-001](EDU-001-catalogue.md) |
| Leçon | Objectif, exercice ou quiz absent ; sortie simulée non signalée | [EDU-002-F01](EDU-002-lecon.md) |
| Quiz et exercice | Corrigé qui ne réussit pas ; départ déjà réussi | [EDU-002-F02](EDU-002-quiz.md), [F03](EDU-002-exercice.md), [LAB-001-F04](LAB-001-verification.md) |
| Corrections | Passage à relire absent ; erreur prévue aussi acceptée comme juste | [EDU-002-F04](EDU-002-correction.md) |
| Schémas techniques | Description ou source absente | [LAB-002-F01](LAB-002-demarrage.md), [F02](LAB-002-noeuds-proprietes.md), [F03](LAB-002-materiel-noyau.md) |
| Sources | Leçon sans source ; adresse sans `https` | [EDU-001-F03](EDU-001-ressources.md) |
| Recherche et glossaire | Définition trop longue ; résultat vers un brouillon | [EDU-003-F01](EDU-003-recherche.md), [F02](EDU-003-glossaire.md) |
| Points, réussites et badges | Nombre négatif ; identifiant réutilisé ; badge lié à un module inconnu | [GAME-001-F01](GAME-001-bareme.md), [F02](GAME-001-attribution.md), [F03](GAME-001-badges.md) |
| Langue et identifiants | Texte sans langue, même en brouillon ; question, réponse, critère ou passage sans identifiant ; texte du site absent ; traduction publiée sans le français | [I18N-001-F01](I18N-001-langue-identite.md) |
| Projets | Étape sans critère ou sans corrigé | [PROJ-001-F03](PROJ-001-regles-communes.md) |
| Images | Description absente ; figure utile marquée décorative | [UI-001-F04](UI-001-illustrations-mouvement.md) |
| Droits | Élément repris sans licence ou sans accord | [OSS-001-F01](OSS-001-licence-attribution.md) |
| Contenu actif, brouillon compris | Balise HTML dans un contenu, quel qu'il soit (DEC-059 et DEC-060), script, page extérieure incluse, lien `javascript:`, lien autre qu'une adresse `https` ou une page du site, image SVG contenant un script, un gestionnaire d'événement, `foreignObject`, une animation, une ressource ou une référence extérieure ([contrat des illustrations](../06_LABS/visualisations.md), DEC-061) | [Audit §4](../00_PROJECT_AUDIT.md) et cette fiche |

**Balise HTML refusée, texte permis.** Un cours peut montrer `<stdio.h>` ou une balise dans un extrait de
code. Elle s'affiche alors comme du texte. Une balise écrite hors d'un extrait est refusée, car Astro la
laisserait agir dans la page.

Les contenus sont lus comme des données, sans être exécutés, selon [F01](OPS-001-controles-pr.md).

**Chaque règle de ces fiches reçoit un exemple juste et un exemple faux.** Une règle sans exemple faux n'est pas
considérée comme contrôlée. La liste des règles non automatisées est affichée : elles restent à la relecture.

## Les identifiants déjà utilisés

Un identifiant relie les acquis d'un élève à un contenu. Le changer sans le vouloir ferait perdre une réussite,
ou donnerait des points deux fois ([GAME-001-F02](GAME-001-attribution.md)).

- **Une seule liste** garde tous les identifiants entrés dans `main` : parcours, modules, leçons, quiz, exercices, projets, étapes, badges, notions, ressources et figures. Un identifiant est unique dans tout le site. Elle contient aussi les adresses de CORE-001-F01, les renvois et les retraits (DEC-061).
- **Chaque ligne dit** « jamais publié », « publié », « changé » ou « retiré ». Les règles d'adresse ne s'appliquent
  pas à un contenu jamais publié.
- **La ligne passe à « publié »** dans la PR qui met le contenu « à publier », sans attendre la mise en ligne. Un
  contenu « à publier » encore noté « jamais publié » est refusé.
- **La personne qui change le contenu complète la liste** dans la même PR. Une ligne ne disparaît jamais.
- **La comparaison se fait** avec `main` dans une PR ; avec l'état précédent après une fusion ; avec la dernière
  version en ligne à la livraison.
- **Un changement se confirme par écrit :** « même contenu, nouvel identifiant » ou « autre contenu ». Sans cette
  ligne, refus. Le mainteneur juge si la réponse est juste.

## La relecture par une personne

DEC-043 demande qu'une personne qui connaît le sujet relise un cours avant sa publication.

**Ce qu'elle vérifie :** les explications et les réponses sont justes, les sources les confirment et la simulation
est annoncée. Une leçon se relit en une fois, avec son quiz, son exercice et ses figures ; les définitions, par
groupes. Chaque partie garde sa propre trace : seule celle qui change est relue.

**Ce qui est noté :** le contenu, la date, le nom public choisi et une **empreinte**, un code court calculé à partir
du contenu relu. Il change si une lettre change.

- **L'empreinte couvre** tout ce que l'élève voit ou ce qui décide d'une réussite : textes, questions, réponses,
  indices, corrigés, messages d'erreur, état de départ, critères, images, descriptions et sources. Elle ignore
  l'état du contenu, la ligne de relecture, le type de fin de ligne et, pour une source, la date de dernière
  vérification, le titre et l'adresse constatés.
- **Personne ne la calcule à la main.** La personne écrit dans la PR ce qu'elle a relu ; un outil calcule
  l'empreinte ; l'auteur ou le mainteneur ajoute la ligne.
- **Contenus concernés :** leçons, quiz, exercices, projets, définitions et figures techniques.

**Contenu modifié :** la relecture est à refaire. « À relire », employé par [EDU-001-F03](EDU-001-ressources.md)
quand une version de référence change, reste un simple avertissement. Deux exceptions, notées avec l'ancienne et la
nouvelle empreinte, la date et la raison ; un autre changement les annule :

| Exception | Permis | Jamais |
| --- | --- | --- |
| « Forme seulement » | Orthographe, ponctuation, mise en page, lien déplacé vers la même page | Un nombre, une unité, une commande, du code, une négation, un terme technique, une réponse. Une définition (DEC-028). |
| « Retrait seulement » | Enlever une ou plusieurs phrases entières, ou une figure, fausses ou contestées, si le reste se comprend. Enlever un lien douteux (DEC-029), ou un lien, un prérequis ou une « leçon suivante » vers un contenu qui n'est plus publié. | Ajouter, reformuler ou enlever une partie de phrase, sauf un lien. Une définition : la repasser en brouillon. |

Avant d'accepter l'une de ces exceptions, le mainteneur voit ce qui a changé et vérifie que le quiz et l'exercice
restent d'accord avec l'explication.

**En urgence, repasser tout le contenu en brouillon ou le retirer** ne demande aucune relecture. Les liens vers
lui sont corrigés dans la même PR.

**La limite du contrôle.** Il vérifie que la ligne existe et correspond au contenu, pas qui a vraiment relu ni si la
relecture était bonne. Le mainteneur le vérifie, par exemple avec un message de la personne dans la PR. **Une PR qui
ajoute une relecture ou une exception est lue par le mainteneur, hors accord permanent.** Un assistant n'est jamais
relecteur et n'ajoute aucune de ces lignes de sa propre initiative.

- **Auteur qui relit son propre cours :** permis s'il connaît le sujet et si personne d'autre n'est disponible. Il
  refait l'exercice et le quiz à partir du seul texte, un autre jour, et la ligne dit « relu par son auteur ». Le
  bilan du lancement compte ces contenus à part.
- **Nom public et facultatif :** un pseudo suffit. La personne est prévenue **avant** : son nom peut être retiré de
  la version actuelle, pas de l'historique, de la PR ni des copies déjà faites.
  Sans nom, la ligne dit « relecteur non nommé ».

## Les bibliothèques

Une bibliothèque est un morceau de code écrit par d'autres. Ces règles s'appliquent quand le site a du code.

- **Ajouter seulement si nécessaire.** La PR dit à quoi elle sert, pourquoi le navigateur ou le code existant ne
  suffit pas, son poids et qui la maintient.
- **Versions exactes gardées dans le dépôt,** y compris celles amenées par une autre bibliothèque. Une
  installation qui les changerait échoue. L'empreinte de chaque paquet est vérifiée.
- **Nom exact et source officielle** confirmés dans la PR. Les scripts lancés pendant l'installation sont bloqués,
  sauf accord écrit.
- **Licence connue** pour tout ce qui arrive dans le navigateur, selon [OSS-001-F01](OSS-001-licence-attribution.md).
- **Aucun chargement depuis un autre site** pendant la visite : le site doit marcher hors ligne et ne pas
  signaler les élèves à un tiers. Chaque page porte aussi une règle qui demande au navigateur de les refuser
  (DEC-059).
- **Correction imposée.** Quand un outil amène un paquet avec une faille, une version corrigée peut être
  imposée. La raison est notée, et son retrait est essayé à chaque mise à jour de cet outil (DEC-059).

**Une faille connue** peut être annoncée sans que le projet change. Elle ne doit pas rendre rouge la PR d'une
personne qui corrige une faute.

| Moment | Ce qui est vérifié | Effet |
| --- | --- | --- |
| PR, puis sa fusion dans `main` | Les bibliothèques qui changent | Faille grave : refus. Aucun changement : le contrôle l'écrit et réussit. |
| Livraison : sa PR, sa fusion, puis après l'étiquette, 24 heures au plus avant l'envoi (DEC-056) | Toutes | Faille grave : pas de mise en ligne sans réponse écrite |
| Chaque mois | Toutes | Signalée au mainteneur ; ne bloque pas les PR |

**Grave** veut dire « élevé » ou « critique » dans `npm audit`, outils de fabrication compris (DEC-059). Un
niveau inconnu compte comme
grave jusqu'à lecture. Les autres sont signalées, sans bloquer.

**Répondre à une faille grave :** mettre à jour, retirer ou remplacer. Si la partie touchée n'est pas utilisée, ou
si l'outil n'arrive jamais chez l'élève, le mainteneur peut l'accepter, pour une PR comme pour une livraison. Il
écrit pourquoi, et une date de nouvel examen, dans trois mois au plus. Passée cette date, la livraison est de
nouveau refusée. La liste de ces exceptions est un fichier sensible.

## Au moment de publier

Tous les contrôles repassent sur le commit exact qui sera en ligne. S'y ajoutent :

- **même numéro** dans le site et `CHANGELOG.md`, supérieur au précédent et jamais utilisé ; puis, avant l'envoi,
  étiquette au même numéro sur ce commit. Si l'étiquette est déjà posée ailleurs, prendre le numéro suivant
  (OSS-001-F04) ;
- **notes présentes,** avec la rubrique « Vos acquis » ([OSS-001-F04](OSS-001-versions-livraison.md)) ;
- **acquis et exports de chaque format publié** relus par la nouvelle version ;
- **aucun secret reconnu** dans les fichiers livrés, ni chemin d'un ordinateur personnel. Un secret trouvé est
  révoqué, selon [Sécurité](../../SECURITY.md) ;
- **pour le lancement :** au moins 4 modules, 30 leçons, 20 quiz, 15 exercices et 2 projets (cahier §16), tous « à
  publier », avec un quiz par leçon et un module validable dans chacun des quatre parcours.

## Le contrôle mensuel

Les adresses externes suivent déjà [EDU-001-F03](EDU-001-ressources.md), « Entretenir les liens » : essais, suites à
donner et alertes n'y changent pas. Ce lot ajoute seulement, au même moment, la recherche des nouvelles failles, avec
les mêmes limites : sur `main`, en lecture seule, sans secret, message ni commit automatique, jamais obligatoire
pour une PR ou une livraison.

Chaque redirection est vérifiée : `https` seulement, jamais une adresse locale ou privée. Un titre reçu s'affiche
comme du texte, jamais comme une commande.

## Un message utile

Un refus nomme le contenu, la règle, l'endroit et quoi faire. Tous les défauts d'une PR sont montrés ensemble,
groupés par contenu. Un **refus** arrête la publication ; un **avertissement** demande un regard, sans bloquer.
Un message ne recopie jamais un secret trouvé : il donne seulement le fichier et la ligne.

**Pas de bouton « ignorer ».** Si une règle est fausse, on la corrige dans une PR lue par le mainteneur.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Leçon retirée encore utilisée comme prérequis, leçon suivante ou lien | Refus, avec la liste des contenus à corriger dans la même PR. Une définition qui la cite s'adapte seule ([EDU-003-F02](EDU-003-glossaire.md)). |
| Nouvelle règle, anciens contenus non conformes | La PR qui ajoute la règle corrige aussi les contenus, ou les liste avec une date de fin. Aucun nouveau contenu ne profite de ce délai. Passée la date, la livraison est refusée. |
| Relecteur indisponible | Un nouveau contenu reste brouillon ; une modification reste dans sa PR. Les autres contenus ne sont pas bloqués. |
| Liste des failles indisponible | Pas de vert. La livraison attend ; une PR qui ne change aucune bibliothèque n'est pas touchée. |
| Deux PR ajoutent le même identifiant | La deuxième est en conflit, ou rouge après sa mise à jour avec `main`. |
| Petit écran, lecteur d'écran | Le rapport se lit en texte, par contenu puis par défaut. |

## Traçabilité et recette future

`OPS-001` → `OPS-001-F03` → `OPS-001-US03` (T04, T05) et `OPS-001-US04` (T06, T07, T08). Exigences NFR-05 et
NFR-06 ; cahier §§11.2 et 16. **Aucun de ces essais n'est encore exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| OPS-001-T04 : contrôler un contenu | TEST-OPS-001-18 | Brouillon sans quiz → contrôler → vert, « À compléter : quiz » ; rien de lui dans les fichiers du site. Le passer « à publier » → refus. Image sans licence ou script dans un brouillon → refus, rien d'exécuté. Leçon publiée repassée en brouillon → page d'explication seule. |
| OPS-001-T04 | TEST-OPS-001-19 | Pour chaque règle des fiches citées, un exemple juste et un faux → contrôler → juste accepté, faux refusé avec contenu, règle et endroit. Règle sans exemple faux → listée comme non contrôlée. Ancien contenu dont le délai est passé → livraison refusée. |
| OPS-001-T04 | TEST-OPS-001-20 | Trois défauts dans deux leçons → contrôler → trois messages groupés par leçon. Secret factice dans un fichier → fichier et ligne donnés, valeur absente du rapport ; contrôle en échec. |
| OPS-001-T05 : garder les identifiants | TEST-OPS-001-21 | Identifiant modifié sans confirmation, ligne supprimée, identifiant retiré donné à un autre contenu, même identifiant dans deux PR → refus dans les quatre cas. Changement confirmé → accepté. Contenu « à publier » noté « jamais publié » → refus. |
| OPS-001-T05 | TEST-OPS-001-22 | Leçon retirée encore citée comme prérequis → refus avec la liste des contenus à corriger. Leçon retirée citée seulement par une définition → accepté. |
| OPS-001-T06 : noter la relecture | TEST-OPS-001-23 | Leçon publiée et relue → changer un mot, puis seulement une réponse, dans une PR → refus ; une autre leçon est livrée normalement, l'ancien texte reste en ligne. Fin de ligne ou date de vérification d'une source seule → relecture valable. « Forme seulement » → accepté, puis refus au changement suivant ; refus pour une définition. |
| OPS-001-T06 | TEST-OPS-001-24 | Relecture d'une identité connue d'assistant, sans date, ou d'une autre version du texte → refus. « Relu par son auteur » → accepté et compté à part. Nom retiré de la version actuelle → relecture valable. PR qui ajoute une relecture, sous accord permanent → non fusionnée par l'assistant. |
| OPS-001-T07 : contrôler les bibliothèques | TEST-OPS-001-25 | Bibliothèque sans licence, version non fixée, fichier chargé depuis un autre site → refus dans les trois cas. Paquet dont l'empreinte ne correspond pas, script d'installation sans accord écrit → refus. Nom proche d'une bibliothèque connue → repéré à la lecture de la PR. |
| OPS-001-T07 | TEST-OPS-001-26 | Faille grave annoncée hier → PR qui corrige une faute : verte ; livraison : refusée ; réponse écrite avec date : acceptée ; date passée : refusée. PR qui ajoute cette bibliothèque : refusée. Faille moyenne : signalée. Liste indisponible : livraison en attente, PR sans bibliothèque verte. |
| OPS-001-T08 : contrôler une livraison | TEST-OPS-001-27 | Numéro différent dans les notes, rubrique « Vos acquis » absente, numéro déjà utilisé, ancien export illisible, secret factice livré → livraison refusée. Tout corrigé → contrôles refaits sur le nouveau commit, acceptée. Étiquette différente → pas d'envoi. |
| OPS-001-T08 | TEST-OPS-001-28 | 32 leçons dont trois brouillons → demander le lancement → 29 comptées, refus : il en faut au moins 30. |
| OPS-001-T08 | TEST-OPS-001-29 | Contrôle mensuel : nouvelle faille, réponse sans fin, redirection vers une adresse privée → faille signalée, durée limitée, redirection refusée ; aucun message ni commit, PR et livraisons non bloquées. Adresses externes : TEST-EDU-001-14. |
| OPS-001-T06 | TEST-OPS-001-30 | Erreur grave dans une leçon en ligne, aucun relecteur → repasser la leçon en brouillon et corriger les liens → livraison acceptée, page d'explication, acquis gardés. Même cas avec « retrait seulement » → accepté ; un mot ajouté ou une négation enlevée → refus. Autre leçon relue qui menait à celle-ci → lien enlevé avec « retrait seulement », sa relecture reste valable. Lien douteux retiré → accepté, « Lien retiré, remplacement en cours » affiché. |
| OPS-001-T04 | TEST-OPS-001-48 | Leçon en brouillon avec `<b>`, un bouton, un script ou un lien `http` hors d'un extrait → refus, avec l'endroit. `<stdio.h>` et `<script>` dans un extrait de code → acceptés et affichés comme du texte. |
| OPS-001-T04 | TEST-OPS-001-51 | Même essai dans une définition du glossaire, une question, un exercice, une étape de projet et un texte du site → refus à chaque fois, avec l'endroit ; extraits de code acceptés (DEC-060). |
| OPS-001-T04 | TEST-OPS-001-52 | Un défaut à la fois, avec son exemple juste : `#` après une valeur, droits, version d'outil ou réponse sans guillemets, champ inconnu, titre sans nom de passage, code sans nature, schéma sans description, leçon sans « À retenir », quiz de 2 puis de 21 questions → contrôler → refus avec le fichier et la ligne ; `version: 1` d'un quiz, 3 et 20 questions acceptées (DEC-061). |
| OPS-001-T04 | TEST-OPS-001-53 | Leçon placée dans deux modules, quiz employé par deux leçons, prérequis en boucle, contenu à publier sans parent, projet placé après une leçon d'un autre parcours, identifiant déjà pris par une autre nature, question retirée réutilisée → refus dans chaque cas (DEC-061). |
| OPS-001-T04 | TEST-OPS-001-54 | Réponse changée sans nouvelle version ni « même sens », version qui diminue, étape, leçon, module ou projet retiré sans `dans` → refus. Faute de frappe avec « même sens » et « forme seulement » → accepté, même version. « Même sens » seul, sans exception ni nouvelle relecture → refus (DEC-061). |
| OPS-001-T04 | TEST-OPS-001-55 | Question `valeur` ou `association` sans erreur prévue, deux erreurs du même critère sous le même `id`, exercice de lecture sans réponse type, corrigé du terminal dont une commande est refusée, `{champ:…}` ou `{partie:…}` sans correspondance → refus. Attendu `"8,5"` → `8,5` juste en français, `8.5` juste en anglais (DEC-061). |
| OPS-001-T08 | TEST-OPS-001-49 | Pages fabriquées → chercher la règle du navigateur, les scripts, les styles et les liens → règle présente avant tout script ou style, aucun script ni style écrit dans la page. Lien vers un autre site sans `rel="noopener noreferrer"`, ou relié à l'onglet de départ, ou page sans règle → refus. |
| OPS-001-T07 | TEST-OPS-001-50 | Faille grave dans un outil de fabrication → mêmes refus que pour une bibliothèque du site. Correction imposée sans raison notée → refus. |
| OPS-001-T08 | TEST-OPS-001-56 | Leçon d'essai avec quiz et terminal → mesurer ses scripts compressés, scripts communs compris → 60 ko ou moins : acceptée ; au-delà : refus avec le poids et la leçon (DEC-059). |
| OPS-001-T08 | TEST-OPS-001-57 | Page fabriquée d'essai à laquelle on ajoute un script d'un autre site → l'ouvrir dans les trois moteurs → script non exécuté dans chacun, refus noté (DEC-047). |
| OPS-001-T04 | TEST-OPS-001-59 | Ajouter une leçon d'essai complète → comparer les fichiers changés → seuls des fichiers de `contenu/` changent ; dans un site d'essai local, brouillons compris, la leçon apparaît dans le plan et la recherche (NFR-08, DEC-060). |
| OPS-001-T04 | TEST-OPS-001-60 | Figures SVG d'essai, une par défaut : script, attribut `on…`, `foreignObject`, animation, lien `javascript:`, adresse extérieure dans un lien ou un style, `DOCTYPE` qui en appelle une → contrôler → chaque figure refusée, avec le fichier et l'endroit. Une figure SVG faite de formes, de texte et d'une référence interne (`#…`) → acceptée. |
| OPS-001-T04 | TEST-OPS-001-61 | En-têtes de leçon d'essai à l'écriture ambiguë (clé écrite deux fois, valeur entre guillemets) → contrôler et fabriquer → le contrôle et la page lisent les mêmes valeurs, ou le fichier est refusé avec l'endroit. |

## Décisions et hypothèses

**Déjà fixé :** règles de chaque fiche citée ; contrôle mensuel (DEC-029) ; adresses (DEC-030) ; droits (DEC-042) ;
relecture par une personne qui connaît le sujet (DEC-043) ; livraison (DEC-045) ; pas de fusion sans contrôle
(DEC-046).

**Hypothèses :** les contenus sont des fichiers du dépôt ; les nombres du cahier sont des minima.

**Accepté ensuite (DEC-047) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Brouillon accepté dans `main` avec une liste « À compléter » | Écrire en plusieurs fois, sans bloquer. | N'accepter que des contenus finis. |
| Modification non relue gardée dans sa PR, jamais dans `main`, **ce qui précise DEC-043** | Un seul contenu ne bloque pas tout le site. | L'accepter dans `main` et bloquer la livraison. |
| Une seule liste pour tous les identifiants, dès le brouillon, **ce qui étend DEC-023 et DEC-030** | Une seule règle à suivre. | Une liste par domaine, après publication. |
| Relecture notée avec nom public, date et empreinte du texte | On sait ce qui a été relu, pas seulement qu'on a relu. | Une simple case cochée dans la PR. |
| « Forme seulement » et « retrait seulement » décidés par le mainteneur, **ce qui précise DEC-043 et DEC-045** | Une faute ou une urgence ne demande pas de nouveau relecteur. | Relecture à chaque lettre changée. |
| Auteur relecteur permis à défaut d'une autre personne, et compté à part, **ce qui précise DEC-043** | Peu de personnes disponibles. | Toujours une deuxième personne. |
| PR qui ajoute une relecture ou une exception lue par le mainteneur, hors accord permanent ; relectures et failles acceptées ajoutées aux fichiers sensibles, **ce qui précise DEC-043** | Une fausse relecture serait facile à écrire. | Suivre l'accord permanent actuel. |
| Faille grave (« élevé » ou « critique ») : bloque la livraison et la PR qui change des bibliothèques, pas les autres PR | Les personnes extérieures ne subissent pas une annonce du jour. | Bloquer toutes les PR. |
| Faille acceptée par écrit, trois mois au plus | L'exception ne devient pas définitive. | Aucune exception, ou sans date. |
| Délai daté pour les anciens contenus quand une règle est ajoutée | Améliorer les règles sans tout arrêter. | Tout corriger dans la même PR. |
| Scripts d'installation des bibliothèques bloqués, sauf accord écrit | Ils s'exécutent avant toute relecture du code. | Les laisser s'exécuter. |
| Aucun chargement depuis un autre site | Hors ligne et vie privée. | Autoriser certains services. |
| Une règle sans exemple faux est affichée comme non contrôlée | Un vert ne promet que ce qui est essayé. | Faire confiance à la liste des règles. |

## Revue spécialisée

**Consultés :** `ela-exigences`, `ela-securite-plateforme`, `ela-recette`, `ela-pedagogie` et `ela-ci-pages`.

| Constat | Traitement |
| --- | --- |
| **Bloquant :** un texte non relu pouvait attendre dans `main` | Il attend dans sa PR ; `main` ne contient que du contenu relu ou brouillon (TEST-23). |
| **Bloquant :** suite des liens cassés contraire à DEC-029 | Tableau retiré, renvoi à EDU-001-F03. |
| Retrait urgent bloqué par sa propre règle | Contenu repassé en brouillon, ou « retrait seulement » (TEST-30). |
| Empreinte, « forme seulement » et faille grave imprécises | Définies. |
| Relecture facile à inventer ; nom impossible à effacer partout | Limites écrites, lecture par le mainteneur. |
| Contenu déjà publié puis repassé en brouillon oublié | Règle de DEC-030 reprise. |
| Contre-relecture : enlever un lien relançait une relecture ; une négation enlevée changeait le sens | « Retrait seulement » précisé (TEST-23 et 30). |

Contre-relecture des cinq profils : aucun point bloquant restant. Dernières précisions reprises de leurs textes, sans
nouvelle relecture.

## Passation

- **Report de DEC-061 :** format, états, liste des identifiants et relectures sont fixés dans
  [Les contenus](../05_DATA_MODEL/contenus.md). Les contrôles sont écrits pour le projet, sans Zod ; le paquet `yaml`
  lit les fichiers à la fabrication et n'est jamais livré au navigateur.
- **Architecture (DEC-059) :** npm avec versions exactes, `npm audit`, alertes de GitHub entre deux contrôles
  et règle du navigateur sont choisis. Reste à écrire l'outil de contrôle des contenus.
- **`OPS-001-F02` :** les mêmes contrôles sur le commit publié ; étiquette et failles vérifiées après
  l'étiquette, 24 heures au plus avant l'envoi (DEC-056) ; un refus empêche de produire ou d'envoyer le site.
- **`OSS-001-F02`, report fait (DEC-047) :** fichiers sensibles complétés avec les relectures, « forme
  seulement », « retrait
  seulement » et la liste des failles acceptées ; aussi dans `CODEOWNERS` quand leur emplacement est fixé.
- **Phase documentaire 7 :** trouver les personnes qui relisent les cours.

**Suite :** `I18N-001-F01`, séparer la langue et les identifiants. Le catalogue dont il dépend attend
encore l'accord du mainteneur.

## Sources

Règles internes citées plus haut. Aucune source externe n'appuie cette fiche.
