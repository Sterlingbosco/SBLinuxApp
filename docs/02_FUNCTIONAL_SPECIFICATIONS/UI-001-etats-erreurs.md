# UI-001-F03 — Comprendre un état vide, une attente ou un échec

**Règles acceptées, non développées · MVP · Must.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §§5 et 10.8](../Cahier_de_charge.md) ·
[Décisions](../00_PROJECT_AUDIT.md) · [Navigation](UI-001-navigation.md) ·
[Composants et focus](UI-001-composants-focus.md).

**UI-001-US03.** En tant qu'apprenant qui rencontre une page vide ou une action qui échoue,
je veux comprendre ce qui manque, ce qui reste utilisable et quelle action essayer,
sans prendre un problème technique pour un échec de ma formation.

**Objectif pédagogique.** Distinguer absence de contenu, erreur de saisie, réponse fausse
et impossibilité technique ; continuer à apprendre sans effacement présenté comme réparation.

**Entrée.** Ouverture d'une page, lecture de données, saisie ou action de cours, import,
préparation hors connexion ou retour sur un onglet. Catalogue, fichiers publics et stockage
personnel peuvent être disponibles indépendamment.
**Données.** Opération et contenu concernés, résultat réellement constaté, version attendue,
requête validée, état d'essai et focus courant. Un indicateur réseau seul ne suffit pas.

**Périmètre.** Présentation des états, attente, réessais et coexistence des messages.
Les textes et actions métier déjà fixés restent ceux des documents cités. La navigation,
les composants, le hors-ligne et la mise à jour suivent DEC-032 à DEC-035.
Aucun code, service de diagnostic, nouveau stockage ou outil technique n'est choisi.

## Exemple : réussir sans pouvoir enregistrer tout de suite

1. L'élève réussit un quiz. Le score et les explications restent affichés.
2. L'écriture est refusée : « Non enregistré sur cet appareil ». La réussite pédagogique
   ne devient pas pour autant un acquis enregistré ou des points déjà gagnés.
3. La préparation hors connexion échoue aussi. Son message reste près de la disponibilité
   du cours : il ne remplace ni le score ni l'état d'enregistrement de la progression.
4. L'élève choisit le réessai d'enregistrement, pas celui du cache. Après confirmation
   de l'écriture, l'acquis est ajouté une fois, avec l'identifiant de tentative initial.
5. Un nouvel échec garde le travail dans cette page et le réessai prévu par USER-001.
   Recharger ou quitter ferait perdre le résultat non enregistré : pas de faux bouton « réparer ».

## Choisir l'état à partir des faits

Ces familles aident à présenter les données ; elles n'imposent pas un nouvel automate
ou un catalogue de codes d'erreur à tous les domaines.

| Fait constaté | Présentation attendue |
| --- | --- |
| Lecture encore en cours | Attente nommant l'action ; jamais « Aucun résultat », première visite ou total à zéro en guise de chargement. |
| Lecture réussie, ensemble réellement vide | État vide du domaine et suite possible : aucun parcours publié, première visite ou recherche sans résultat ne sont pas le même cas. |
| Saisie absente ou invalide | Champ et raison identifiés, valeur conservée selon le domaine ; aucun résultat d'évaluation inventé. |
| Réponse valide mais fausse, commande refusée ou critère non atteint | Retour pédagogique ou message du terminal, pas une panne générale du site. |
| Chargement ou écriture effectivement refusés | Message de l'opération et réessai s'il est prévu, sans masquer ce qui reste utilisable. |
| Contenu inconnu, retiré ou absent du cache | Distinctions de CORE-001-F01 et EDU-003 ; ne pas déduire une suppression d'une simple indisponibilité. |
| Format de progression plus récent | Message de version et protections USER-001, jamais traitement comme données illisibles à effacer. |

**Pas de diagnostic supposé.** Une lecture impossible ne prouve ni une suppression ni un
manque de place. Un cache perdu ne prouve pas une perte de progression ; l'inverse non plus.
Un ancien indicateur « disponible » ne prouve pas que les fichiers sont encore présents.
La mention d'une cause précise exige qu'elle soit connue.

**Pas de résultat ancien sous un nouveau titre.** La recherche répond à une requête validée,
pas aux mots que l'élève est seulement en train de saisir. Une réponse tardive d'une
ancienne demande ne remplace pas celle d'une demande plus récente validée. Conserver ou
effacer les résultats existants suit EDU-003 : une recherche vide validée les retire.

## Attendre sans confondre lenteur et échec

**Seuil d'information proposé : une seconde.** Si l'action n'est pas terminée, afficher
et annoncer une fois son état d'attente, sauf indication immédiate déjà requise par le domaine.
Ne pas retarder le résultat pour montrer une animation ; ne pas annoncer après coup une
attente déjà terminée. Réutiliser les textes existants, par exemple « Lecture du fichier »,
« Préparation de la recherche… » ou « Chargement des ressources… ».

L'attente ne déplace pas le focus et ne bloque pas les parties indépendantes encore
utilisables. Ne pas réafficher d'anciens champs ou déplacer l'essai quand une action termine.
Pas de pourcentage, de durée restante ou de compteur de tentatives inventé.
Un texte suffit : les animations réduites ne suppriment pas l'information.

### Lecture publique longue : relancer volontairement

**Après 30 secondes**, pour une lecture pure de page, catalogue, index,
glossaire ou fiches toujours sans résultat, ajouter :
« Le chargement prend plus de temps que prévu. Vous pouvez attendre ou relancer. »
L'action « Relancer le chargement » remplace cette lecture pour l'affichage, à la même
destination et dans la version attendue. L'ancienne réponse ne peut plus écraser la nouvelle.
Ne pas relancer à chaque seconde ou au simple retour du réseau.

La lecture peut encore aboutir si l'élève continue d'attendre. Le délai ne la transforme
pas en échec confirmé : il évite une attente sans recours, pas une connexion lente.
L'information de lenteur est annoncée une seule fois ; son action est présentée sans
ouvrir une fenêtre ni prendre le focus. Après activation, la commande reste en place et garde le
focus jusqu'au résultat ; l'attente est annoncée une fois. Si la lecture finit alors que cette
commande a le focus, suivre le focus prévu par le domaine, sinon par CORE-001-F01.
Les seuils sont des choix d'interface à mesurer, pas une garantie de temps d'exécution du navigateur.

**Exclusions importantes.** Cette relance ne concerne ni lecture/conversion de progression,
ni écriture, import, effacement, vérification d'exercice ou préparation de cache.
Leur résultat doit être connu avant de proposer le réessai métier. Un délai ne prouve
pas qu'une écriture a échoué et ne justifie jamais « Votre progression n'a pas changé ».
Une action déjà confirmée ne redevient pas annulable parce qu'on ferme son message.

## Retrouver les règles métier, sans second dictionnaire de messages

| Domaine faisant foi | Distinctions et récupération à conserver |
| --- | --- |
| [Catalogue](EDU-001-catalogue.md), [accueil](USER-001-tableau-de-bord.md) | Catalogue vide après lecture : « Aucun parcours publié ». Sans catalogue hors connexion : message de connexion, pas un plan vide fabriqué. Première visite seulement après lecture de progression réussie et absence réelle d'acquis. |
| [Adresses](CORE-001-adresses.md) | Inconnue en ligne, retrait connu et inconnue d'un ancien catalogue hors ligne ont leurs messages distincts. Le retrait connu prime sur un texte encore gardé. L'adresse reçue n'est pas recopiée dans le message ou le titre d'onglet. |
| [Recherche](EDU-003-recherche.md) | Champ vide, lien inutilisable, aucun résultat et index non préparé restent distincts. Champ utilisable pendant la préparation ; la requête validée part sans nouvel appui quand l'index est prêt. Pas d'échec parce que la progression est illisible. |
| [Glossaire](EDU-003-glossaire.md), [ressources](EDU-001-ressources.md) | Définition indisponible dans une leçon : message sur place, texte de leçon lisible. Sur leurs pages : attente, échec, notion/fiche retirée ou inconnue selon leurs textes. Pas de détection automatique d'une panne de site externe dans la page de cours. |
| [Quiz](EDU-002-quiz.md), [exercice](EDU-002-exercice.md), [terminal](LAB-001-verification.md) | Une réponse fausse ou un chemin bloqué ne sont pas des pannes du vérificateur. Une commande inconnue ne constitue pas une vérification. Les réussites déjà acquises ne sont pas retirées par un échec ultérieur. |
| [Progression locale](USER-001-sauvegarde-locale.md) | Inaccessible, illisible et format plus récent n'offrent pas les mêmes solutions. Contrôler le format avant la structure. L'inconnu du catalogue est conservé, pas supprimé pour « corriger » l'affichage. |
| [Import](USER-001-export-import.md) | Fichier refusé : rien ajouté. Lecture, résumé, aucun ajout nouveau et résultat d'écriture distincts ; résumé dans la page. Refaire les contrôles nécessaires si l'appareil change avant confirmation, sans double confirmation implicite. |
| [Cache](CORE-001-cache.md), [mise à jour](CORE-001-mise-a-jour.md) | Disponibilité publique et acquis personnels séparés. Réessai de préparation sans rechargement de l'essai. Activation refusée ne remet pas l'exercice au départ. Après activation, pas de restauration d'anciens acquis ni retour automatique à l'ancien code. |

Sans réseau, les liens de sortie d'un message d'indisponibilité ne sont proposés que si
leur page est disponible, selon F01. Ne pas désactiver les liens ou réessais sur le seul
indicateur du navigateur ; aucun service externe n'est interrogé pour tester la connexion.
Si le site ne peut pas répondre du tout, le navigateur peut afficher son propre échec :
aucun écran de secours universel n'est promis.

### Cas technique : impossible de vérifier l'exercice

Si le programme ou les données de vérification nécessaires ne sont pas utilisables,
ne pas afficher « Faux », zéro point ou tous les critères « non atteints » à leur place.
Message : « La vérification n'a pas pu être effectuée. Votre travail est
conservé dans cette page. », avec « Réessayer la vérification ». Le message reçoit le focus et est lu une fois.
Réessai réussi : focus sur le bilan, ou sur le premier champ refusé. Nouvel échec : focus sur le
bouton, erreur annoncée une fois.

Ce réessai garde l'état de travail et la version de l'essai ; pas de résultat métier créé
sans évaluation valide. Il n'autorise ni nouveau critère en cours d'essai ni commande exécutée
sur l'hôte. Les parties lisibles restent utilisables. Si l'ouverture complète doit être
recommencée, le rechargement suit l'avertissement de perte du travail, pas ce réessai ciblé.
Un échec de « Recommencer » garde au contraire le message et le travail définis par LAB-001-F05.

### Scripts absents ou en échec

À la place du quiz, de l'exercice ou du terminal, une phrase est écrite dans la page : « Cette activité a
besoin de JavaScript. Si elle ne s'affiche pas, rechargez la page. Le cours reste lisible. » Elle reste vraie
pendant un chargement lent comme après un échec : elle remplace ici le message d'attente d'une seconde.

Le titre de l'activité et le rappel avant de quitter sont dans la page dès le départ et ne sont jamais
remplacés. Quand l'activité est prête, elle prend la place de la phrase, sans annonce. Le focus et le passage
lu ne bougent pas. Aucun champ inutilisable n'est montré (DEC-059).

**Hors des activités.** Sans script, les liens de « Menu » sont visibles et un mot du glossaire reste un
simple mot. « Affichage », la recherche et la progression de l'accueil n'apparaissent pas comme des commandes
sans effet ; la recherche et l'accueil affichent une phrase du même modèle.

## Réessayer sans tout réinitialiser

Le message reste près du contenu ou de l'action qu'il explique, avec son titre et son
action quand elle existe. Pas de notification fugitive comme seul retour ni d'écran
global qui remplace tout le cours pour un problème local.

- Nommer l'opération : « Réessayer d'enregistrer », « Réessayer la préparation », ou nom
  accessible du réessai de chargement concerné. Deux boutons visibles « Réessayer » restent
  distinguables avec leur contexte et leur nom accessible.
- Réessayer ne signifie pas recharger la page, remettre un exercice au départ, vider les
  stockages ou désinstaller. Une navigation ou un rechargement explicitement proposé garde
  les avertissements déjà prévus.
- Ne pas réinitialiser les saisies correctes après une erreur voisine. Ne pas modifier une
  ancienne tentative à la réception du résultat d'une nouvelle action.
- Pendant un réessai métier, empêcher les doubles activations selon F02. L'exception de
  relance ci-dessus ne remplace qu'une lecture publique ; elle ne répète pas une mutation.
- Échec persistant : garder la raison et les sorties prévues, pas une succession automatique
  de fenêtres, d'essais ou de rechargements. Le retour du réseau ne remplace pas la page en cours.

**Plusieurs problèmes à la fois.** Score, enregistrement, cache et aide peuvent avoir chacun
un état. Un nouvel échec ne masque pas arbitrairement le précédent. Regrouper les retours
d'une même action selon le domaine : score ou bilan avec « Non enregistré » et avertissement
de format lus ensemble une fois. Un problème indépendant reste dans sa propre zone.
Les parties dépendantes d'une même donnée absente l'expliquent ; ne pas les annoncer utilisables
si leur donnée indispensable manque.

**Actions sur les données.** Ne pas ajouter un bouton générique « Réparer » ou « Effacer ».
Seuls les cas USER-001 le permettent, avec leurs avertissements et confirmations.
Un format plus récent ne propose jamais de suppression. Exporter ne prouve pas que le fichier
a été gardé ; un échec d'installation ou de cache ne justifie pas de supprimer la progression.

## Focus, annonces et petit écran

Les destinations de [UI-001-F02](UI-001-composants-focus.md) et de chaque domaine restent
prioritaires. Un message contextuel ne prend pas automatiquement le focus parce qu'il est nouveau.

| Transition | Règle |
| --- | --- |
| Attente ou information sans changement de contexte | Annonce une fois, sans vol de focus ni alerte répétée. |
| Refus de saisie après validation | Premier champ concerné et raison liée, selon EDU-002 ou EDU-003 ; pas un bandeau éloigné. |
| Réessai de page échoué à nouveau | Focus sur sa commande et erreur annoncée une fois, même si son texte est identique. Réussite : titre ou passage demandé selon F01. |
| Réessai local ou fin de lecture d'import | Destination précise du domaine. En particulier, la fin de lecture ne vole pas le focus quitté pendant l'attente. |
| Commande retirée après changement reçu d'un autre onglet | Si elle avait le focus : message ou titre prévu ; sinon, ne pas interrompre la lecture. Aucune réécriture d'acquis effacés. |

L'échec persistant d'enregistrement des **préférences** garde son exception USER-001-F04 :
pas de nouvelle annonce à chaque choix refusé tant qu'aucun enregistrement n'a réussi.
Un même retour n'est pas lu par le focus puis une seconde fois par une alerte globale.
La sélection et le texte d'erreur ne sont pas indiqués par la seule couleur.

À 360 px en « Très grande », messages et boutons passent à la ligne ; le contrôle et la
raison restent lisibles ensemble ou par un défilement accessible. Rien n'est recouvert par
le clavier virtuel ou le menu. Tester aussi 320 CSS px, zoom, lecteur d'écran et animations
réduites, sans supposer qu'un test automatique certifie l'interface.

**Confidentialité.** Afficher du texte utile, pas une pile technique, un chemin privé, le
fichier importé ou l'adresse reçue en guise de diagnostic. Pas d'envoi automatique d'erreurs,
de commandes, de captures ou de progression ; pas de lien public de signalement ajouté par
ce lot. Le signalement d'une ressource reste celui de DEC-029.

## Recette future

`UI-001` → `UI-001-F03` → `UI-001-US03`. Critère WBS : un parcours utilisable à 360 px et
au clavier, y compris après refus ou indisponibilité. **Aucun de ces cas n'est implémenté
ou exécuté sur le produit.** Noter données initiales, format, contexte de stockage, version
de contenu, durée de lecture injectée, action, focus et issue confirmée.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| UI-001-T11 : distinguer les états | TEST-UI-001-32 | Lecture du catalogue/progression encore en cours, puis lecture réussie vide et lecture refusée dans des essais séparés → attente, vide légitime et échec distincts ; aucun faux zéro, première visite ou « Aucun parcours » pendant l'attente ou le refus. |
| UI-001-T12 : attendre et reprendre | TEST-UI-001-33 | Lecture publique retardée dans une page active → à une seconde, attente nommée une fois ; à 30 secondes, message de lenteur annoncé une seule fois et relance sans focus déplacé. Relancer → focus gardé sur la commande jusqu'au résultat. Laisser aboutir ou relancer : pas d'échec inventé ni de vieille réponse écrasant la nouvelle. Lecture finie avant le seuil : pas d'annonce d'attente tardive. |
| UI-001-T12 | TEST-UI-001-34 | Enregistrement, conversion, import et effacement retardés → dépasser 30 secondes → aucun réessai de mutation offert au seul motif du délai, aucune fausse réussite ou garantie « rien n'a changé ». Résultat confirmé ensuite : appliquer le domaine une seule fois. Fermer un message n'annule pas une action déjà confirmée. |
| UI-001-T13 : garder le sens pédagogique | TEST-UI-001-35 | Saisie `abc`, nombre valide faux, puis vérification techniquement impossible dans trois essais → refus au champ, résultat noté, puis message technique sans évaluation inventée. Réessai de vérification : travail et version gardés, pas de résultat avant évaluation valide. Focus : sur le message, puis sur le bilan ou le premier champ refusé ; nouvel échec → sur le bouton. |
| UI-001-T11 | TEST-UI-001-36 | Index en préparation, requête A validée, B seulement tapée → préparer puis répondre à A sans l'appeler B. Refaire avec B validée avant la réponse A → résultat B seulement, pas de réponse A tardive à sa place ; champ vide validé retire les résultats selon EDU-003. |
| UI-001-T11 | TEST-UI-001-37 | En ligne, contenu inexistant puis retiré ; hors ligne, retrait connu puis adresse inconnue d'un ancien catalogue → messages F01 distincts ; pas de « n'existe pas » déduit du seul cache, retrait connu expliqué même si l'ancien texte est gardé. Sorties du message seulement vers pages disponibles. |
| UI-001-T13 | TEST-UI-001-38 | Progression absente, inaccessible, illisible puis format plus récent de structure inconnue dans quatre essais → première visite seulement pour l'absence confirmée ; solutions USER-001 distinctes, aucun faux zéro ni effacement proposé au format plus récent. Acquis inconnus du catalogue gardés sans lien arbitraire. |
| UI-001-T13 | TEST-UI-001-39 | Quiz réussi ; écriture puis préparation du cache refusées → score et explications lisibles, « Non enregistré » séparé de l'échec du cache, aucune récompense inventée. Deux réessais nommés et ciblés ; aucun ne recharge l'exercice. Indicateur réseau trompeur : ne désactiver ni lien ni réessai sur cette seule base. |
| UI-001-T14 : rendre les retours accessibles | TEST-UI-001-40 | Réessai de page échoue deux fois puis réussit → chaque refus demandé annoncé une fois au bouton, réussite au titre/passage. Réessai d'enregistrement : focus prévu par USER-001. Préférences refusées à répétition : pas d'annonces répétées contrairement au réessai explicite de page. |
| UI-001-T13 | TEST-UI-001-41 | Import illisible, import sans nouvel acquis puis ajout refusé → messages USER-001 sans écriture partielle ni faux succès ; résumé dans la page. Focus quitté pendant lecture longue : annonce sans déplacement ; nouveau résumé après effacement : pas confirmé par le second appui initial. |
| UI-001-T13 | TEST-UI-001-42 | Commande inconnue, chemin bloqué, panne technique du vérificateur puis échec de remise au départ → réponses LAB-001 et techniques distinctes ; travail conservé selon le cas, pas de critère non atteint inventé ni de réparation par commandes hôte. Le réessai ne substitue pas une autre version du vérificateur. |
| UI-001-T14 | TEST-UI-001-43 | Réussite non enregistrée, focus sur Réessayer puis, autre essai, sur un champ voisin → effacement depuis un autre onglet → commande retirée et message ; focus déplacé seulement dans le premier cas, aucune résurrection de l'ancienne réussite. |
| UI-001-T15 : vérifier les cas limites | TEST-UI-001-44 | Deux erreurs locales et attente longue, clavier/lecteur d'écran, 360 px « Très grande » puis 320 CSS px → commandes distinguables, messages persistants et ordre cohérent, pas de focus masqué ni alerte doublée. Texte reçu ressemblant à une balise, URL ou chemin privé → aucun balisage actif ni diagnostic brut exposé, aucune requête de signalement automatique. |
| UI-001-T15 | TEST-UI-001-45 | Navigateur et application à stockages distincts, chacun avec ses acquis enregistrés → échec de cache puis de nouvelle ouverture → aucun acquis supposé transféré ou effacé pour réparer. Sans fichiers permettant au site de répondre, erreur du navigateur ; si F04 retenu, secours et réessai selon sa version active, sans ancien code réactivé automatiquement. |
| UI-001-T15 | TEST-UI-001-66 | Scripts désactivés, puis script du quiz bloqué, puis script retardé de 5 secondes → ouvrir une leçon avec quiz et terminal, y compris par « Aller au quiz » → cours lisible, titre de chaque activité présent, phrase à la place de l'activité, aucune commande sans effet, liens de « Menu » atteignables. Script retardé : focus sur le titre du quiz, inchangé quand l'activité arrive ; passage lu non déplacé ; aucune annonce ni mot d'échec. Scripts rétablis, recharger → phrase absente, activités utilisables. |

## Décisions

**Déjà fixé :** textes et limites EDU-002/LAB-001, protections et messages USER-001
(DEC-010 à DEC-020), recherche/glossaire/ressources (DEC-027 à DEC-029), adresses et
installation (DEC-030, DEC-031). Hors-ligne, mise à jour, navigation et
composants (DEC-032 à DEC-035). Les règles ci-dessus ne remplacent pas ces décisions.

**Accepté ensuite (DEC-036) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Retours contextuels et persistants, problèmes indépendants visibles ensemble | Comprendre ce qui a échoué sans perdre le score ou un autre avertissement. | Bandeau unique remplaçant le précédent ou notification fugitive. |
| Information d'attente après une seconde, sauf texte immédiat du domaine | Éviter silence prolongé et annonce après une action déjà finie. | Message immédiat pour toute action, même instantanée. |
| Relance volontaire après 30 secondes pour les seules lectures publiques pures | Donner une issue sans interrompre arbitrairement une connexion lente ou répéter une écriture. | Délai d'échec automatique, ou attendre sans action de relance. |
| Échec technique de vérification séparé d'une réponse fausse, réessai ciblé | Ne pas pénaliser l'élève pour une évaluation impossible. | Résultat à zéro ou remise au départ de l'exercice. |

## Revue et passation

Quatre relectures en lecture seule ont croisé les mandats `ela-ux-navigation` /
`ela-exigences`, `ela-accessibilite` / `ela-recette`, `ela-progression-locale` /
`ela-securite-plateforme`, ainsi que `ela-recherche`, `ela-pwa` et `ela-exercices`.
Aucun point bloquant n'a été relevé. Elles ont fait préciser l'annonce unique du message
de lenteur à 30 secondes, distincte de l'attente initiale et sans déplacement de focus.
Le mainteneur a ensuite accepté les choix ci-dessus (DEC-036). Ni cet accord ni les cas de recette
ne valent tests d'une interface.

**Relecture de cohérence du 27 décembre 2026,** avant publication : `ela-exigences` et `ela-accessibilite`.
Corrigé : focus fixé
après une relance et après un échec de vérification.

- **`EDU-002` / `LAB-001` :** vérifier le nouveau cas technique sans résultat ni remise
  au départ ; conserver messages de critères, commandes et erreurs pédagogiques.
- **`USER-001` :** résultat d'écriture confirmé avant annonce ; ne pas utiliser un délai
  visuel comme échec, annulation ou autorisation de réessai de mutation.
- **`UI-001-F04` :** alternatives et mouvements des attentes, erreurs et états vides ;
  aucun dessin ou mouvement ne devient la seule explication.
- **Réalisation (DEC-059) :** mesurer les seuils et vérifier abandon d'une lecture
  pour l'affichage, résultats tardifs et focus ; pas de service de suivi ou moteur de relance ajouté.
- **CORE-F03/F04 :** garder les préparations/activations distinctes de la progression ;
  ne pas transformer cette relance en modification du cycle de cache.

**Suite :** `UI-001-F04`, illustrations et mouvement réduit.

## Sources de conception

Documentation consultée le 27 décembre 2026 ; pas de preuve d'accessibilité ou de temps mesuré.

- [WAI, messages d'état](https://www.w3.org/WAI/WCAG22/Understanding/status-messages) :
  signaler les changements sans déplacement de focus inutile ; pas d'alerte globale systématique.
- [WAI, identification d'une erreur de saisie](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html) :
  nommer le champ et décrire le refus par du texte.
- [MDN, indicateur de connexion](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/onLine) :
  information peu fiable, insuffisante pour désactiver une fonction ou diagnostiquer une panne.
