# UI-001 — Identité visuelle du lancement

Phase documentaire 3 · **Proposition à arbitrer, rien n'est développé** · Prévu pour la première version,
indispensable (MVP, Must). [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §5.1](../Cahier_de_charge.md) ·
[Décisions](../00_PROJECT_AUDIT.md) · [Maquettes](maquettes.md).

**But.** Donner au site un aspect calme, lisible et reconnaissable : un outil de travail pour ingénieur, avec une
petite part de jeu.

**Ce document propose :** les couleurs, la police, les espaces, les boutons, les états, les cadres de code, les
schémas, les badges et le signe du site. Les [maquettes](maquettes.md) fixent l'ordre des blocs ; les fiches de la
phase 2 fixent les règles. En cas de contradiction, la fiche a raison.

![Planche visuelle : couleurs, boutons, états, schéma en trois zones, deux extraits d'écran, terminal, badges,
signe du site et code à lire. Description sous l'image.](planche-visuelle.svg)

*Planche dessinée pour le projet, sans image ni icône reprise, sous [licence MIT](../../LICENSE). Ce n'est pas une
capture du site. Les deux écrans sont abrégés et réduits : les tailles à suivre sont celles des tableaux. Les noms
des badges y sont dessous pour gagner de la place ; dans le site, ils sont à côté. Le style neutre des schémas, à
trait double, n'y est pas dessiné.*

**En mots.** De haut en bas : douze couleurs avec leur code ; un bouton plein, deux boutons à contour, dont un
avec le focus, un lien souligné, un mot du glossaire en pointillé ; les états juste, faux, à retenir et choisi ;
un schéma qui va du matériel au noyau, puis à l'espace utilisateur.

Ensuite, deux écrans de téléphone. L'accueil montre « Reprendre » dans un cadre, avec le seul bouton plein, puis
la progression et les points. Le quiz corrigé montre « 2 sur 3 », la question fausse avec un trait brun-rouge, la
juste avec un trait vert, puis « Recommencer ». À droite : le terminal sombre et son champ clair dessous, les
quatre badges, le signe du site. En bas : un extrait de Device Tree sur fond doux, avec une ligne remarquée.

## Un exemple : Samir lit son résultat

1. Samir envoie son quiz. Le score « 2 sur 3 » est le plus gros texte sous le titre.
2. La première question porte une croix, le mot « faux » et un trait brun-rouge à gauche. L'explication est écrite
   en noir sur blanc.
3. La deuxième porte une coche, le mot « juste » et un trait vert.
4. « Recommencer » a un simple contour : refaire le quiz est possible, pas obligatoire.

Si Samir distingue mal le rouge et le vert, il lit le mot et voit le signe. Il ne perd rien.

## Quatre principes

- **Le texte d'abord.** Fond clair, peu de cadres, aucune image de décor dans une leçon.
- **Une couleur, un sens.** Un texte bleu montre où agir. Le vert dit « juste ». Le brun-rouge dit « à revoir » ou
  « refusé ». Trois dessins sont bleus sans être des commandes : le noyau dans un schéma, les badges et le signe
  du site.
- **Jamais la couleur seule.** Chaque état a aussi un mot, et souvent un signe.
- **Le jeu reste discret.** Quatre badges et une coche animée ; ni confettis, ni son, ni personnage.

## Les couleurs

Le contraste mesure l'écart entre deux couleurs. La règle suivie, WCAG 2.2 niveau AA, demande au moins **4,5**
pour un texte courant et **3** pour ce qui permet de reconnaître une commande ou son état.

### Texte et commandes

| Rôle | Couleur | Employée sur | Contraste |
| --- | --- | --- | --- |
| Texte | `#1B2733` | blanc `#FFFFFF` ; fond doux `#F3F6F8` | 15,16 ; 13,97 |
| Texte second : dates, précisions | `#4A5B6A` | blanc ; fond doux ; sélection | 7 ; 6,45 ; 6,02 |
| Action : liens, boutons, page actuelle | `#0B5C7A` | blanc ; fond doux ; sélection `#E3F0F5` | 7,43 ; 6,84 ; 6,38 |
| Texte blanc d'un bouton plein | `#FFFFFF` | action ; action foncée `#084459`, au survol | 7,43 ; 10,59 |
| Contour d'un champ, d'une case, d'un choix | `#6B7C8A` | blanc ; fond doux ; sélection | 4,3 ; 3,96 ; 3,7 |
| Focus : endroit où agit le clavier | `#B3420A` | blanc ; fond doux ; sélection ; états et zones | 5,67 ; 5,22 ; 4,87 ; 4,84 au moins |
| Filet entre deux parties | `#D3DBE1` | blanc | Décor seulement : jamais le seul repère |

### États

| État | Couleur | Fond | Contraste | Signe et mot |
| --- | --- | --- | --- | --- |
| Juste, réussi, terminé | `#1F6B3A` | `#E8F4EC` | 5,76 | Coche ; « juste » ou « Exercice réussi » |
| Faux | `#9A3B12` | `#FCEFE8` | 6,19 | Croix ; « faux » |
| Saisie refusée, erreur du site | `#9A3B12` | `#FCEFE8` | 6,19 | « ! » dans un triangle, jamais de croix ; le message, qui ne dit pas « faux » |
| Information, « Pas encore atteint », « Non enregistré » | `#5B4300` | `#FFF6DB` | 8,65 | « i » dans un cercle ; le message |

Le texte qui suit le titre d'un état garde la couleur du texte courant. Sur fond blanc, les titres d'état ont un
contraste de 6,51 au moins. Un lien bleu dans un bloc d'état a 6,57 au moins.

- **Correction d'un quiz :** fond blanc et trait de couleur à gauche, car l'explication est longue.
- **Message court :** fond et contour de l'état.
- **Critère d'un exercice :** « Atteint » comme « juste », avec la coche. « Pas encore atteint » comme une
  information, sans croix : l'élève n'a pas fini, il n'a pas échoué.
- **Progression :** « Terminé » en vert ; « En cours » dans la couleur du texte ; « À commencer » et « Connexion
  nécessaire » en texte second. Pas de barre de progression au lancement : « 6 sur 6 » suffit.
- **Attente :** une phrase en texte courant, sans cadre ni signe qui tourne.
- **Lecteur d'écran :** les signes (coche, croix, « ! », « i ») sont ignorés ; le mot ou le message est lu, une
  seule fois, coche animée comprise.

### Terminal simulé

| Rôle | Couleur | Contraste sur `#14202B` |
| --- | --- | --- |
| Commandes et résultats | `#E6EDF2` | 13,97 |
| Invite, par exemple `/projet $` | `#8FD3C1` | 9,64 |
| État de la commande | `#A9B8C4` | 8,13 |

### Zones des schémas

| Zone | Couleur | Fond | Contraste | Trait du cadre |
| --- | --- | --- | --- | --- |
| Matériel | `#7A4A00` | `#FBF1DF` | 6,67 | Continu |
| Noyau Linux | `#0B5C7A` | `#E3F0F5` | 6,38 | Tirets |
| Espace utilisateur | `#5A3E8E` | `#F0EBF8` | 7,13 | Points |
| Autre zone nommée : « Avant Linux », « Device Tree » | `#4A5B6A` | `#F3F6F8` | 6,45 | Double |

Le nom de la zone est toujours écrit. Ce qui n'est ni du matériel, ni le noyau, ni l'espace utilisateur garde le
style neutre : U-Boot s'exécute avant Linux, et le Device Tree est une description, pas un programme. À 360 px,
les zones se placent l'une sous l'autre, dans le même ordre. Les flèches ont la couleur du texte ; leur sens est
expliqué dans la description. Dans un schéma, le bleu désigne le noyau, pas une commande.

**Un seul thème, clair** (DEC-020). Le site ne change pas quand l'appareil est en mode sombre. Si l'appareil
impose ses propres couleurs (contraste élevé), le site les laisse faire. L'anneau de focus, les contours, le trait
de la page actuelle, celui des résultats et le rond choisi ne sont donc jamais faits d'une ombre ou d'un simple
fond. Les signes prennent la couleur du texte. Un schéma garde son propre fond clair.

## Le texte

**Police : celle de l'appareil.** Le site ne fournit aucune police. Il demande la police habituelle du système,
puis une police sans empattement. Pour le code, il demande une police à chasse fixe : toutes les lettres ont la
même largeur.

- **Pour :** rien à télécharger, aucune police redistribuée, donc aucune licence de police à joindre, un texte
  affiché tout de suite, même hors connexion.
- **Contre :** le site n'a pas exactement le même aspect sur chaque appareil. Dans le code, `0` et `O` ou `1` et
  `l` peuvent se ressembler. Une leçon où cette différence compte l'écrit en mots.

| Élément | Taille « Normale » | Épaisseur |
| --- | --- | --- |
| Titre de la page | 28 px | Demi-gras |
| Score du quiz | 28 px | Demi-gras |
| Titre d'une partie | 22 px | Demi-gras |
| Petit titre | 18 px | Demi-gras |
| Texte, boutons, champs | 16 px | Normal ; demi-gras dans un bouton |
| Code et terminal | 16 px | Normal |
| Texte second | 14 px, jamais moins | Normal |

- Toutes ces tailles suivent le réglage « Affichage » (une fois et quart, une fois et demie) et celui du
  navigateur.
- Les tailles en px valent pour un réglage habituel de 16 px ; dans le code, elles suivent ce réglage au lieu
  d'être fixes.
- Interligne : une fois et demie la taille pour le texte, un peu moins pour les titres.
- Une ligne de lecture compte environ 70 caractères au plus. Texte aligné à gauche, jamais justifié.
- Pas de phrase en capitales ni en italique. Un mot en gras suffit pour insister.

## Les espaces et les formes

- **Espaces :** 4, 8, 12, 16, 24, 32 ou 48 px. 16 px entre deux paragraphes et au bord de l'écran du téléphone ;
  32 px entre deux parties.
- **Coins :** légèrement arrondis, 6 px. Pas d'ombre, sauf sous une fenêtre de confirmation, qui a aussi un
  contour ; la page est assombrie derrière.
- **Panneau « Affichage », définition d'un mot, résumé d'import :** fond doux et filet, dans la page.
- **Traits :** 1 px pour un filet ou un champ ; 1,5 px pour un bouton ou un message ; 2 px pour un schéma, 4 px au
  total pour le trait double ; 2,5 px pour un choix sélectionné ou un champ en erreur ; 6 px à gauche d'une
  correction. Un trait qui épaissit ne déplace pas le texte.
- **Cadre :** seulement pour ce qui se détache du cours, par exemple la reprise, une question, un terminal ou un
  schéma. Pas de cadre dans un cadre, sauf un champ.

## Les commandes

| Élément | Aspect | Emploi |
| --- | --- | --- |
| Bouton principal | Fond bleu, texte blanc | La suite conseillée. Un seul par bloc. Après une réussite, la suite reste un lien, comme dans les maquettes. |
| Bouton second | Fond blanc, contour et texte bleus | Les autres actions : « Demander un indice », « Recommencer ». |
| Bouton qui efface | Comme un bouton second, avec un verbe précis : « Effacer ma progression » | Le verbe et la confirmation protègent, pas une couleur d'alarme. |
| Bouton qui ouvre une partie | Bouton second avec un chevron : vers le bas si fermé, vers le haut si ouvert | « Affichage », « Menu », « Dans cette leçon », « Aide », « Installer le site ». Le lecteur d'écran lit l'état, pas le chevron. |
| Fenêtre de confirmation | Le choix sans risque est le bouton plein, en premier ; les autres sont des boutons seconds | « Garder mon travail », puis « Recommencer l'exercice ». |
| Lien | Bleu, toujours souligné dans une page | Aller ailleurs. Même couleur après une visite : c'est la progression qui dit ce qui est terminé. |
| Lien de navigation | Bleu, sans soulignement | Barre du bas ou colonne de gauche. Page actuelle : demi-gras et trait épais, annoncée aussi au lecteur d'écran. « Rechercher », en haut, et les liens du bas de page restent soulignés. |
| Mot du glossaire | Bleu, souligné en pointillé | Ouvre la définition dans la page. |
| Champ, liste, case | Fond blanc, contour gris | Réponse et recherche. Saisie refusée : contour brun-rouge plus épais, et message sous le champ. |
| Choix d'une réponse | Contour gris ; choisi : contour bleu épais, fond bleu très clair, et rond plein ou case cochée | Quiz et exercices de lecture. |

- **Taille à toucher :** au moins 44 × 44 px, hors liens et mots dans une phrase. Un texte long passe à la ligne ;
  le bouton grandit.
- **Au survol :** le bouton plein fonce, le bouton second prend le fond bleu très clair. Rien n'apparaît seulement
  au survol.
- **Focus :** double anneau autour de la commande, d'abord 2 px de blanc, puis 3 px d'orange. Il est dessiné hors
  de la commande, sur le fond de la page. L'orange se détache sur tous les fonds clairs (4,84 au moins) ; le
  blanc, sur le terminal (16,51), où l'orange seul ne suffit pas (2,91). L'anneau n'est coupé par aucun cadre, ni
  caché par l'en-tête ou la barre du bas. Une saisie refusée se reconnaît à son message, le focus à son anneau
  séparé par du blanc.
- **Bouton momentanément sans effet :** fond doux, contour gris, texte second (6,45). La raison est écrite à côté
  et lue avec lui ; son état indisponible est annoncé. S'il a le focus, il le garde. Il ne change pas au survol.
- **Réponse verrouillée :** même texte, même contraste. Le choix fait garde son rond plein ou sa case cochée, et
  les mots « Votre réponse ». Les autres contours deviennent un simple filet. Le résultat est écrit.

## Le code et le terminal

| | Code à lire | Terminal simulé |
| --- | --- | --- |
| Fond | Fond doux `#F3F6F8`, avec un filet | Sombre, `#14202B` |
| Titre visible | Nom du fichier ou langage, par exemple « Device Tree » | « Terminal simulé » |
| Ce qu'on y fait | Lire. Un bouton « Copier » seulement si une fiche le prévoit. | Lire les commandes et leurs résultats |

- **Pas de mots colorés dans le code au lancement.** Le cadre, la police et le titre suffisent à le distinguer du
  cours. Le cahier demande des mots colorés dans l'éditeur Device Tree, prévu après le lancement : la question
  reviendra avec lui.
- Une ligne à regarder est nommée dans le texte (« la ligne `reg` »). Elle peut avoir un fond blanc et un trait de
  la couleur du texte à gauche.
- Un mot de code dans une phrase a la police du code et le fond doux, sans contour : il ne ressemble pas à un
  bouton.
- Une ligne trop longue défile dans son cadre, jamais avec toute la page.
- Le champ de saisie est clair, sous le cadre sombre, avec son étiquette « Commande, dans /projet ».
- Le terminal garde le mot « simulé » dans son titre. Il ne copie l'aspect d'aucun vrai logiciel.

## Les badges et le signe du site

Les badges ont le même cercle bleu clair à contour bleu, de 60 px. Dans la liste, le nom et la condition sont
écrits à côté.

| Badge | Dessin | Idée |
| --- | --- | --- |
| First Boot | Bouton de mise en marche | Le premier démarrage |
| Terminal Master | Invite `>_` | La ligne de commande |
| Kernel Explorer | Trois cercles l'un dans l'autre | Le noyau au centre |
| Device Tree Master | Un nœud relié à deux autres | L'arbre du matériel |

Sur la page du barème, le dessin est le même, obtenu ou non : c'est le mot « obtenu » qui fait la différence. Pas
de cadenas ni de badge grisé. Le dessin est ignoré par le lecteur d'écran, qui lit le nom, « obtenu » s'il l'est
sur la page du barème, puis la condition (GAME-001-F03).

**Le signe du site** est une puce électronique bleue, avec trois broches grises (`#6B7C8A`) par côté, qui contient
l'invite `>_` en blanc. Il dit les deux moitiés du cours : une carte et une ligne de commande.

- Il sert d'icône d'installation, en PNG de 192 et 512 px, et d'icône d'onglet. Sous 32 px, les broches sont moins
  nombreuses et plus épaisses, mais restent visibles : sans elles, le signe ressemblerait à une icône de terminal
  ordinaire.
- Un contour blanc autour de la puce le garde visible sur un fond sombre.
- **Couleurs de l'installation (`CORE-001-F02`) :** `#FFFFFF` pour le fond d'ouverture, `#0B5C7A` pour la barre de
  l'application, si le système les emploie.
- Il n'emploie ni le manchot Tux, ni, à notre connaissance, le logo d'un fabricant ou d'un logiciel. Puce et
  invite sont des symboles courants : le projet n'en revendique pas l'exclusivité. **Avant la mise en ligne,** une
  personne le compare aux icônes de terminal connues, dont celle de PowerShell, et note le résultat.
- Il ne contient pas le nom du site : il reste valable si ce nom change (DEC-042).

## Le mouvement

- **Une seule animation décorative au lancement :** la coche se dessine en 0,4 seconde quand l'élève vient de
  réussir un exercice, un quiz ou une étape de projet pour la première fois, et que la réussite est enregistrée.
  Une seule coche par message, même s'il annonce deux réussites. Rien ne bouge à l'ouverture d'une page, après un
  import ou après un refus d'enregistrement, même si « Réessayer » aboutit ensuite. Le message est lisible dès le
  début.
- **Les schémas n'ont pas d'animation au lancement.** Ils expliquent par des images fixes, si besoin avec « Étape
  précédente » et « Étape suivante », et toujours avec leur texte.
- Les changements de couleur au survol sont immédiats. Rien ne clignote, ne glisse ni ne tourne.
- Animations réduites, sur l'appareil ou dans « Affichage » : la coche est fixe. Si la réduction est demandée
  pendant le dessin, la coche apparaît aussitôt entière (DEC-020).

## Comment le vérifier

**Fait pour cette proposition.** Contrastes calculés avec la formule de WCAG 2.2, arrondis vers le bas. Planche
affichée dans Chrome et regardée. **Pas fait :** aucun essai sur téléphone, avec un lecteur d'écran, ni avec une
personne qui voit mal les couleurs.

| Règle | Test futur |
| --- | --- |
| Contrastes, états lisibles sans couleur, focus | `TEST-UI-001-28` |
| Texte agrandi dans les cartes, le code et les confirmations | `TEST-UI-001-27`, `TEST-USER-001-46` |
| Schéma compris sans couleurs ni flèches | `TEST-UI-001-47` |
| Texte agrandi, schéma et cadres à 360 px | `TEST-UI-001-54` |
| Animations réduites | `TEST-USER-001-47`, `TEST-UI-001-50` |
| Icônes déclarées et présentes | `TEST-CORE-001-09`, `TEST-CORE-001-10` |
| Badges : nom, « obtenu », dessin non lu | `TEST-GAME-001-25` |

Six cas nouveaux sont proposés dans
[UI-001-F02](../02_FUNCTIONAL_SPECIFICATIONS/UI-001-composants-focus.md#tests-proposés-avec-lidentité-visuelle) :

| Règle | Test futur |
| --- | --- |
| Focus visible sur chaque fond | `TEST-UI-001-60` |
| Mode sombre et contraste élevé imposé | `TEST-UI-001-61` |
| Signe du site à chaque taille | `TEST-UI-001-62` |
| Coche animée une seule fois | `TEST-UI-001-63` |
| Refus, « faux » et « Pas encore atteint » distincts en noir et blanc | `TEST-UI-001-64` |
| Badges, zones, code et terminal distincts en noir et blanc | `TEST-UI-001-65` |

## À arbitrer

| Choix proposé | Pourquoi | Alternative |
| --- | --- | --- |
| Fond clair et bleu pétrole | Calme, bien contrasté, éloigné du rouge et du vert des résultats. | Une couleur plus vive, ou un site sombre. |
| « Faux » en brun-rouge, avec une croix et le mot | Se voit sans crier à la faute. | Rouge vif. |
| Saisie refusée : signe « ! », sans croix ni mot « faux » | Une réponse illisible n'est pas une réponse fausse (UI-001-F02). | Même signe que « faux ». |
| « Pas encore atteint » comme une information, sans croix | L'exercice n'est pas fini, il n'est pas raté. | Même aspect que « faux ». |
| Police de l'appareil | Rien à télécharger ni à créditer. Limite : aspect un peu différent selon l'appareil. | Fournir une police libre (OFL) avec le site. |
| Code sur fond clair, terminal sur fond sombre | On distingue tout de suite un fichier d'une suite de commandes. | Tout en sombre. |
| Pas de mots colorés dans le code au lancement ; **le cahier (§§4 et 7.3) les demande dans l'éditeur Device Tree, prévu après** | Aucun outil de plus, aucun contraste de plus à vérifier. | Coloration par langage dès le lancement. |
| Tailles de 14 à 28 px, lignes d'environ 70 caractères, ni italique ni phrase en capitales | Lisible sur téléphone ; peu de tailles à retenir. | Plus de tailles, texte plus petit. |
| Espaces fixes, coins de 6 px, ombre seulement sous une confirmation | Aspect calme et régulier. | Cartes avec ombres. |
| Un seul bouton plein par bloc | La suite conseillée se voit. | Tous les boutons pleins. |
| « Effacer » sans couleur d'alarme ; choix sans risque en bouton plein | Le verbe et la confirmation protègent. Limite : le bouton se remarque moins. | Bouton rouge. |
| Lien de même couleur après une visite | La progression dit ce qui est terminé. Limite : on ne voit pas les pages déjà ouvertes. | Couleur de lien visité. |
| Liens de navigation sans soulignement | Leur place et la page actuelle les signalent. | Tout souligner. |
| Ni signe d'attente qui tourne, ni barre de progression | Le texte suffit, rien ne bouge. | Les ajouter comme décor. |
| Double anneau blanc et orange pour le focus | Visible sur tous les fonds. | Anneau du navigateur. |
| Zones de schéma : une couleur et un trait chacune, style neutre pour « Avant Linux » et « Device Tree » | Se distinguent même en noir et blanc. | Couleurs seules avec le nom. |
| Quatre badges ronds, même dessin obtenu ou non, **ce qui complète DEC-024** | Pas d'impression de manque. | Badge gris ou cadenas avant l'obtention. |
| Signe du site : puce et invite `>_` ; barre de l'application bleue | Dit le sujet sans logo d'un tiers, ni nom du site. | Initiales du site. |
| Une coche animée, seulement à la première réussite d'un exercice, d'un quiz ou d'une étape de projet, **ce qui précise DEC-015 et l'étend aux projets** | Petite récompense, courte et facultative. | Aucune animation, ou pas pour une étape de projet. |
| Chevron sur les boutons qui ouvrent une partie ; bouton sans effet en gris lisible, avec sa raison | On voit ce qui s'ouvre et pourquoi une action manque. | Aucun signe ; bouton pâle. |
| Aucune animation dans les schémas au lancement, **ce qui précise DEC-037** | Les figures du lancement sont déjà prévues fixes ; rien de plus à développer. | Animer le démarrage. |
| Une planche en image dans le dépôt, **ce qui complète DEC-057** | Des couleurs ne se montrent pas en texte. Le fichier SVG se compare et se corrige comme un texte. | Seulement les tableaux. |

## Relectures

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-systeme-visuel` | **Bloquant :** zones « Avant Linux » et « Device Tree » sans style. États et commandes incomplets ; terminal de la planche contraire aux maquettes. | Style neutre, états, commandes et planche corrigés. |
| `ela-exigences` | **Bloquant :** une saisie refusée ressemblait à une réponse fausse. Choix nouveaux non listés, règles sans test. | Signe distinct ; choix et tests ajoutés. |
| `ela-accessibilite` | Contraste du focus mal annoncé, contraste élevé imposé et description de la planche incomplets. | Valeurs recalculées, règles et description ajoutées. |
| `ela-licences` | Signe trop proche d'une icône de terminal en petite taille. | Broches gardées, comparaison avant la mise en ligne. |

Contre-relecture favorable. Dernières retouches reprises des textes proposés, sans nouvelle relecture. Aucune
relecture humaine.

## Passation

- **Architecture (phase 4, DEC-003) :** ces valeurs ne choisissent aucun outil. Les écrire une seule fois dans le
  code, sous des noms de rôle (« action », « juste »), pas de couleur.
- **`CORE-001-F02` :** produire les PNG à partir du signe. Ne pas déclarer d'icône recadrable sans l'avoir
  dessinée et vérifiée.
- **Schémas des leçons :** reprendre ces zones et leurs traits, y compris le style neutre (`LAB-002-F01` et
  `F03`).
- **`USER-001-F01` :** la phrase d'accueil avec « Linux® » n'apparaît qu'à la première visite. Dire si cela
  suffit, avec la page « Crédits et licences », ou où l'écrire quand l'élève revient.
- **Après accord :** reporter les choix dans `UI-001-F02`, `UI-001-F04`, `GAME-001-F03` et `CORE-001-F02`.
- **Après le lancement :** six autres badges, avec leurs cours ou projets ; coloration, avec l'éditeur Device
  Tree. Thème sombre seulement si un besoin est montré.

**Suite :** architecture et DEC-003 (phase 4).

## Sources

Consultées le 27 décembre 2026.

- [WAI, contraste du texte](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) et
  [contraste non textuel](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) : seuils de 4,5 et
  3.
- [WAI, technique C40](https://www.w3.org/WAI/WCAG22/Techniques/css/C40.html) : focus de deux couleurs. Elle
  demande un écart de 9 entre les deux ; le nôtre est de 5,67. La garantie « sur tout fond » ne vaut donc pas
  ici : le contraste est vérifié fond par fond.
- [MDN, `font-family`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family) :
  polices du système et leurs limites.
