# GAME-003-F01 — Voir ses jours d'apprentissage, sans pression

**Règles acceptées (DEC-050), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §6.5](../Cahier_de_charge.md) · [Page d'accueil](USER-001-tableau-de-bord.md) ·
[Sauvegarde](USER-001-sauvegarde-locale.md) · [Points](GAME-001-bareme.md).

**GAME-003-US01.** En tant qu'apprenant, je veux voir que je reviens régulièrement, pour garder une habitude, sans
être puni si je m'arrête.

**Prérequis.** Les réussites et les quiz envoyés sont enregistrés avec leur date et leur jour local
(`USER-001-F02`, DEC-050).
**Déclencheur.** L'ouverture de l'accueil, ou l'enregistrement d'une réussite ou d'un quiz envoyé.
**Données.** Dates des réussites, déjà enregistrées. La date des quiz envoyés et le jour local le sont aussi, dès
le lancement (DEC-050).

**Périmètre.** Compter des jours et des semaines d'apprentissage. Ni rappel, ni notification. Le temps passé n'est
pas mesuré (DEC-017).

## Un exemple

Lina apprend le mardi et le samedi.

| Semaine | Ce qu'elle fait | Ce que montre l'accueil le dimanche |
| --- | --- | --- |
| 1 | Un quiz réussi mardi, un exercice réussi samedi | « Cette semaine : 2 jours d'apprentissage. » |
| 2 | Un quiz envoyé, non réussi | « Cette semaine : 1 jour d'apprentissage. 2 semaines de suite. » |
| 3 | Rien : elle est malade | « 2 semaines de suite. », sans parler de la semaine vide |
| 4 | Un quiz réussi | « Cette semaine : 1 jour d'apprentissage. 3 semaines, avec une pause. » |

## Ce qui compte

- **Un jour d'apprentissage** contient au moins un quiz envoyé, même raté, ou une première réussite d'exercice,
  d'étape de projet ou de défi. Se tromper, c'est travailler. « Leçon terminée » et « projet terminé » ne comptent
  pas à part : le site peut les enregistrer seul, après un import ou un nouveau catalogue.
- **Ne comptent pas :** ouvrir le site, lire, faire défiler, laisser une page ouverte. Le site ne peut pas dire si
  c'était un apprentissage. Refaire un exercice déjà réussi ne compte pas non plus, car rien n'est enregistré. Un
  quiz refait et envoyé compte. Le réglage l'explique : « Compte les quiz envoyés et les premières réussites. »
- **Une semaine active** contient au moins un jour d'apprentissage. Elle va du lundi au dimanche.
- **Une série** est une suite de semaines actives. **Une semaine vide la met en pause ; deux semaines vides de
  suite la terminent.** La suivante commence normalement.
- **La semaine en cours** ne termine jamais une série : elle n'est pas finie.

Compter en semaines s'écarte du cahier, qui parle de jours consécutifs. Un étudiant ou un salarié qui apprend deux
fois par semaine n'aurait sinon jamais de série.

## Règles

- **Série calculée, jamais enregistrée,** comme les points (DEC-018). Un import peut donc compléter une ancienne
  semaine ou, plus rarement, déplacer un jour, car une seule date est gardée par exercice ou étape (DEC-015). La
  phrase est recalculée, sans annonce.
- **Le jour local est enregistré** avec chaque quiz envoyé et chaque réussite. Un voyage ne change donc pas les
  jours passés. Une date placée dans le futur est ignorée dans ce calcul, sans toucher à la réussite.
- **Rien à gagner ni à perdre :** ni points, ni badge, ni niveau. La date est déclarée par l'appareil ; elle ne
  prouve rien (`EDU-002-F05`).
- **Aucune perte annoncée.** Quand une série se termine, l'accueil n'en parle pas. Jamais « série perdue », « plus
  que 2 heures » ni objet à acheter ou à utiliser pour la sauver.
- **L'élève peut masquer cette ligne** dans « Affichage ». Le réglage reste sur l'appareil, hors de l'export, comme
  les autres (DEC-020). « Rétablir » affiche de nouveau la ligne.

## Ce que voit l'élève

- **Accueil :** une phrase sous « Votre progression ». Elle apparaît au deuxième jour d'apprentissage. Ni flamme,
  ni calendrier rempli de cases vides.
- **Une série** n'est écrite qu'à partir de deux semaines : « 3 semaines de suite », ou « 3 semaines, avec une
  pause », ou encore « avec des pauses » s'il y en a plusieurs. Les pauses ne sont pas comptées comme semaines.
- **Après une absence :** « Reprendre » garde la première place. Rien ne dit depuis combien de temps l'élève n'est
  pas venu.
- **Aucun message** ne s'ajoute à celui d'une réussite.

| Situation | Comportement attendu |
| --- | --- |
| Première visite, ou un seul jour | Rien. |
| Semaine en cours vide, série existante | « 3 semaines de suite », sans parler de la semaine en cours. Même phrase pendant la pause. |
| Série terminée, ou une seule semaine active, et semaine en cours vide | Rien. La ligne revient au prochain jour d'apprentissage. |
| Réussite non enregistrée | Elle ne compte pas tant que l'enregistrement a échoué. |
| Même essai de quiz importé deux fois | Compté une fois, à son jour. Deux essais différents gardent chacun leur jour. |
| Progression effacée | La ligne disparaît. |
| Progression illisible | Rien ici ; le message habituel suffit. |
| Horloge de l'appareil fausse, puis corrigée | Les dates passées restent telles quelles ; une date future attend son jour. |
| Hors connexion | Même résultat. |

**Lecteur d'écran et petit écran.** C'est une phrase ordinaire, lue avec la page, sans annonce ni animation. À 360
px, elle passe à la ligne.

## Traçabilité et recette future

`GAME-003` → `GAME-003-F01` → `GAME-003-US01` (T01, T02). Cahier §6.5. **Aucun de ces essais n'est encore
exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| GAME-003-T01 : calculer les jours et les séries | TEST-GAME-003-01 | Les quatre semaines de l'exemple → ouvrir l'accueil chaque dimanche → phrases de l'exemple. Deux semaines vides, puis un quiz → « Cette semaine : 1 jour d'apprentissage. », rien sur l'ancienne série. Semaines active, vide, active, vide, active → « 3 semaines, avec des pauses ». |
| GAME-003-T01 | TEST-GAME-003-02 | Dimanche 23 h 59, puis lundi 0 h 01 → deux jours, deux semaines. Passage à l'heure d'été, puis changement de fuseau → jours passés identiques. Date de demain → ignorée aujourd'hui, comptée demain. |
| GAME-003-T01 | TEST-GAME-003-03 | Lire dix leçons, refaire un exercice déjà réussi → aucun jour. Quiz raté enregistré → un jour. Quiz déjà réussi, refait et envoyé un autre jour → un jour de plus. Écriture refusée → aucun jour. Leçon terminée par un nouveau catalogue → aucun jour. Points, badges et niveau → jamais changés par la régularité. |
| GAME-003-T01 | TEST-GAME-003-04 | Exporter, effacer, importer → même phrase. Importer une ancienne sauvegarde qui remplit une semaine vide → série recalculée, sans annonce. Importer deux fois → même phrase. Exercice réussi en version 2 le 1er juin et en version 1 le 10 → seul le 10 compte, dans les deux sens de fusion. |
| GAME-003-T02 : montrer la régularité | TEST-GAME-003-05 | Un seul jour → rien. Trois semaines d'absence, progression effacée ou illisible → aucune ligne ; « Reprendre » en premier dans le premier cas. Réseau coupé → même phrase. Masquer la ligne, recharger → toujours masquée ; export sans ce réglage ; « Rétablir les réglages d'origine » → ligne affichée de nouveau. |
| GAME-003-T02 | TEST-GAME-003-06 | Lecteur d'écran, 360 px, « Très grande » → phrase lue une fois avec la page, au singulier et au pluriel, page non élargie. |

## Décisions et hypothèses

**Déjà fixé :** suivi bienveillant (cahier §6.5) ; temps non mesuré (DEC-017) ; aucun point pour le retour
quotidien (`GAME-001-F01`) ; date déclarée et indicative (DEC-015).

**Constat :** la date est un instant UTC (`EDU-002-F05`). Elle ne suffit pas après un voyage ; le jour local est
donc enregistré avec elle.

**Accepté ensuite (DEC-050) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Séries en semaines, **écart au cahier §6.5** | Convient à ceux qui apprennent deux fois par semaine. | Jours consécutifs. |
| Une semaine vide met en pause, deux terminent | Une maladie ou des vacances courtes ne changent rien. | Arrêt à la première semaine vide. |
| Un quiz raté compte ; sa date est donc enregistrée, **ce qui complète `EDU-002-F02` et DEC-018** | L'effort est réel. | Seulement les réussites. |
| Jour local enregistré avec chaque date, **ce qui complète DEC-015 et DEC-018** ; il est aussi dans l'export | Un voyage ne change pas les jours passés. | Recalculer dans le fuseau actuel. |
| Date future ignorée jusqu'à ce jour | Une horloge fausse ne crée pas de série. | La compter aussitôt. |
| Exercice raté ou refait non compté | Rien n'est enregistré (DEC-011). | Enregistrer ces essais. |
| Phrase sur l'accueil au deuxième jour, série dès deux semaines, **ce qui complète DEC-017** | Rien qui ressemble à un échec au début. | Dès le premier jour. |
| Ni rappel, ni récompense, ni annonce | Envie de revenir, sans peur de perdre. | Des points ou une notification. |
| Phrase affichée par défaut, avec un troisième réglage pour la masquer, **ce qui modifie DEC-020** | Utile à certains, gênante pour d'autres. | Masquée par défaut. |
| Semaine du lundi au dimanche | Usage en France. | Sept derniers jours. |

**Précisé ensuite (DEC-050) :** jour local enregistré aussi avec les badges ; à date égale, jour local le plus
ancien gardé ; fichier refusé si un jour local s'écarte de plus d'un jour de la date UTC. Règles dans
`GAME-001-F03`, `EDU-002-F05` et `USER-001-F03`.

## Passation

- **Phase documentaire 5 (données) :** garder la date et le jour local dans la première version du format.
- **`EDU-002-F02`, `EDU-002-F05`, `USER-001-F02` et `F03` :** date des quiz envoyés et jour local, à enregistrer,
  exporter et fusionner. Reports faits (DEC-050) : ces dates font partie de la première version du format.
- **`USER-001-F01` et `F04` :** phrase d'accueil et réglage, au moment de développer ce lot.
- **Essai avec des débutants :** la phrase encourage-t-elle, ou met-elle la pression ?

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-defis-revision` | **Bloquant :** un jour passé pouvait changer en voyage. Cas de plusieurs pauses et de série terminée absents. | Jour local à enregistrer, soumis à accord ; cas et tests ajoutés. |
| `ela-exigences` | **Bloquant :** une leçon terminée par un nouveau catalogue créait un jour. Choix et tests manquants. | Seules les actions de l'élève comptent ; choix, tests et fiches touchées ajoutés. |
| `ela-progression-locale` | Un import peut aussi déplacer un jour ; prérequis faux. | Règle, test et prérequis corrigés. |

Contre-relecture favorable des trois profils. Dernières retouches reprises de leurs textes, sans nouvelle
relecture.

**Suite :** `USER-002-F01`, notes et favoris.

## Sources

Cahier §6.5 et règles internes citées plus haut. Aucune source externe n'est utilisée.
