# USER-001-F04 — Régler l'affichage

**Règles acceptées, non développées · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§10.5 et 10.8](../Cahier_de_charge.md) ·
[Sauvegarde sur l'appareil](USER-001-sauvegarde-locale.md) ·
[Export et import](USER-001-export-import.md).

**USER-001-US04.** En tant qu'apprenant qui lit sur un petit écran ou que les animations
gênent, je veux agrandir le texte et réduire les mouvements une fois pour toutes, sans perdre
l'exercice en cours.

**Périmètre.** Deux réglages, demandés par le cahier : taille du texte et animations. Ce lot
fixe leur comportement ; leur apparence et la composition de l'en-tête relèvent de `UI-001`.
Le MVP est en français seulement. Il a aussi un seul thème : il n'y a donc rien à choisir
pour eux.

## Exemple : agrandir le texte en plein exercice

L'élève a tapé trois commandes dans le terminal, sur son téléphone. Il ouvre « Affichage »,
choisit « Grande » et referme. Le texte, le code et le terminal sont plus grands ; ses trois
commandes sont toujours là et la page est restée au même endroit. Le lendemain, le site
s'ouvre directement avec ce réglage.

## Les réglages

| Réglage | Choix | Au départ |
| --- | --- | --- |
| Taille du texte | « Normale », « Grande » (une fois et quart), « Très grande » (une fois et demie) | « Normale » |
| Animations | « Comme sur l'appareil », « Toujours réduites » | « Comme sur l'appareil » |

**Taille du texte.** Elle s'applique à tout le texte : leçons, code, terminal, boutons et
textes des schémas. Elle s'ajoute au réglage du navigateur et au zoom, sans les bloquer.

**Animations.** Si l'appareil demande de réduire les animations, elles le sont toujours ; le
panneau l'explique : « Votre appareil demande déjà de réduire les animations. » « Réduites »
veut dire : aucun mouvement automatique ni décoratif, ni défilement progressif, ni transition.

- Une animation qui explique devient une suite d'images fixes
  avec « Étape précédente » et « Étape suivante ». Chaque étape a son texte, lu quand on en
  change : aucune information n'est perdue.
- « Toujours réduites » vaut comme une demande de l'appareil partout où une autre
  spécification en parle, y compris l'annonce d'une réussite (EDU-002-F05).

## Règles

- **Accessible partout.** « Affichage » s'ouvre depuis toutes les pages, dans la page
  elle-même, sauf pendant une confirmation (`F02`). L'ouvrir, changer un réglage ou le fermer
  ne recharge rien : réponses et commandes sont conservées.
- **Même passage.** Changer la taille garde à l'écran le passage qui y était. Ouvrir puis
  fermer le panneau ramène à ce passage.
- **Effet immédiat.** Pas de bouton « Enregistrer ».
- **Retenu sur l'appareil.** Au retour, le réglage est appliqué avant que le texte s'affiche,
  sans saut visible.
- **À part de la progression.** Un réglage illisible ou refusé n'empêche jamais de lire les
  acquis. Inversement, une progression illisible ou d'un format plus récent n'empêche ni
  d'appliquer ni d'enregistrer un réglage. Effacer sa progression ne change pas les réglages,
  et l'export ne les contient pas.
- **Revenir au départ.** « Rétablir les réglages d'origine » remet les deux valeurs de départ,
  sans confirmation.

| Situation | Comportement attendu |
| --- | --- |
| Écriture refusée | « Réglage appliqué, mais non enregistré sur cet appareil. » Il s'applique dans cet onglet, même en changeant de leçon, jusqu'au rechargement, à la fermeture ou à un choix plus récent enregistré dans un autre onglet. |
| Stockage inaccessible | Valeurs de départ, sans message propre aux réglages. Un choix suit la règle « Écriture refusée ». |
| Valeur enregistrée inconnue ou illisible | Valeur de départ pour ce seul réglage, sans message. Elle n'est remplacée qu'au prochain choix. Un onglet déjà ouvert garde son réglage actuel. |
| Deux onglets | Pour chaque réglage, le dernier choix **enregistré** l'emporte. L'autre onglet le prend quand on y revient, sans annonce, sans déplacer le focus ni la lecture. Un choix non enregistré reste appliqué dans son onglet tant qu'aucun choix plus récent n'a été enregistré. |
| Réduction demandée par l'appareil pendant une animation | Elle s'arrête sur l'étape affichée, qui devient une image fixe. |
| Hors connexion | Les réglages fonctionnent et s'enregistrent comme en ligne. |

### Clavier, lecteur d'écran et petit écran

- **Panneau.** « Affichage » est un bouton de l'en-tête, dont l'état ouvert ou fermé est lu. Le
  panneau le suit dans l'ordre de lecture. On le ferme en réactivant le bouton, ou par Échap
  quand le focus est sur ce bouton ou dans le panneau ; le focus revient au bouton. Tab en
  sort normalement, dans les deux sens.
- **Choix.** Chaque réglage est un groupe nommé, utilisable aux flèches. Le choix actif n'est
  pas signalé par la seule couleur. Un choix modifié est lu par le groupe, sans autre annonce.
- **Échec d'enregistrement.** Le message reste visible dans le panneau. Il est annoncé une
  fois, puis de nouveau seulement après un enregistrement réussi suivi d'un nouvel échec.
- **Rétablir.** « Réglages d'origine rétablis » est annoncé une fois ; en cas de refus, un seul
  message : « Réglages d'origine rétablis, mais non enregistrés sur cet appareil. » Ce message
  remplace celui d'un échec précédent et il est annoncé à chaque appui sur « Rétablir ». Le
  focus reste sur le bouton.
- **Débordements.** En « Très grande » à 360 px, la page ne défile pas de côté et aucun texte
  n'est coupé ni recouvert. Les longues lignes de code, les sorties du terminal, les tableaux
  et les schémas trop larges défilent dans leur propre cadre, au doigt comme au clavier. Un
  schéma s'agrandit en entier ou se réorganise, et son équivalent écrit suit la taille choisie.

## Recette future

`USER-001` → `USER-001-F04` → `USER-001-US04`. Aucun de ces cas n'est encore développé ni
exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| USER-001-T14 : régler sans perdre son travail | TEST-USER-001-45 | Au milieu d'une leçon, trois commandes dans le terminal, deux réponses au quiz non envoyées → choisir « Grande », fermer → texte agrandi partout ; commandes, réponses et passage affiché conservés. |
| USER-001-T14 | TEST-USER-001-46 | « Très grande », 360 px → parcourir accueil, leçon avec code, tableau et schéma, quiz, terminal, panneau ouvert et confirmation d'effacement → tout est lisible et utilisable, page non élargie, cadres défilables au clavier, textes des schémas agrandis. |
| USER-001-T14 | TEST-USER-001-52 | « Normale », fenêtre de 1 280 px → zoom à 200 %, puis à 400 % → aucun contenu ni action perdu, page sans défilement horizontal. Texte agrandi dans le navigateur, puis « Grande » → les deux effets s'ajoutent. Téléphone → agrandir à deux doigts reste possible. |
| USER-001-T14 | TEST-USER-001-47 | Appareil sans demande, « Toujours réduites » → animation d'essai → images fixes, « Étape suivante », mêmes informations ; réussir un quiz → message affiché, aucune animation. « Comme sur l'appareil », animation d'essai à l'étape 3, puis réduction activée sur l'appareil → image fixe de l'étape 3, sans recharger. Réduction déjà demandée à l'ouverture → aucune animation, même au premier affichage. |
| USER-001-T15 : retenir les réglages | TEST-USER-001-48 | « Grande » et « Toujours réduites », leçon en cache → fermer, rouvrir, réseau coupé → appliqués dès le premier affichage. Effacer la progression → réglages inchangés. « Rétablir », fermer, rouvrir → valeurs de départ. |
| USER-001-T15 | TEST-USER-001-49 | Taille enregistrée invalide, animations enregistrées sur « Toujours réduites », acquis présents → ouvrir → taille normale, animations réduites, acquis affichés, aucun message. Progression illisible, « Grande » enregistrée → texte agrandi ; changer la taille → enregistrée, données de progression identiques. |
| USER-001-T15 | TEST-USER-001-53 | « Très grande » enregistrée, puis écriture refusée → choisir « Grande » → réglage appliqué, message annoncé une fois. Changer de leçon, quitter l'onglet, y revenir → toujours appliqué. Choisir « Normale », encore refusé → message visible, pas de nouvelle annonce. « Rétablir », refusé → un seul message, « Réglages d'origine rétablis, mais non enregistrés sur cet appareil. », lu une fois, focus sur le bouton. Ouvrir une leçon dans un nouvel onglet → « Très grande », le réglage enregistré. Recharger → « Très grande ». Écriture rétablie, choisir, puis refusée de nouveau, choisir → échec annoncé de nouveau. Autre essai, stockage inaccessible → ouvrir → valeurs de départ, sans message sur les réglages ; choisir « Grande » → appliquée, message d'échec. |
| USER-001-T15 | TEST-USER-001-50 | Deux onglets, exercice en cours dans le second → changer la taille dans le premier et les animations dans le second, revenir à chacun → les deux réglages sont pris ; travail, focus et passage affiché conservés, aucune annonce. |
| USER-001-T16 : régler sans la vue ni la souris | TEST-USER-001-51 | Clavier et lecteur d'écran → ouvrir « Affichage » → état ouvert lu, focus sur le bouton ; Tab → nom du groupe et choix actif lus ; flèche → nouveau choix lu une fois, focus visible, choix reconnaissable sans la couleur ; « Rétablir » → message lu une fois, focus inchangé ; Tab et Maj+Tab → sortie possible ; Échap depuis le panneau → fermé, focus sur le bouton. Au toucher avec lecteur d'écran → ouvrir, choisir, refermer par le bouton. |

## Décisions et hypothèses

**Déjà fixé :** réduction du mouvement au MVP (audit, `UI-001`) ; français seul au MVP (audit,
`I18N-001`) ; réglages gardés après un effacement (DEC-018) et hors de l'export (DEC-019).

**Décidé ensuite (DEC-020) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Deux réglages seulement, un seul thème | Ce sont ceux que demande le cahier (§10.8). | Ajouter un thème sombre dès le MVP : toutes les couleurs et tous les schémas seraient à vérifier deux fois. |
| Trois tailles, jusqu'à une fois et demie | Faciles à comprendre et à tester ; le zoom reste disponible au-delà. | Un curseur, ou aller jusqu'à deux fois. |
| Jamais plus d'animations que ce que demande l'appareil | La demande de l'appareil peut répondre à un besoin de santé. | Permettre de les réactiver sur ce site. |
| « Toujours réduites » coupe aussi l'animation de réussite, **ce qui complète DEC-015** | Un seul réglage suffit à arrêter tous les mouvements. | Garder cette animation. |
| Animation explicative remplacée par des images fixes à étapes | Rien n'est perdu, mais chaque animation demande une seconde version. | Laisser l'élève lancer et arrêter l'animation. |
| « Affichage » dans l'en-tête de toutes les pages | Réglable sans quitter l'exercice. | Une page de réglages. |
| « Rétablir » sans confirmation | Deux gestes suffisent à refaire les réglages. Des animations gênantes peuvent toutefois reprendre aussitôt. | Demander confirmation, ou ne rétablir que la taille. |
| Valeur illisible remplacée sans message | Aucun acquis n'est concerné. | Prévenir l'élève. |
| Autre onglet mis à jour au retour | Même affichage partout. | Attendre le prochain chargement. |
| Pas d'export des réglages (**écart au §10.5**) | Ils dépendent de l'écran et se refont vite. Même choix que `F03` (DEC-019). | Les ajouter au fichier. |

**Revue spécialisée.** Aucun point bloquant. `ela-espace-personnel` a fait corriger le réglage
non enregistré, annulé au retour sur l'onglet, et l'indépendance avec la progression ;
`ela-accessibilite`, le passage affiché, les débordements, les annonces et le test du zoom ;
`ela-exigences`, des propositions présentées comme fixées et les choix non signalés. Ces avis
ne valent pas validation humaine.

**Passation.**

- **`UI-001` :** bouton « Affichage » atteignable sans perdre le passage lu ; si l'en-tête reste
  fixe, ni lui ni le panneau ne cachent l'élément qui a le focus. À la fermeture,
  le bouton qui reçoit le focus et le passage lu sont visibles ensemble ; si l'en-tête ne le
  permet pas, revoir la règle du focus avant de développer. Composants extensibles en
  « Très grande ». Images fixes de chaque animation (`UI-001-F04`, `LAB-002-F01`). Ce réglage
  ne remplace pas une commande de pause sur les animations longues.
- **Architecture (DEC-059) :** les réglages sont dans localStorage, à part de la progression, et lus par un
  petit fichier avant le premier affichage. Un choix non enregistré est gardé dans l'onglet (sessionStorage),
  passe avant l'ancien choix enregistré et s'efface au rechargement, à la fermeture ou quand un choix plus
  récent est enregistré dans un autre onglet. Un nouvel onglet ne le reprend pas, même si le navigateur a
  copié sessionStorage : à prouver, y compris quand un onglet fermé est rouvert. Si tout stockage est refusé,
  le garder
  d'une page à l'autre reste à prouver ; changer cette règle demanderait un accord.

**Sources** (W3C, WCAG 2.2) consultées le 26 décembre 2026 :
[1.4.4, texte à 200 %](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html), que le zoom
du navigateur doit permettre d'atteindre ;
[1.4.10, réorganisation](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) ;
[2.2.2, pause et arrêt](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) ;
[2.4.11, focus non caché](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) ;
[demande de réduction du mouvement, Media Queries 5](https://www.w3.org/TR/mediaqueries-5/#prefers-reduced-motion).

**Suite :** [GAME-001-F01](GAME-001-bareme.md), barème des points.
