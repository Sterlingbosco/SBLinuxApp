# UI-001-F04 — Comprendre les illustrations, avec ou sans mouvement

**Règles acceptées, non développées · MVP · Must.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §§5.3, 5.4 et 10.8](../Cahier_de_charge.md) ·
[Décisions](../00_PROJECT_AUDIT.md) · [Format de leçon](EDU-002-lecon.md) ·
[Préférences acceptées](USER-001-preferences.md).

**UI-001-US04.** En tant qu'apprenant, je veux comprendre un schéma sans dépendre de
sa couleur, de son chargement ou d'une animation, et parcourir ses étapes à mon rythme.

**Objectif pédagogique.** Expliquer le mécanisme représenté, ses relations et ses limites,
pas seulement reconnaître les noms dessinés. Le texte doit permettre le même raisonnement.

**Entrée.** Lecture d'une leçon ou d'un projet, changement d'étape d'une illustration,
modification des préférences ou demande de réduction de l'appareil.
**Données.** Objectif de la figure, éléments et relations, description, légende, étapes
stables si nécessaires, version et provenance ; préférences et position courante dans la page.

**Périmètre.** Contrat éditorial et comportement des illustrations, alternatives et mouvements.
Les images originales restent à produire ou à adapter : ce document n'est pas une maquette
ni une bibliothèque de médias. Aucun format graphique, moteur d'animation ou framework choisi.
Les visualisations boot, DTS et noyau/matériel relèvent de LAB-002-F01/F02/F03 ; leurs
illustrations servent les cours MVP, pas un simulateur de panne ou une compilation réelle.
L'interface, le hors-ligne et la mise à jour suivent DEC-032 à DEC-036.

## Exemple : suivre la mesure sans voir les flèches

Le [témoin « Du capteur à l'écran »](exemples/lecture-temperature.md#chemin-mesure)
sépare déjà matériel, noyau et espace utilisateur. Une version graphique doit conserver
ces frontières et le sens du dessin. Description de référence pour sa transposition :

> Le capteur LM75 mesure la température. Dans le noyau Linux, le pilote lm75 et
> l'interface hwmon rendent la mesure lisible. Dans cet exemple illustratif, l'application
> en espace utilisateur lit 23500 millidegrés Celsius, convertit la valeur et affiche
> 23,5 °C. Le schéma suit la valeur vers l'écran, pas l'ordre de tous les échanges I²C.

La version de référence reste Linux 6.12, citée dans le témoin. Ce n'est ni un relevé sur
une carte ni une commande exécutée. Pas besoin d'animer le bus pour comprendre ces rôles.
Une couleur par zone peut aider, mais « Matériel », « Noyau Linux » et « Espace utilisateur »
restent nommés, et la direction des relations est expliquée. Couleur et trait de chaque zone, style neutre
pour « Avant Linux » et « Device Tree » : [identité visuelle](../03_UX_UI/identite-visuelle.md) (DEC-058).

## Définir ce que chaque image apporte

Privilégier une figure fixe lisible et son texte plutôt qu'un mouvement sans bénéfice
d'apprentissage. Une animation retenue doit apporter une explication, pas rendre l'alternative
textuelle facultative.

| Usage | Contrat |
| --- | --- |
| Image informative simple | Alternative courte qui transmet sa fonction ou son information, pas son nom de fichier. Légende visible si le contexte l'exige. |
| Schéma complexe | Nom court pour l'identifier, légende et description complète visible à proximité : relations, ordre utile, valeurs, unités et limites du modèle. Une liste de composants seule ne suffit pas. |
| Image décorative | Aucune information indispensable ; ignorée par le lecteur d'écran, par exemple alternative vide pour une image native. Pas de nom de fichier lu à sa place. |
| Icône d'une commande | Le contrôle garde son nom et son action selon UI-001-F02. L'icône ne répète pas un libellé déjà fourni ; elle n'est pas la seule explication de l'état. |
| Réussite, attente ou erreur | Le texte métier reste suffisant. Une illustration n'ajoute ni résultat, ni point, ni annonce concurrente au score ou au bilan. |

**Description toujours disponible.** Pas uniquement au survol, dans une image, au clic
sur une loupe ou dans une fenêtre à ouvrir. La lecture sans images et sans animation suffit.
Ne pas recopier toute la description dans l'alternative courte, la légende et une annonce :
l'information complète est lisible, pas répétée trois fois.

La description conserve aussi les informations portées par la disposition : dedans/dehors,
parent/enfant, dépendance ou direction. Ne pas transformer une relation logique en liaison
physique supposée. Un schéma illustratif est nommé comme tel ; une sortie fictive n'est pas
présentée comme une mesure ou une simulation effectivement exécutée.

Les indices et corrigés gardent leur périmètre : ne pas exposer leur contenu caché dans
l'alternative d'une figure montrée avant leur ouverture. Une explication de cours reste,
elle, disponible avant le quiz, comme dans la leçon témoin.

## Réduire le mouvement selon DEC-020

La réduction effective s'applique si **l'appareil la demande ou si le site est réglé sur
« Toujours réduites »**. « Comme sur l'appareil » ne permet jamais de passer outre une
demande de l'appareil. Pas de troisième réglage pour forcer l'animation.

| Appareil | Réglage du site | Résultat |
| --- | --- | --- |
| Réduction demandée | Comme sur l'appareil | Version réduite |
| Réduction demandée | Toujours réduites | Version réduite |
| Pas de réduction demandée | Toujours réduites | Version réduite |
| Pas de réduction demandée | Comme sur l'appareil | Mouvements autorisés, pas obligatoires ; comportement proposé ci-dessous |

En version réduite : aucun mouvement automatique ou décoratif, défilement progressif ou
transition. La coche de réussite est fixe (DEC-058) ;
le message et son résultat restent.
Une attente reste signalée par du texte, pas par un mouvement indispensable.

**Dès le premier affichage.** Appliquer les préférences avant de présenter un mouvement ;
pas de première boucle animée avant de consulter le réglage. Une impossibilité de respecter
la réduction ou la pause conduit à l'équivalent fixe, pas au blocage de la leçon.

**Pendant la lecture.** Une réduction demandée en cours d'animation l'arrête sur l'étape
affichée, devenue fixe. Chaque phase de l'animation retenue doit donc correspondre à une
étape stable décrite. Ne pas revenir arbitrairement à l'étape 1 ni repartir au prochain clic.
Réponses, commandes et passage de leçon ne changent pas.

La règle USER-001 s'applique aux deux onglets : dernier choix enregistré pris au retour,
sans annonce ajoutée ni déplacement du focus ou de la lecture. Un choix non enregistré
reste appliqué dans son onglet tant qu'aucun choix plus récent n'est enregistré ailleurs.
Ne pas retirer une commande focalisée lors du passage au fixe : la garder identifiable,
inactive si nécessaire, avec la raison, plutôt que perdre le focus.

## Parcourir une explication fixe par étapes

Pour une animation explicative remplacée, conserver les commandes acceptées
« Étape précédente » et « Étape suivante ». Elles concernent **cette illustration**,
pas la leçon suivante ou l'étape suivante d'un projet.

- Nommer le groupe et montrer « Étape N sur M », le titre et le texte de l'étape courante.
  Les étapes sont celles du mécanisme, pas des images à la seconde.
- Une activation manuelle change l'image fixe et son texte ; le nouveau titre, le rang et
  le texte utile sont lus une fois. Le focus reste sur la commande, pas au début du cours.
- Première ou dernière étape : aucune boucle ; commande sans effet et indisponibilité
  perceptible, sans expulser le focus ni retirer soudainement le bouton utilisé.
- Tab et Maj+Tab sortent normalement. Pas de touche fléchée capturée globalement, de
  glisser-déposer, de survol ou de geste précis obligatoire.
- Un changement de préférence garde l'étape logique courante. Le rang reste un état de
  lecture de cette page, pas un nouvel acquis, favori, réglage exporté ou identifiant d'URL.

La description complète reste lisible sans manipuler ces commandes, y compris si leur
script ne fonctionne pas. Cela ne promet pas que les quiz ou le terminal fonctionnent sans
script. Aucun carrousel générique ou lecteur multimédia complet n'est requis.

### Si une animation explicative est retenue

**Au lancement du site, aucun schéma n'est animé (DEC-058).** Les règles suivantes attendent une version
ultérieure.

**Lancement volontaire**, une seule lecture, pas de boucle automatique.
« Lire l'animation » et sa représentation fixe restent identifiables. Une animation de plus
de cinq secondes a « Pause » et « Reprendre l'animation », sans dépendre du maintien du focus
ou de la souris. Le départ volontaire ne sert pas à supprimer cette pause.
À la fin, l'état final reste fixe ; relire résulte d'une nouvelle action explicite.

La pause conserve la phase. Passer au réduit conserve son étape fixe et interdit de
relancer du mouvement. Revenir à un réglage qui autorise les animations ne les relance
pas tout seul dans ce lot. Les changements de phase automatiques ne produisent
pas une annonce à chaque image ; le mécanisme complet reste expliqué dans le texte.
Pas de clignotement ni d'effet stroboscopique proposé, même en mode non réduit.

Ces choix vont au-delà du seul cas WCAG 2.2.2 de mouvement automatique de plus de cinq
secondes en parallèle d'un autre contenu. Ils ne remplacent pas DEC-020 par une pause seule.

## Lire sur petit écran et agrandir

Réutiliser [UI-001-F02](UI-001-composants-focus.md) : contrastes, noms, focus visible et
cibles de F02. Les étiquettes nécessaires suivent la taille du texte ; pas de mots
illisibles enfermés dans une petite image. Les relations ne reposent pas sur la couleur seule.

À 360 px en « Très grande », la figure peut se réorganiser si son sens est conservé.
Sinon, elle défile dans un cadre nommé, parcourable au clavier et au toucher, avec la
description complète dans la largeur de lecture. Ne pas réduire toute la figure jusqu'à
rendre ses textes illisibles. La page ne déborde pas horizontalement ; Tab sort du cadre.
Tester aussi 768, 1024 et 1440 px, 320 CSS px, zoom et espacements utilisateur.

Le focus, les commandes et leur état ne sont pas cachés par la barre mobile, le clavier
virtuel ou un dessin superposé. Agrandir le texte ne recommence ni l'illustration ni l'activité.

## Fichier absent, hors connexion et droits

La description et la consigne ne dépendent pas de la réussite du chargement de l'image.
Après un échec constaté, message local :
« L'illustration n'a pas pu être chargée. L'explication reste disponible dans le texte. »,
avec « Réessayer l'illustration ». Ce réessai porte sur ce fichier, pas un rechargement
de page ; il conserve étape et travail. Réussite : focus sur le nom de la figure, lu une fois ;
nouvel échec : focus sur le bouton, erreur annoncée une fois.
Les seuils de UI-001-F03 ne deviennent pas implicitement une nouvelle règle
de relance des images, ni un réessai de préparation du cache.

Les fichiers nécessaires, leurs images fixes et descriptions doivent être livrés par le
site, dans une version cohérente avec le contenu. Une source externe peut être citée mais
n'est pas une image distante, une police ou une page incluse chargée automatiquement.
Ne redistribuer un visuel tiers qu'avec les droits et crédits nécessaires.

Les règles de complétude du [cache](CORE-001-cache.md) restent entières : afficher le texte ne permet pas de déclarer l'unité complète quand une image
nécessaire ou une étape fixe manque. Vérifier tous les fichiers nécessaires avant la promesse
hors connexion, dans le contexte courant ; pas de transfert supposé entre onglet et application.
Une illustration indisponible ne remet jamais la progression à zéro.

Pour chaque figure informative, conserver dans le contenu source :

| Information éditoriale | Vérification attendue |
| --- | --- |
| Rôle et sens | Objectif, légende, description et place dans le cours ; relations et unités exactes. |
| Variantes | Étapes fixes et textes d'une animation retenue ; correspondance avec ses phases, sans information perdue. |
| Provenance | Création originale du projet ou auteur/source/version d'un tiers, licence, attribution et modifications éventuelles. Une citation seule n'accorde pas le droit de copier. |
| Fichiers | Ressources nécessaires et version du contenu qu'elles expliquent ; pas d'assemblage silencieux de figure et description incompatibles. |

Pas de registre de médias distinct imposé. Les créations originales suivent la licence
du projet ; les œuvres de tiers gardent leurs droits. Aucun crédit de personne n'est
retiré, sauf à sa demande ([OSS-001-F01](OSS-001-licence-attribution.md), DEC-042).
Ne pas accepter de scripts ou de chargements distants incorporés à une illustration tierce,
ni afficher un fichier importé par l'apprenant comme média actif.

Les contrôles éditoriaux signalent la figure et la partie manquante avant publication.
Les présences de textes, étapes ou références peuvent être contrôlées automatiquement ;
leur équivalence, justesse Linux, lisibilité et droit de redistribution exigent aussi une
relecture humaine. Une figure indispensable ne peut pas être classée « décorative » pour
contourner cette relecture.

## Recette future

`UI-001` → `UI-001-F04` → `UI-001-US04`. Critère WBS : compréhension et actions au clavier
à 360 px, sans couleur ou geste exclusif. **Aucun de ces cas n'est implémenté ou exécuté sur
le produit.** Le témoin permet une comparaison documentaire, pas une mesure ni une validation
sur carte. Noter figure, version, préférences, mode d'entrée, étape initiale et résultat observé.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| UI-001-T16 : transmettre le sens de la figure | TEST-UI-001-46 | Figure informative, complexe, décorative et icône déjà nommée → lire au lecteur d'écran puis sans images → sens et relations disponibles, décor ignoré, commande nommée une fois, pas de fichier lu ni de description complète répétée dans plusieurs alternatives. |
| UI-001-T16 | TEST-UI-001-47 | Schéma du LM75 → lire la description sans les flèches ni les couleurs → distinguer matériel, pilote/hwmon dans le noyau et application en espace utilisateur ; retrouver 23500 millidegrés et 23,5 °C, référence Linux 6.12 et statut illustratif, sans y voir l'ordre des échanges I²C ou une mesure exécutée. |
| UI-001-T16 | TEST-UI-001-48 | Images puis script d'illustration indisponibles → lire la leçon → mécanisme complet et consigne compréhensibles ; aucune réponse de corrigé caché révélée par une alternative avant son ouverture. Pas de promesse d'évaluation sans script. |
| UI-001-T17 : appliquer les préférences | TEST-UI-001-49 | Animation en phase N avec réponse d'exercice saisie → activer Toujours réduites puis demander la réduction depuis l'appareil dans un autre essai → arrêt sur l'étape N fixe, pas de mouvement résiduel, réponse intacte ; commande focalisée non retirée, pas de retour au début. |
| UI-001-T17 | TEST-UI-001-50 | Quatre combinaisons appareil/site du tableau → ouvrir la leçon → réduction effective selon la règle OU, sans première animation parasite. Réussite et attente en mode réduit : textes conservés, animation de réussite absente, aucun défilement progressif ou transition. |
| UI-001-T17 | TEST-UI-001-51 | Deux onglets : choix enregistré ailleurs, puis choix local non enregistré dans un autre essai → revenir → règles USER-001 respectées, pas d'annonce ou déplacement ajouté. Une progression illisible n'empêche pas d'appliquer la réduction ; effacer les acquis n'efface pas le réglage. |
| UI-001-T18 : parcourir et arrêter | TEST-UI-001-52 | Explication fixe multi-étapes → Précédente/Suivante au clavier et au toucher, y compris aux bornes → rang/titre/texte lus une fois par changement, focus conservé, pas de boucle ni piège Tab, commandes distinguées des étapes de projet. |
| UI-001-T18 | TEST-UI-001-53 | Animation retenue de plus de cinq secondes → attendre sans la lancer, puis Lire/Pause/Reprendre → départ volontaire, pause durable même après déplacement du focus, reprise même phase ; fin fixe sans boucle. Réduire puis réautoriser : pas de relance automatique ni contournement de la réduction. |
| UI-001-T19 : rester lisible | TEST-UI-001-54 | Figure dense à 360/768/1024/1440 px, Très grande puis reflow 320 CSS px/zoom/espacements → textes et relations lisibles, contrastes et noms selon F02, pas de couleur seule ni étiquettes rognées ; cadre large accessible et Tab en sort, page sans débordement. |
| UI-001-T19 | TEST-UI-001-55 | Fichier d'image refusé, exercice saisi → message local et description, Réessayer l'illustration → même travail et étape, pas de rechargement ; succès → focus sur le nom de la figure ; nouvel échec → focus sur le bouton, erreur annoncée une fois. Aucun appel automatique au site externe cité ni diagnostic personnel envoyé. |
| UI-001-T20 : contrôler livraison et droits | TEST-UI-001-56 | Préparation hors connexion (CORE-001-F03) : image nécessaire ou étape fixe manquante → texte lisible mais unité non annoncée complète. Fichiers présents et cohérents → disponibilité selon CORE-001. Refaire dans l'autre contexte de stockage sans supposer un transfert. |
| UI-001-T20 | TEST-UI-001-57 | Figure complexe sans description, phase sans texte, source tierce sans droits établis puis figure indispensable marquée décorative → revue de publication → défaut nommé et traité avant publication ; contrôle de présence distinct d'une validation humaine de l'équivalence, des droits et du contenu Linux. |
| UI-001-T18 | TEST-UI-001-58 | Parcourir, relire et changer de représentation d'une illustration dans une leçon puis un projet → aucun quiz, étape de projet, XP, badge ou Reprendre modifié par ces seules actions ; pas de rang de figure ajouté à l'export de progression. |
| UI-001-T20 | TEST-UI-001-59 | Mise à jour (CORE-001-F04) : figure de version 1 affichée, fichier de version 2 reçu tardivement → pas de mélange avec la description de version 1 ni d'ancien résultat réappliqué après une relance ; limites de l'illustration toujours visibles. Dans tous les cas, aucun flash stroboscopique ni script tiers actif admis à la revue. |

La coche animée est vérifiée par TEST-UI-001-63, dans [UI-001-F02](UI-001-composants-focus.md).

## Décisions

**Déjà fixé :** équivalent textuel du format de leçon, périmètres MVP/évolutions de la WBS ;
animation de réussite facultative (DEC-015), préférences et étapes fixes avec commandes
(DEC-020), ressources et crédits (DEC-029), chemins et contextes d'installation (DEC-030/031).
Hors-ligne, mise à jour et interface (DEC-032 à DEC-036), sans code démarré.

**Accepté ensuite (DEC-037) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Figures fixes d'abord, animation seulement si elle apporte une explication | Compréhensible avec peu de moyens, sans moteur de simulation caché dans le MVP. | Animer chaque figure avant de produire l'équivalent fixe. |
| Description complète visible près du schéma | Même compréhension sans image, lecteur d'écran ou script d'illustration. | Description uniquement sur demande ou dans une infobulle. |
| Animation explicative lancée volontairement, sans boucle ; pause des longues | Contrôler le rythme sans remplacer la version réduite par une pause seule. | Lecture automatique et répétée. |
| Réessai d'illustration local et fichiers cohérents avec leurs textes | Garder travail et sens du cours sans rechargement ni faux état hors connexion. | Recharger la leçon ou remplacer le texte par une erreur globale. |

## Revue et passation

Quatre relectures en lecture seule ont croisé les mandats `ela-systeme-visuel` /
`ela-accessibilite`, `ela-pedagogie` / `ela-pilotes` / `ela-labs-visuels`,
`ela-espace-personnel` / `ela-progression-locale` / `ela-securite-plateforme`, ainsi que
`ela-pwa`, `ela-exigences`, `ela-recette` et `ela-gouvernance`. Aucun point bloquant relevé.
Elles ont fait préciser le conditionnel du cas de changement de version : il ne valide pas
les cycles CORE-F03/F04. Une future transposition graphique d'un quiz devra conserver
l'ordre de ses propositions ; aucune figure de quiz n'est ajoutée ici.
Le mainteneur a ensuite accepté les choix ci-dessus (DEC-037). Cet accord ne vaut pas vérification
d'une interface ou des futurs visuels.

**Relecture de cohérence du 27 décembre 2026,** avant publication : `ela-exigences` et `ela-accessibilite`.
Corrigé : focus fixé
après le réessai d'une image.

- **`LAB-002-F01` :** décliner le contrat sur la séquence de démarrage illustrée, avec ses
  phases et limites ; pas de simulateur de panne ou d'exécution réelle imposé.
- **`LAB-002-F02/F03` :** arbre DTS et lien matériel/noyau ; vérifier parenté, sens des
  relations et correspondance des descriptions, sans prétendre à `dtc` ou une mesure sur carte.
- **`EDU-002` / `PROJ-001` :** fournir les figures utiles du contenu, conserver indices et
  corrections dans leurs sections. La navigation d'une figure n'est jamais une évaluation.
- **`UI-001` / `USER-001` :** changements immédiats et inter-onglets sans perte de position
  ou de focus ; contrôle inactif mais identifiable si la réduction rend son action impossible.
- **CORE / OPS :** inclure les variantes nécessaires dans l'unité et les contrôles de
  publication ; vérifier provenance et absence de ressource active tierce.
- **Réalisation (DEC-059) :** SVG et CSS, sans bibliothèque ; choisir la réalisation la plus simple capable de
  ces comportements, pas
  un moteur d'animation à partir de ce seul contrat.

**Suite :** `LAB-002-F01`, séquence de
démarrage illustrée du MVP. Les simulateurs enrichis restent hors de cette première déclinaison.

## Sources de conception

Documentation consultée le 27 décembre 2026 ; aucune recette de navigateur ou carte exécutée.

- [WAI, images complexes](https://www.w3.org/WAI/tutorials/images/complex/) et
  [images décoratives](https://www.w3.org/WAI/tutorials/images/decorative/) :
  courte identification, équivalent complet et absence de bruit décoratif.
- [WAI, pause/arrêt](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) :
  distinguer commande de pause et préférence de réduction.
- [WAI, flashes](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold) :
  risque de flashes distinct du simple mouvement ; ne pas présenter l'absence proposée
  d'effets stroboscopiques comme une certification WCAG.
