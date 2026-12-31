# LAB-001-F05 — Recommencer sans crainte

**Règles acceptées, non développées · MVP · Must.** [Cahier §7.1](../Cahier_de_charge.md) ·
[Règles de l'exercice](EDU-002-exercice.md) · [Fichiers](LAB-001-systeme-fichiers.md) ·
[Saisie et historique](LAB-001-aide-historique.md) · [Vérification](LAB-001-verification.md).

**LAB-001-US05.** En tant que débutant, je veux pouvoir repartir du début quand mon
essai est mal engagé, en sachant ce que je perds et ce que je garde.

**Périmètre.** EDU-002-F03 dit que « Recommencer » est toujours disponible. Ce lot dit ce
qui est remis au départ dans le terminal, ce qui ne l'est pas et comment éviter un
effacement par erreur.

## Exemple : la leçon 8 mal engagée

L'élève a déjà réussi cet exercice hier. Aujourd'hui, il tape `touch config`, puis
`mkdir logs`, et vérifie l'exercice. Le bilan indique que `config` est un fichier et propose de recommencer,
car aucune commande du terminal ne supprime un fichier.

Il choisit **Recommencer**. Le site demande : « Recommencer cet exercice ? Les fichiers,
les commandes et les réponses de cet exercice seront effacés. Vos réussites enregistrées
et les indices ouverts sont conservés. » Il confirme. Il retrouve `/projet` vide, un champ de commande vide et la
consigne. L'indice qu'il avait ouvert reste lisible et l'exercice est toujours indiqué
comme déjà réussi.

## Ce qui est effacé, ce qui reste

| Élément | Après « Recommencer » |
| --- | --- |
| Fichiers, répertoires, droits, répertoire courant, processus fictifs | Ceux du départ, à l'identique |
| Commandes envoyées, leurs sorties, historique et ligne en cours | Effacés |
| Champs de réponse et bilan de vérification | Vidés |
| Corrigé | De nouveau masqué |
| Indices déjà ouverts | Restent lisibles |
| Réussite enregistrée, XP et leçon terminée | Restent acquis |
| Réussite non enregistrée (stockage refusé) | Reste indiquée jusqu'au rechargement |
| Quiz de la même leçon, réponses en cours comprises | Inchangé |
| Version de l'exercice | Celle déjà affichée ; une nouvelle version attend le prochain chargement |
| Autres exercices, autres onglets | Inchangés |

## Règles

- **Toujours le même départ.** Chaque essai part d'une copie neuve de l'état fourni par
  l'auteur. Aucune commande ne peut modifier l'original : recommencer dix fois donne dix
  fois le même départ. Rien n'est rejoué.
- **Confirmer seulement s'il y a quelque chose à perdre.** Le site demande confirmation
  si, dans l'essai en cours, une commande a été envoyée, ou si le champ de commande ou un
  champ de réponse n'est pas vide. Sinon, ou si l'essai est terminé par la réussite ou le
  corrigé, il recommence aussitôt.
- **Deux choix clairs :** « Garder mon travail » et « Recommencer l'exercice ». Garder son
  travail ne change rien, pas même la ligne en cours.
- **Tout ou rien.** Si le départ ne peut pas être reconstruit, le travail reste en place :
  « L'exercice n'a pas pu recommencer. Votre travail est intact. Rechargez la page pour
  repartir du début. »
- **Depuis le bilan.** L'auteur indique, pour chaque erreur prévue, si elle oblige à
  recommencer. Un bouton « Recommencer » suit alors le message, avec la même confirmation.
  Il accompagne toujours « Chemin bloqué » ([F04](LAB-001-verification.md)).

### Recommencer, recharger, quitter

| Action | Effet sur l'essai |
| --- | --- |
| Lire un passage de la même leçon, un indice ou l'aide | Aucun |
| Changer d'onglet ou d'application, puis revenir | Aucun, tant que le navigateur garde la page |
| Ouvrir une autre page dans le même onglet, puis revenir, même par le bouton Retour | Nouvel essai, au départ, indices refermés |
| Recharger, fermer l'onglet, ou page libérée par le téléphone | Nouvel essai, au départ, indices refermés |

Il n'y a donc jamais deux essais en cours dans un même onglet. Une phrase le dit avec
la consigne, avant le terminal : « Vous pouvez relire cette leçon sans perdre votre essai.
Il sera effacé si vous rechargez la page ou si vous en ouvrez une autre à sa place. » Le
site n'ouvre pas d'autre avertissement au moment de partir.

### Clavier, lecteur d'écran et petit écran

| Moment | Focus | Lecture |
| --- | --- | --- |
| Confirmation ouverte | « Garder mon travail », le choix sans risque | La question et ce qui sera effacé, puis le bouton |
| « Garder mon travail » ou Échap | Bouton utilisé pour recommencer | — |
| Exercice recommencé, avec ou sans confirmation | Titre de la consigne | « Exercice remis au départ », affiché et lu avec ce titre, sans annonce séparée |
| Échec | Message d'échec, affiché juste après le bouton « Recommencer » utilisé ; la confirmation est fermée | Ce message |

La confirmation est une fenêtre nommée par sa question. Tant qu'elle est ouverte, le reste
de la page n'est atteignable ni au clavier, ni au toucher, ni au lecteur d'écran ; Tab et
Maj+Tab passent d'un bouton à l'autre. Le bouton Retour du téléphone équivaut à « Garder
mon travail », et un appui à côté ne fait rien. À 360 px, les deux boutons sont l'un sous
l'autre et leur texte est entier.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Hors connexion, exercice en cache | « Recommencer » fonctionne sans réseau. |
| Stockage refusé | Pareil. |
| Double appui sur « Recommencer l'exercice » | Un seul nouvel essai. |
| Exercice sans terminal | [EDU-002-F03](EDU-002-exercice.md) s'applique : même confirmation, si une réponse diffère du départ (DEC-041). |

## Recette future

`LAB-001` → `LAB-001-F05` → `LAB-001-US05`. Critère de l'audit : réinitialiser un exercice
ne change pas son voisin. Aucun de ces cas n'est encore développé ni exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| LAB-001-T19 : revenir au départ | TEST-LAB-001-42 | Leçon 8 déjà réussie, un indice ouvert, `touch config` et `mkdir logs` envoyés, exercice vérifié → recommencer et confirmer → `/projet` vide et courant ; historique, ligne, sorties et bilan vides ; indice lisible, « déjà réussi » affiché, aucun XP en plus. |
| LAB-001-T19 | TEST-LAB-001-43 | Leçon 10 → `chmod 000 mesures.txt`, recommencer et confirmer, deux fois de suite → `ls -l` montre à chaque fois les droits `666` et le propriétaire du départ. |
| LAB-001-T19 | TEST-LAB-001-44 | Leçon 8 ouverte dans deux onglets, leçon 10 dans un troisième, chacune modifiée → recommencer dans le premier → les deux autres onglets sont inchangés. |
| LAB-001-T19 | TEST-LAB-001-45 | Réseau disponible, version 2 publiée pendant un essai en version 1 → recommencer → version 1. Recharger → version 2. |
| LAB-001-T20 : éviter un effacement par erreur | TEST-LAB-001-46 | Exercice tout juste ouvert → recommencer → pas de confirmation, focus sur le titre de la consigne, « Exercice remis au départ » lu une fois. Taper `mk` sans envoyer, recommencer → confirmation ; « Garder mon travail » → `mk` intact, fichiers inchangés, focus sur « Recommencer ». Après une réussite → pas de confirmation. |
| LAB-001-T20 | TEST-LAB-001-47 | `mkdir logs` envoyé, un indice ouvert → lire un passage de la leçon, puis revenir → `logs` présent. Ouvrir une autre leçon, puis Retour → départ, sans commande rejouée, indice refermé. |
| LAB-001-T20 | TEST-LAB-001-48 | Départ impossible à reconstruire → recommencer et confirmer → confirmation fermée, focus sur le message d'échec ; fichiers, historique et ligne intacts. Même essai depuis le bouton du bilan → message après ce bouton, bilan toujours affiché. |
| LAB-001-T21 : recommencer sans la vue ni la souris | TEST-LAB-001-49 | Clavier et lecteur d'écran à 360 px, un message du bilan conseille de recommencer → activer son bouton → question et effets lus une fois, focus sur « Garder mon travail ». Tab, puis Maj+Tab → seulement les deux boutons ; en lecture libre, le terminal n'est pas atteint. Échap → focus sur le bouton du bilan, travail intact. Rouvrir et confirmer → titre de la consigne et « Exercice remis au départ » lus une seule fois. Envoyer ensuite `mkdir logs`, choisir « Recommencer » au toucher, puis Retour → confirmation fermée, `logs` toujours présent. |
| LAB-001-T19 | TEST-LAB-001-50 | Exercice en cache, réseau coupé, stockage refusé → réussir, puis recommencer → départ, réussite toujours indiquée « Non enregistré sur cet appareil ». Recharger → exercice non réussi. |
| LAB-001-T20 | TEST-LAB-001-51 | Exercice avec un champ de réponse rempli, aucune commande envoyée, une réponse de quiz en cours → recommencer → confirmation. Appuyer deux fois sur « Recommencer l'exercice » → un seul nouvel essai, champ vide, réponse du quiz intacte. Demander le corrigé, puis recommencer → pas de confirmation, corrigé masqué, saisie possible. |
| LAB-001-T19 | TEST-LAB-001-52 | Leçon 8, essai complet du domaine → `ls -R` refusé, `touch config`, `mkdir logs`, vérifier → 1 sur 2. Recommencer et confirmer, `mkdir logs config`, `touch reseau.conf`, vérifier → 1 sur 2, emplacement nommé. `touch config/reseau.conf`, vérifier → 2 sur 2, une seule réussite transmise. |

## Décisions et hypothèses

**Déjà fixé** par [EDU-002-F03](EDU-002-exercice.md) et DEC-011 : action toujours disponible,
limitée à cet exercice, indices lisibles, réussite conservée, retour au départ au
rechargement comme après avoir quitté la page. Par DEC-013 : aucun historique gardé entre
deux essais.

**Décidé ensuite (DEC-016) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Confirmation seulement s'il y a un travail à perdre | Protège d'un appui par erreur sans gêner le reste du temps. | Jamais de confirmation, avec un bouton « Annuler » ensuite. |
| Aucune confirmation après une réussite ou un corrigé | L'essai est terminé : il n'y a plus rien à perdre. | Toujours confirmer. |
| Vider aussi les champs de réponse | Une seule règle à retenir ; les exercices sont courts. | Garder les réponses déjà saisies. |
| Refermer les indices au rechargement, pas avec « Recommencer » | Rien de l'essai n'est enregistré ; les rouvrir ne coûte rien. | Retenir sur l'appareil les indices ouverts. |
| Prévenir par une phrase, sans fenêtre au moment de partir | L'élève le sait avant de commencer et n'est pas interrompu. | Un avertissement du navigateur à chaque départ. |
| Garder le travail si la remise au départ échoue | Un défaut du site ne doit rien coûter à l'élève. | Recharger la page d'office. |
| Bouton « Recommencer » dans le bilan | L'action est là où elle est conseillée. | Seulement le bouton habituel. |

**À essayer :** l'effet du bouton Retour dépend du navigateur et de l'installation sur le
téléphone. Si la règle n'est pas réalisable partout, la limite sera à accepter et à écrire.

**Revue spécialisée.** `ela-terminal-simule` a relevé l'oubli du quiz voisin ;
`ela-exercices`, le sort des indices ; `ela-accessibilite`, l'isolement de la confirmation
et le bouton Retour ; `ela-exigences`, la limite entre choix fixés et ouverts. Ces avis ne
valent pas validation humaine.

**Passation à l'architecture, faite (DEC-061) :** les limites d'une ligne, d'une sortie
et du nombre de fichiers sont dans le [contrat du terminal](../06_LABS/terminal-simule.md).

**Suite :** les cinq fonctions de `LAB-001` sont rédigées et
acceptées (DEC-013, DEC-014 et DEC-016). Domaine suivant :
`USER-001-F01`, tableau de bord et reprise.
