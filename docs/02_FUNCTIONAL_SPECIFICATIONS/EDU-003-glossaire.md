# EDU-003-F02 — Comprendre un mot sans quitter sa leçon

**Proposition à relire · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §9.2](../Cahier_de_charge.md) · [Recherche](EDU-003-recherche.md) ·
[Format de leçon](EDU-002-lecon.md) · [Les 59 notions du lancement](EDU-003-notions.md).

**EDU-003-US02.** En tant qu'apprenant, je veux lire une définition courte d'un mot technique là où
je le rencontre, puis retrouver la leçon qui l'explique.

**Périmètre.** Ce lot fixe le contenu d'une définition, la page du glossaire et les renvois depuis
les leçons. Les ressources documentaires relèvent de `EDU-001-F03`, la recherche de `EDU-003-F01`.

## Exemple

Dans la leçon « Suivre un appel système », le mot **noyau** est souligné en pointillé. L'élève
l'active. Juste après le paragraphe s'affiche :

> **Noyau** (en anglais : *kernel*)
> Partie du système qui gère le matériel et partage le processeur et la mémoire entre les
> programmes.
> Exemple : deux programmes lisent chacun un fichier ; c'est lui qui accède au stockage pour eux.
> Expliqué dans la leçon « Noyau, GNU, distribution : qui fournit quoi ? » (nouvel onglet)
> Voir dans le glossaire (nouvel onglet)
> [ Fermer ]

Il ferme la définition et reprend sa lecture au même endroit.

## Ce que contient une définition

| Élément | Obligatoire | Règle |
| --- | --- | --- |
| Identifiant | Oui | Stable. Corriger le nom ou le texte ne casse aucun lien. |
| Nom | Oui | Celui qu'emploient les leçons, en français quand il est courant. « Device Tree » ou « bootloader » restent en anglais. |
| Autres noms | Non | Vrais synonymes, sigles développés, nom anglais, mots de débutant s'ils désignent la même chose. La langue de chaque nom est notée. Ils servent aussi à la recherche. |
| Définition | Oui | Une à trois phrases courtes, 220 caractères au plus. Elle se comprend sans ouvrir une autre définition. |
| Exemple | Si utile | Un cas concret, en une phrase. |
| Leçons | Oui, ou « aucune » | La leçon qui explique la notion, puis les autres qui l'abordent. |
| Projets | Non | Ceux qui abordent la notion. |
| Source | Oui | Une référence primaire, avec sa version si le sens peut changer. Elle sert à la relecture et n'est pas affichée. |

- **Un nom, une notion.** Deux notions ne partagent aucun nom. Un sens différent, une entrée
  différente.
- **Pas de faux synonyme.** Si deux mots sont proches sans être équivalents, chacun a son entrée et
  la définition dit la différence, comme DTS et DTB.
- **Textes originaux,** exemples compris. Un extrait de tiers, s'il en faut un, porte sa source, sa
  version et sa licence, et son crédit est affiché.
- **Les leçons font foi.** Le glossaire résume ; il n'ajoute pas de notion que la leçon n'explique
  pas, sauf si aucune leçon du lancement ne la traite.
- **Mot du glossaire dans une définition.** Dans une leçon, c'est du texte ordinaire. Sur la page du
  glossaire, il peut mener à son entrée.

La même liste sert à la recherche : noms équivalents, notions abordées par chaque leçon et chaque
projet. Il n'y a donc qu'un endroit à tenir à jour.

## La page du glossaire

- **Une seule page,** par ordre alphabétique, selon les règles d'écriture de la
  [recherche](EDU-003-recherche.md) : ni les accents, ni les majuscules ne comptent, et « I²C » se
  range comme « i2c ». Au début, « Aller à une lettre » donne un lien par lettre présente.
- **Chaque notion** montre son nom, ses autres noms, sa définition, son exemple et sa leçon.
- **Phrase qui mène à la leçon.** « Expliqué dans la leçon… » ; « Abordé dans la leçon… » si la leçon
  principale est retirée et qu'il en reste une autre ; « Pas encore de leçon sur ce sujet. » s'il
  n'y en a aucune.
- **Chaque notion a son adresse.** Un résultat de recherche ou un lien partagé arrive directement
  dessus.
- **Accès.** Depuis la page de recherche, la page des parcours et chaque définition ouverte dans une
  leçon.
- **Pas de recherche à part :** celle du site suffit.
- **Rien à gagner.** Lire une définition ne rapporte rien et n'est pas enregistré.

## Les renvois dans une leçon

- **Première fois seulement.** Un mot du glossaire est actif à sa première apparition dans le texte
  où un renvoi est permis, puis plus du tout.
- **Pas dans la leçon qui l'explique :** elle le définit elle-même. Dans une leçon placée avant, la
  définition dit « Expliqué plus loin, dans la leçon… ».
- **Choisis par l'auteur,** pas posés automatiquement : « signal » peut avoir son sens courant.
  Conseil : seulement les mots utiles à la compréhension, pas plus d'un par phrase.
- **Pas dans un titre, un lien, un bloc de code, une question de quiz, une consigne d'exercice ou un
  indice.** Les corrigés peuvent en contenir.
- **Pas de réponse offerte.** Près d'un exercice ou dans une étape de projet, l'auteur ne renvoie pas
  vers une notion dont la définition répond à ce qui est demandé. La page du glossaire reste
  consultable, comme les leçons : c'est accepté.
- **Sur place.** La définition s'ouvre juste après le paragraphe, la liste ou le tableau qui contient
  le mot. Elle repousse la suite sans la cacher. Une seule est ouverte à la fois. Rien n'est perdu
  dans l'exercice en cours.
- **Projets.** Même fonctionnement sur la page du projet et dans les explications d'une étape, jamais dans ce
  que le site vérifie.

**Aller plus loin.** Dans une leçon, une étape ou la page d'un projet, le lien vers la leçon et
« Voir dans le glossaire » s'ouvrent dans un nouvel onglet et le disent.

| Leçon ouverte depuis… | « Reprendre » |
| --- | --- |
| une définition, dans une leçon, une étape ou la page d'un projet | Ne change pas. |
| la page du glossaire, elle-même ouverte depuis l'une de ces pages, ou depuis une recherche lancée dans une leçon ou une étape | Ne change pas. |
| la page du glossaire, ouverte autrement (parcours, recherche faite depuis l'accueil, lien partagé) | Vise la leçon ouverte. |

C'est la règle déjà retenue pour les projets (DEC-026) et la recherche (DEC-027). Si l'élève passe
ensuite à une autre leçon par le parcours ou « Leçon suivante », celle-ci compte.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Hors connexion | Le glossaire est en cache avec le catalogue et la liste de recherche, dans la même version. Les définitions s'ouvrent. « Connexion nécessaire » précède le lien d'une leçon absente du cache. |
| Glossaire absent ou illisible, dans une leçon | La leçon reste lisible. Activer un mot ouvre, à la place de la définition : « La définition n'est pas disponible pour le moment. » |
| Glossaire absent ou illisible, sur sa page | Sans réseau : « Une connexion est nécessaire pour afficher le glossaire. » Avec le réseau : « Le glossaire n'a pas pu être chargé. » Dans les deux cas, « Réessayer ». |
| Notion retirée | Son adresse mène à la page du glossaire : « Cette définition n'existe plus. » Une leçon publiée ne peut pas y renvoyer. |
| Adresse d'une notion inconnue | Page du glossaire, avec « Cette définition n'existe pas. » |
| Leçon retirée ou non publiée | Son lien disparaît ; la phrase s'adapte comme indiqué plus haut. |
| Impression ou lecture sans script | Le texte de la leçon se comprend sans ouvrir les définitions. |

### Contrôler avant publication

La publication est refusée, en nommant la notion ou la leçon, si :

- un nom, une définition ou une source manque, ou si la définition dépasse 220 caractères ;
- un identifiant manque, est en double ou a déjà servi à une autre notion ;
- deux notions ont un nom identique, une fois comparé selon les règles de la recherche ;
- un renvoi vise une notion inconnue, se trouve à un endroit interdit (titre, lien, bloc de code,
  quiz, consigne, indice) ou dans la leçon qui explique la notion ;
- une leçon ou un projet cité n'existe pas ;
- l'un des quinze mots du cahier (§9.2) n'est le nom ou l'autre nom d'aucune notion.

Un simple avertissement signale un nom contenu dans un autre, comme « Device » dans « Device Tree » :
la recherche les traite à part, mais l'auteur doit le savoir.

Une personne qui connaît Linux relit chaque définition avant sa première publication et après
chaque modification.

### Clavier, lecteur d'écran et petit écran

- **Mot actif.** Un bouton dans la phrase, souligné en pointillé : la couleur ne suffit pas et il ne
  ressemble pas à un lien ordinaire. Son focus est visible. Il peut passer à la ligne. Il est lu avec
  son rôle et son état : « noyau, définition, réduit ».
- **Ouvrir.** L'état devient « développé » et le focus va au nom de la notion, en tête de la
  définition. Le groupe s'appelle « Définition : noyau » ; il est lu une fois. Ouvrir une autre
  définition ferme la première et le focus va à la nouvelle. Le mot utilisé reste visible.
- **Fermer.** Activer de nouveau le mot, « Fermer » (lu « Fermer la définition ») ou Échap, que le
  focus soit dans la définition ou sur le mot. Le focus revient au mot.
- **Définition indisponible.** Le message s'ouvre et se ferme comme une définition ; il
  reçoit le focus et est lu une fois.
- **Langue.** Chaque nom anglais est signalé comme tel au lecteur d'écran, partout où il apparaît.
- **Page du glossaire.** Chaque lettre est un titre de niveau 2, chaque nom un titre de niveau 3. En
  arrivant sur une notion, le focus va à son titre ; sur la page seule, au titre « Glossaire ».
  Activer une lettre place le focus sur son titre.
- **Notion retirée ou inconnue, glossaire non chargé.** Le message est sous le titre « Glossaire » ;
  il reçoit le focus et est lu une fois.
- **« Réessayer ».** Réussite : le focus va à la notion demandée, sinon au titre « Glossaire ».
  Nouvel échec : focus sur le bouton, erreur annoncée une fois.
- **« Connexion nécessaire »** est lu avec le lien qu'il précède.
- **À 360 px,** en « Très grande » : la définition prend la largeur du texte et s'affiche en entier,
  sans cadre qui défile. Les liens par lettre passent à la ligne. Aucun geste ni survol n'est
  nécessaire.

## Les notions du lancement

La [liste des notions](EDU-003-notions.md) en contient 59 : les quinze mots du cahier (§9.2) et
les principaux mots des 32 leçons. Elle donne pour chacune ses noms, sa définition et ses leçons.

Trois notions du cahier n'ont pas de leçon au lancement : DMA, Platform Driver et Sysroot. Elles
sont définies, puisque le cahier les demande, et l'élève est prévenu.

### Effet sur la recherche

L'essai des [recherches de référence](EDU-003-recherche.md) a été refait avec ces 59 notions, par le
même script jetable. Il conduit à trois changements dans les règles de F01 :

- **Une règle s'ajoute.** « Device Tree » contient « Device », un autre nom de « Périphérique ». Sans
  précaution, chercher « périphérique » mêlait les leçons sur le Device Tree aux bonnes. Un contenu
  trouvé seulement par une telle équivalence passe donc en fin de liste. L'exclure tout à
  fait a été essayé et écarté : « kernel » perdait une leçon que « noyau » trouve.
- **Des résultats sont précisés.** `i2c`, `peripheriques` et `journaux` donnent d'abord leur
  définition.
- **Sept recherches s'ajoutent** au tableau, dont `démarrage`, `terminal` et `permissions`.

## Recette future

`EDU-003` → `EDU-003-F02` → `EDU-003-US02`. Critère de l'audit (§2) : chercher « Device Tree » permet
d'ouvrir une définition ou un contenu pertinent. Aucun de ces cas n'est encore développé ni exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| EDU-003-T06 : ouvrir une définition dans une leçon | TEST-EDU-003-13 | Leçon 16, deux étapes déjà déplacées dans l'exercice → activer « noyau » → définition après le paragraphe, ordre des étapes intact, mots de la définition en texte ordinaire. Activer « espace utilisateur » → la première se ferme. « noyau » plus loin dans la leçon → texte ordinaire. Leçon 3, qui l'explique → « noyau » n'est pas actif. Étape d'un projet, réponse déjà saisie → même ouverture, réponse intacte. Page d'un projet, puis corrigé d'un exercice → la définition s'ouvre. |
| EDU-003-T06 | TEST-EDU-003-14 | Clavier, lecteur d'écran, 360 px, « Très grande » → activer « noyau » → « développé », focus sur le nom, groupe lu une fois, *kernel* lu en anglais. Fermer avec Échap, puis avec « Fermer », puis en activant le mot → focus revenu sur le mot à chaque fois. Ouvrir une autre définition → focus sur la nouvelle. Page jamais élargie, aucune partie cachée. |
| EDU-003-T06 | TEST-EDU-003-15 | Leçon 16 dernière ouverte → depuis la définition, ouvrir la leçon 3 → nouvel onglet, « Reprendre » vise toujours la leçon 16. Même résultat en passant par « Voir dans le glossaire ». Leçon 16, recherche dans un nouvel onglet, définition, puis leçon 3 → « Reprendre » vise toujours la leçon 16. Glossaire ouvert depuis la page des parcours, leçon 3 ouverte → « Reprendre » vise la leçon 3. Leçon 1, définition d'une notion expliquée à la leçon 13 → « Expliqué plus loin, dans la leçon… ». |
| EDU-003-T07 : afficher le glossaire | TEST-EDU-003-16 | Ouvrir le glossaire depuis la page des parcours → focus sur « Glossaire », 59 notions ; « Mémoire virtuelle » avant « Microcontrôleur », « I²C » avant « Init ». Activer la lettre M → focus sur le titre « M ». Ouvrir l'adresse de « MMU » → focus sur ce titre. « DMA » → « Pas encore de leçon sur ce sujet. » Dans une définition, un mot du glossaire → mène à son entrée. Chercher « Device Tree », ouvrir le premier résultat → sa définition. Lire dix définitions → ni point, ni donnée enregistrée. |
| EDU-003-T07 | TEST-EDU-003-17 | Glossaire en cache, réseau coupé → page et définitions lisibles ; leçon absente du cache → « Connexion nécessaire » lu avec le lien. Glossaire absent → leçon lisible, message ouvert et fermé comme une définition ; sur la page, focus sur le message ; « Réessayer » sans réseau → focus sur le bouton ; avec → notion demandée. Adresse inconnue, puis notion retirée → message propre à chaque cas, lu une fois, liste complète. Leçon principale retirée → « Abordé dans la leçon… ». |
| EDU-003-T08 : contrôler les notions | TEST-EDU-003-18 | Un défaut à la fois : nom, définition, source ou identifiant absent ; identifiant en double, puis réutilisé ; définition de 221 caractères ; « IRQ » dans deux notions ; renvoi inconnu, dans un titre, un lien, un bloc de code, un quiz, une consigne, un indice ou la leçon qui explique la notion ; leçon, puis projet cité inexistant ; « Sysroot » retiré → demander la publication → refus nommant la notion ou la leçon. « Device » et « Device Tree » → avertissement, sans refus. |
| EDU-003-T08 | TEST-EDU-003-19 | Les 59 notions → faire les recherches de référence → résultats du tableau de F01. |

## Décisions et hypothèses

**Déjà fixé :** glossaire au lancement (audit §2) ; mots équivalents déclarés ici (DEC-027) ;
notions liées aux leçons par la recherche (DEC-027).

**À arbitrer :**

| Choix proposé | Pourquoi | Autre possibilité |
| --- | --- | --- |
| Définition ouverte sur place, dans la leçon | L'élève garde le fil et son exercice. | Un lien vers la page du glossaire. |
| Mot actif à sa première apparition seulement | Un texte qui reste lisible. | À chaque apparition. |
| Aucun renvoi dans les quiz, les consignes et les indices | Une définition pourrait donner la réponse. La page du glossaire reste ouverte à tous. | Les autoriser partout. |
| Renvois choisis par l'auteur | Évite les faux sens. | Pose automatique. |
| Nom français quand il est courant, anglais sinon | Les mots réellement employés par les leçons. | Reprendre les noms du cahier, surtout anglais. |
| 59 notions, dont trois sans leçon | Couvre le cahier et les principaux mots des 32 leçons. | Les quinze mots du cahier seulement. |
| 220 caractères au plus par définition | Se lit d'un coup d'œil sur un téléphone. | Pas de limite, ou une plus haute. |
| Source non affichée | Page simple ; les ressources ont leur propre place (`EDU-001-F03`). | L'afficher sous chaque définition. |
| Leçon et glossaire ouverts dans un nouvel onglet depuis une leçon, une étape ou la page d'un projet | L'essai en cours n'est pas perdu. | Le même onglet, avec un avertissement. |
| Une leçon ouverte depuis une définition ne change pas « Reprendre », **ce qui complète DEC-017** | Même règle que les projets et la recherche. | La traiter comme les autres. |
| Une seule page | 59 entrées courtes. | Une page par notion. |
| Glossaire en cache avec le catalogue et la recherche | Toujours la même version, lisible hors connexion. | Le charger à la demande. |
| Publication refusée s'il manque un mot du cahier | Le §9.2 reste couvert. | Un simple avertissement. |
| Contenu trouvé seulement par l'équivalence d'un nom contenu dans un autre placé en fin de liste, sept recherches de référence de plus et résultats revus pour `kernel`, `journaux`, `i2c` et `peripheriques`, **ce qui complète DEC-027** | « périphérique » donne d'abord les bonnes leçons. | Garder l'ordre actuel. |

**Revue spécialisée.** `ela-exigences`, `ela-ressources`, `ela-recherche`, `ela-accessibilite`,
`ela-pedagogie`, `ela-noyau` et `ela-demarrage` n'ont rien relevé de bloquant. Ils ont fait ajouter
quinze notions et des exemples, corriger une vingtaine de définitions, préciser le focus et les
messages, étendre la règle de « Reprendre » à la page du glossaire, et revoir l'ordre des résultats
de recherche. Ces avis ne valent pas validation humaine.

**Passation.**

- **`EDU-002-F01` :** renvois vers le glossaire dans le texte d'une leçon ; la leçon témoin pourra
  en recevoir.
- **`EDU-001` :** notions abordées par chaque leçon et chaque projet, lues dans cette liste ;
  contrôles ci-dessus.
- **`USER-001-F01` :** si ce choix est accepté, ajouter les définitions et le glossaire aux ouvertures
  qui ne changent pas « Reprendre ».
- **`CORE-001` :** glossaire mis en cache et remplacé avec le catalogue et la liste de recherche.
- **`UI-001` :** aspect d'un mot actif et de sa définition ; accès au glossaire.
- **Relecture humaine :** chaque leçon se comprend sans ouvrir les définitions.
- **Relecture Linux :** les 59 définitions, avec les sources qui manquent encore.
- **Essai sur téléphone :** ouverture d'une définition au milieu d'un texte, nouvel onglet.

**Suite :** `EDU-001-F03`, ressources et versions.
