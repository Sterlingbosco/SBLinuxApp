# UI-001-F02 — Utiliser les commandes et retrouver le focus

**Règles acceptées, non développées · MVP · Must.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §§5.2, 5.3 et 10.8](../Cahier_de_charge.md) ·
[Décisions](../00_PROJECT_AUDIT.md) · [Navigation](UI-001-navigation.md).

**UI-001-US02.** En tant qu'apprenant au clavier, au toucher ou avec un lecteur d'écran,
je veux reconnaître ce que fait chaque commande et retrouver ma place après une action,
sans perdre ma réponse ni déclencher une opération involontaire.

**Objectif pédagogique.** Comprendre un refus de saisie, une réponse fausse et une réussite
sans les confondre ; utiliser les aides sans transformer l'interface en nouvel exercice.

**Entrée.** Page du site ouverte, avec ou sans progression lisible. Déclencheurs : parcourir
les contrôles, saisir, vérifier, ouvrir une aide ou une confirmation, agrandir le texte.
**Données.** Intitulés et consignes du contenu publié, valeurs courantes de l'essai,
état de l'action, règles de focus du domaine et préférences USER-001.

**Périmètre.** Contrats des contrôles, cartes de modules, panneaux, confirmations et focus.
La navigation suit UI-001-F01 (DEC-034) ; le hors-ligne et la mise à jour, CORE-001-F03/F04
(DEC-032, DEC-033). Pas de bibliothèque de widgets ni de framework choisi,
pas de code applicatif ; couleurs et police sont fixées par l'[identité visuelle](../03_UX_UI/identite-visuelle.md)
(DEC-058). UI-001-F03 précisera les états d'erreur ;
F04 les illustrations. Les critères et effets des opérations métier ne changent pas.

## Exemple : une réponse à corriger, pas une interface à deviner

1. L'élève atteint une question numérique. Son intitulé, l'unité attendue et le message
   éventuel sont liés au champ, pas seulement écrits dans un texte qui disparaît à la saisie.
2. Il saisit `abc` puis envoie : refus de saisie, focus sur le champ et raison annoncée ;
   aucun résultat de quiz n'est produit.
3. Il saisit un nombre lisible mais faux : l'envoi est accepté, le score reçoit le focus,
   avec l'explication. « Faux » n'est pas un refus technique ni une perte d'acquis.
4. Il ouvre « Affichage » et agrandit le texte. Réponses et passage restent en place ;
   les commandes se recomposent au lieu de devenir minuscules.
5. Il recommence le quiz : première question, réponses vides, corrigé masqué, acquis antérieurs gardés.

## Reconnaître les contrôles

Privilégier les contrôles natifs et la sémantique HTML, sans réinventer leurs interactions.
La réutilisation porte sur leur présentation et leurs noms, **pas sur un focus identique
après toutes les actions**. Chaque contrôle doit rester identifiable dans son contexte.

| Élément | Contrat observable |
| --- | --- |
| Lien | Ouvre la destination annoncée ou un passage connu. Conserve les commandes natives du navigateur et les mentions de nouvel onglet. Pas de bloc générique seulement sensible au clic. |
| Bouton | Nomme l'action ; utilisable par Entrée, Espace et toucher. Un clic suffit. « Fermer » précise le panneau concerné dans son nom accessible. |
| Champ | Étiquette visible et nom lié au contrôle ; consigne ou unité disponible pendant la saisie. Une indication temporaire dans le champ ne remplace pas l'étiquette. |
| Choix unique / multiple | Groupe nommé, options et état sélectionné lus ; radios, cases et listes de choix usuelles plutôt que cartes cliquables sans rôle. |
| Valeur numérique pédagogique | Respecte EDU-002 : virgule, point, espaces et préfixe hexadécimal selon le contrat existant. Ne pas imposer un contrôle qui interdit `0x48` ou efface les caractères avant validation. |
| Résultat, indice ou correction | Bloc titré et rattaché à l'activité. Réponse donnée, état écrit et explication restent lisibles ; pas seulement vert/rouge ou une icône. |
| Commande indisponible | Raison perceptible, pas seulement une teinte pâle. Ne pas rendre tout le cours inutilisable parce qu'une écriture ou un téléchargement échoue. |

Les associations étiquette/champ sont uniques dans la page, même si deux contrôles ont
le même libellé visible. Les textes saisis, importés ou reçus dans une adresse sont du texte,
jamais du code ou du balisage actif. Un identifiant inconnu ne devient pas un lien arbitraire.

**Saisir n'est pas envoyer.** Aucun quiz n'est noté en changeant une option. Entrée ne
déclenche un envoi que dans les contrôles et cas prévus par le domaine, jamais par un
raccourci global ; une composition de texte en cours ne vaut pas validation.
Les réglages immédiats d'Affichage gardent, eux, leur effet accepté.

**Pendant une action.** Éviter une seconde exécution sans faire disparaître le contrôle
focalisé. Attente perceptible si elle dure ; aucune réussite annoncée avant son résultat
confirmé. Un double appui n'est ni une nouvelle tentative de quiz ni la confirmation d'un
nouveau résumé d'import. Les protections USER-001 restent nécessaires, indépendamment du bouton.

## Focus : suivre l'action, pas une règle globale

Les règles ci-dessous rappellent les domaines qui font foi. Leur donner un composant
commun n'autorise pas à remplacer leurs effets par « toujours revenir au bouton ».

| Action | Destination et conservation |
| --- | --- |
| Ouvrir une page ou un passage | Titre ou passage selon [CORE-001-F01](CORE-001-adresses.md). Retour retrouve le lien utilisé, sinon le titre prévu ; les raccourcis de navigation n'écrasent pas le fragment d'une recherche. |
| Envoyer un quiz | Score annoncé. Refus : premier champ vide ou invalide, avec sa raison. Nouvelle tentative : première question. Corrigé : son titre, selon [EDU-002-F02](EDU-002-quiz.md). |
| Vérifier un exercice | Bilan annoncé. Refus : premier champ à corriger. Indice ou corrigé : son titre. Recommencer : consigne, selon [EDU-002-F03](EDU-002-exercice.md). |
| Envoyer une commande simulée | Entrée : champ conservé ; bouton Envoyer : bouton conservé. Historique et complétion suivent [LAB-001-F03](LAB-001-aide-historique.md). Tab navigue, il ne complète pas. |
| Importer une sauvegarde | Sélecteur natif annulé : bouton d'import. Lecture longue : focus conservé ; fin vers résumé ou message seulement s'il est encore sur ce bouton, sinon annonce sans déplacement. Résumé et résultat final suivent [USER-001-F03](USER-001-export-import.md). |
| Réessayer d'enregistrer un acquis | Succès : « Enregistré sur cet appareil ». Nouvel échec : bouton. Effacement dans un autre onglet : message seulement si le bouton retiré avait le focus, sinon annonce sans déplacement ; [USER-001-F02](USER-001-sauvegarde-locale.md). |
| Agrandir le texte ou recevoir une information en arrière-plan | Ne pas voler le focus d'une saisie. Conserver le contrôle et le passage ; les protections de données s'appliquent sans recharger la page. |

Un titre recevant le focus est visible, annoncé une fois, mais ne devient pas pour cela
un arrêt Tab inutile à chaque lecture. L'ordre Tab suit l'ordre de lecture, sans priorité
artificielle qui passe d'une colonne ou activité à l'autre.

L'action ne doit pas faire perdre les valeurs des autres champs ni réinitialiser une
activité voisine. Un changement d'affichage ne recrée pas un nouvel essai. Si une ancienne
action se termine plus tard, elle ne remet pas ses anciens champs à la place d'un nouvel
essai ; les résultats enregistrés restent régis par leur identité métier.

**Une seule lecture utile.** Nom, état et aide sont associés au contrôle ; score ou bilan
ne sont pas annoncés à nouveau par une alerte globale après leur lecture au focus.
Les choix d'Affichage sont lus par leur groupe sans seconde annonce. Un résultat reçu
sans déplacement du focus est annoncé selon son domaine, sans ramener l'élève au début.
Les textes importants restent à l'écran : pas de notification fugitive comme seule explication.

## Ne pas confondre panneau et confirmation

| Contenu ouvert | Interaction |
| --- | --- |
| Menu mobile proposé | Liens immédiatement après la commande dans l'ordre de lecture, focus initial conservé ; Tab peut sortir. Échap depuis la commande ou ses liens ferme et y revient. Variantes cachées non parcourues, selon UI-001-F01. |
| Affichage | Panneau immédiatement après son bouton, focus conservé à l'ouverture ; groupes de choix usuels. Échap depuis le bouton ou le panneau ferme et revient au bouton. « Rétablir » garde le focus, sans confirmation ; [USER-001-F04](USER-001-preferences.md). |
| Définition du glossaire | Ouverte sur place après le bloc concerné ; focus sur le nom de la notion, une seule ouverte. Fermer ou Échap depuis le mot ou la définition revient au mot ; [EDU-003-F02](EDU-003-glossaire.md). Pas une infobulle uniquement au survol. |
| Résumé d'import | Dans la page sous le bouton d'import, pas une fenêtre modale ; titre de niveau 3. « Annuler » revient à l'import. Les règles de lecture longue et de nouveau résumé ont priorité sur un focus automatique au titre. |
| Confirmation de perte ou d'effacement | Fenêtre nommée, fond inaccessible jusqu'à fermeture, choix sûr initial et effets précis ci-dessous. Pas de confirmation ajoutée à chaque lien. |

Dans un panneau non modal, Tab et Maj+Tab suivent l'ordre normal ; pas de capture du
clavier de toute la page. Échap agit sur le panneau qui contient le focus ou sur sa commande,
pas sur une aide éloignée pendant la saisie dans le terminal. Les comportements de
définition et d'Affichage restent distincts, même si leur présentation est cohérente.

### Confirmer sans faire perdre sa place

- Ouvrir uniquement dans les cas prévus par le domaine : recommencer avec un travail
  à perdre, effacer la progression, repartir de zéro quand les données sont illisibles, mettre à
  jour (CORE-001-F04). Le corrigé n'en demande pas : son bouton annonce qu'il termine l'essai (EDU-002-F02 et F03).
- Afficher titre, conséquences et actions complètes. Focus sur le choix qui conserve
  le travail ou les acquis ; libellés du domaine, par exemple « Garder mon travail »,
  « Garder ma progression » ou « Garder les données », pas des réponses ambiguës « Oui » et « Non ».
- Tab et Maj+Tab restent dans la fenêtre. Lecture libre, clavier et toucher n'atteignent
  pas le fond. Une seule confirmation applicative à la fois ; un clic à côté ne ferme
  ni ne confirme cette fenêtre.
- Échap ou Retour du navigateur annule selon F01 et ramène au déclencheur encore présent,
  sans changement de page ni perte. Une action confirmée suit au contraire son résultat métier :
  remise au départ vers la consigne, effacement vers le titre d'accueil, refus vers son message.
- « Exporter d'abord » dans la confirmation d'effacement garde cette fenêtre ouverte.
  Ses avertissements restent lisibles dedans ; l'export ne vaut pas confirmation d'effacement.
- Boutons entiers l'un sous l'autre à 360 px. Si le texte dépasse la hauteur, la fenêtre
  se parcourt verticalement sans couper la question, le focus ou l'accès aux actions.

Ne jamais refermer une confirmation puis chercher à focaliser un bouton supprimé par son
action. Si un déclencheur disparaît sans règle de domaine plus précise, viser le titre visible
de sa région, pas le début du document par défaut. La réalisation native ou équivalente
reste à vérifier avec les navigateurs retenus, pas à supposer accessible par son nom.

## Cartes de modules et espace disponible

**Dans le plan.** Un module est un groupe ouvert : titre et liens de leçons publiées dans l'ordre du catalogue. La carte est un contenant, pas un
bouton géant qui entoure d'autres liens. Pas de nouvelle page de module ni d'accordéon
à ouvrir avant de trouver la première leçon. Le passage de module reste adressable selon F01.

Le nombre de leçons publiées peut être affiché sans lire la progression. Si un état de
progression est présenté, il provient de USER-001 et reste textuel. Absence de données,
première visite, données illisibles et format trop récent ne sont pas un même « 0 terminé ».
La carte n'ajoute pas son propre calcul de « Reprendre » ou de récompenses.

Sur mobile, les cartes et actions se suivent verticalement ; sur grand écran, leur
présentation ne change pas l'ordre de lecture. Titres et libellés longs passent à la ligne.
Les boutons ne sont pas des cases à hauteur fixe qui coupent leur texte en « Très grande ».

**Cibles.** Viser au moins **44 × 44 pixels CSS de zone active** pour les
commandes et choix hors d'une phrase, en gardant l'étiquette touchable avec le contrôle.
C'est un choix de confort, plus exigeant que le minimum 24 × 24 de WCAG 2.5.8 et ses
exceptions. Les renvois au glossaire et liens dans une phrase restent dans la ligne :
pas de pavé de 44 pixels inséré dans chaque paragraphe. Tester leur accès selon le critère
des cibles en contexte, sans étendre la zone d'un mot sur une commande voisine.

**Lisibilité et focus.** Appliquer les contrastes AA : texte courant au moins 4,5:1,
grand texte 3:1 selon le critère ; éléments nécessaires à l'identification des contrôles
et de leurs états personnalisés 3:1 contre les couleurs adjacentes.
Un focus visible ne se confond pas avec « sélectionné » ou « juste » ; ne pas supprimer
l'indicateur natif sans remplacement visible. Il n'est ni coupé par sa carte ni masqué par
les barres du site. Viser un contrôle focalisé entièrement visible.
Les réponses verrouillées après notation restent des informations pédagogiques lisibles,
pas des textes inutiles qu'on peut rendre indéchiffrables.

**Agrandissement.** Tester 360, 768, 1024 et 1440 px avec les trois tailles du site,
le zoom du navigateur et les espacements de texte utilisateur. Vérifier aussi le reflow à
320 pixels CSS, par exemple une fenêtre de 1280 px à zoom 400 % ; pas seulement des captures
à 100 %. Cela n'ajoute pas de nouveaux réglages au panneau Affichage.
La page et ses commandes ne défilent pas horizontalement. Code, terminal, tableau ou schéma
qui exige sa largeur peut défiler dans son cadre nommé, au toucher et au clavier ; Tab permet
d'en sortir. Ce n'est pas une permission de rogner les libellés des contrôles.

La barre inférieure et les confirmations ne recouvrent pas le champ ou la commande utilisée,
y compris avec le clavier virtuel. Le texte réduit les colonnes avant de réduire les caractères.
Focus et retour au passage respectent les animations réduites de USER-001, sans défilement
progressif imposé.

**Place des barres (DEC-057).** La barre du bas se range en fin de page si la place manque, si le
clavier virtuel est ouvert ou si « Menu » est ouvert. Ni elle ni l'en-tête ne cachent l'élément qui
reçoit le focus ou le titre du passage demandé. Détails : [maquettes](../03_UX_UI/maquettes.md).

**Aspect (DEC-058).** Un seul bouton plein par bloc ; dans une confirmation, c'est le choix sans risque.
Un chevron montre qu'un bouton ouvre une partie. Un bouton momentanément sans effet reste lisible, avec
sa raison à côté. Le focus est un double anneau, blanc puis orange. Une saisie refusée porte « ! », jamais
la croix de « faux ». « Pas encore atteint » n'a pas de croix. Couleurs, tailles et traits :
[identité visuelle](../03_UX_UI/identite-visuelle.md).

## Recette future

`UI-001` → `UI-001-F02` → `UI-001-US02`. Critère WBS : finir un quiz à 360 px et au clavier,
sans geste exclusif ni information par la couleur seule. **Aucun composant ni test produit
n'est implémenté ou exécuté.** Les valeurs de contraste et de cibles sont des objectifs,
pas des mesures d'une interface existante. Croiser clavier, lecteur d'écran et toucher ;
noter navigateur, appareil, taille, zoom, préférences et jeu de données.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| UI-001-T06 : utiliser les contrôles usuels | TEST-UI-001-16 | Liens, boutons, choix, association et champs présents → parcourir au clavier et au toucher → rôles et noms corrects, commandes natives des liens disponibles, groupes nommés, sélection lue, chaque étiquette vise son propre champ. Aucun geste exclusif. |
| UI-001-T06 | TEST-UI-001-17 | Champ numérique d'un quiz et d'un exercice → saisir au clavier physique, virtuel et par collage `8,5`, `8.5`, `8 500`, `0x48`, `0x1A` → valeurs conservées jusqu'au contrôle et traitement EDU-002 inchangé ; aucun filtre de widget ne retire virgule ou lettres hexadécimales. |
| UI-001-T06 | TEST-UI-001-18 | Question numérique : `abc`, puis nombre lisible faux → envoyer → premier cas refus au champ sans résultat ; second cas score et explication, pas de refus de saisie. Changer une option ou composer du texte n'envoie rien ; Entrée dans le terminal garde son rôle d'envoi explicite. |
| UI-001-T07 : appliquer les focus métier | TEST-UI-001-19 | Quiz incomplet puis envoyé, exercice invalide puis vérifié, indice et nouvelle tentative → focus successifs aux champs refusés, score, bilan, titre de l'indice et première question ou consigne selon l'action. Un composant partagé ne ramène pas tout au bouton. |
| UI-001-T07 | TEST-UI-001-20 | Terminal avec brouillon et deux commandes → envoyer par Entrée puis par bouton, rappeler, compléter, Tab → positions définies par LAB-001, pas de complétion sur Tab ni d'annonce double ; le quiz voisin garde ses réponses. |
| UI-001-T07 | TEST-UI-001-21 | Import : annuler le sélecteur, puis lire un fichier lentement en restant sur le bouton ; refaire en déplaçant le focus pendant la lecture → retour sans message au bouton, puis titre du résumé, puis annonce sans vol de focus. Résumé dans la page ; double appui ne confirme pas un nouveau résumé. |
| UI-001-T07 | TEST-UI-001-22 | Réussite non enregistrée, bouton Réessayer focalisé → succès : focus sur Enregistré ; échec : bouton. Autre essai, effacement ailleurs : message si le bouton avait le focus, sinon annonce au retour sans déplacement ; aucune résurrection de résultat. |
| UI-001-T08 : distinguer panneaux et confirmations | TEST-UI-001-23 | Travail en cours → ouvrir Menu, Affichage puis définition dans trois essais → focus conservé pour les deux premiers, sur la notion pour la troisième ; Tab peut sortir, Échap limité à son panneau, fermeture vers la commande ; travail conservé. Affichage fermé : son bouton et le passage lu sont visibles ensemble. |
| UI-001-T08 | TEST-UI-001-24 | Travail terminal à perdre puis effacement de progression → ouvrir les confirmations respectives → choix sûr initial, conséquences lues une fois, fond inaccessible aux trois modes d'entrée, Tab contenu, clic extérieur sans effet. Échap puis Retour : annulation vers le déclencheur, rien effacé. Même contrôle pour « Repartir de zéro » avec des données illisibles : focus sur « Garder les données ». |
| UI-001-T08 | TEST-UI-001-25 | Confirmer un recommencement puis un effacement, avec refus injecté dans deux autres essais → consigne, titre d'accueil ou message métier selon le résultat, aucun focus sur un bouton disparu. Exporter d'abord depuis l'effacement garde la confirmation ouverte et n'efface rien. |
| UI-001-T09 : présenter les modules et les grands contenus | TEST-UI-001-26 | Plan avec un module de plusieurs leçons, brouillon et progression inaccessible → cartes ouvertes, ordre publié, vraies destinations de leçons, pas de lien global englobant ni de page module inventée ; nombre publié distinct d'un faux total de réussites à zéro. |
| UI-001-T09 | TEST-UI-001-27 | 360 px « Très grande », puis reflow 320 CSS px et zoom 400 %, noms longs, code et tableau larges → cartes/commandes passent à la ligne, pas de débordement de page, cadres larges parcourus au clavier et au toucher, Tab en sort. Clavier virtuel ouvert : champ et action non recouverts. |
| UI-001-T10 : vérifier lisibilité et conservation | TEST-UI-001-28 | États normal, focus, sélectionné, juste/faux, réponse verrouillée → mesurer contrastes et zones actives, lire sans couleur → seuils textuels et non textuels respectés, focus identifiable, commandes hors phrase au moins 44 × 44 CSS px ; renvois dans les phrases testés selon leur exception sans recouvrement. |
| UI-001-T10 | TEST-UI-001-29 | Action lente, double activation, puis autre champ ou nouvel essai avant réponse → pas d'exécution métier répétée ni d'anciens champs restaurés. Lecture d'import ou information d'arrière-plan : règles conditionnelles de focus et annonce unique ; aucun score acquis inventé. |
| UI-001-T10 | TEST-UI-001-30 | Valeur contenant des balises dans un message de recherche et une erreur → affichage comme texte, aucune interprétation ni lien arbitraire. Fichier importé dont l'identifiant d'une réussite contient des balises → refusé, rien d'interprété. Labels et messages restent associés aux bons contrôles après agrandissement et recomposition. |
| UI-001-T10 | TEST-UI-001-31 | Depuis un plan sur téléphone 360 px au clavier et lecteur d'écran → ouvrir une leçon, finir un quiz, lire l'explication et recommencer ; refaire avec texte agrandi, espacements utilisateur, zoom et animations réduites → tâches possibles, lecture/focus visibles et cohérents, pas de saut d'activité ni mouvement imposé. |

### Tests de l'identité visuelle

Ils vérifient l'[identité visuelle](../03_UX_UI/identite-visuelle.md) (DEC-058).

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| UI-001-T10 | TEST-UI-001-60 | Commandes placées sur chaque fond : blanc, doux, sélection, états, zones, terminal ; champ, bouton plein, lien, cadre qui défile → y passer au clavier, « Très grande » comprise → double anneau entier, non masqué ; une de ses deux couleurs a un contraste de 3 au moins avec le fond. |
| UI-001-T10 | TEST-UI-001-61 | Appareil en mode sombre, puis en contraste élevé imposé, clair et sombre → ouvrir une leçon, choisir une réponse, provoquer un refus, corriger le quiz, au clavier → site clair dans le premier cas ; dans le second, focus, page actuelle, choix fait, contours, signes, mots et schéma toujours visibles. |
| UI-001-T10 | TEST-UI-001-62 | Signe du site à 16, 32, 192 et 512 px, sur fond blanc et sur fond sombre → regarder → invite et broches visibles à toutes les tailles ; puce reconnaissable dès 32 px ; aucun bord perdu. |
| UI-001-T17 | TEST-UI-001-63 | Animations permises → réussir le quiz qui termine une leçon, le refaire, rouvrir la leçon, puis importer une sauvegarde → une seule coche animée, au premier envoi, message lisible dès le début. Autre essai : écriture refusée → aucune animation. « Toujours réduites » → coche fixe. Réussir une étape de projet, puis la refaire → une coche animée la première fois seulement. |
| UI-001-T10 | TEST-UI-001-64 | Écran en noir et blanc → saisir `abc` dans une réponse numérique, puis une réponse fausse, puis vérifier un exercice incomplet → refus, « faux » et « Pas encore atteint » reconnus sans se confondre. |
| UI-001-T10 | TEST-UI-001-65 | Écran en noir et blanc → regarder les quatre badges, le schéma du démarrage avec sa zone « Avant Linux », un code et le terminal → badges distincts, zones nommées, trait double distinct du trait continu, code à lire et terminal reconnus. |

## Décisions

**Déjà fixé :** objectifs UI du MVP et WCAG 2.2 AA comme référence ; formes de questions,
corrections et focus EDU-002 (DEC-010 à DEC-012), terminal et recommencement (DEC-016),
acquis et import (DEC-018 et DEC-019), Affichage (DEC-020), glossaire (DEC-028), pages et
passages (DEC-030), hors-ligne et mise à jour (DEC-032, DEC-033), navigation (DEC-034).

**Accepté ensuite (DEC-035) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Contrôles natifs et groupes nommés, sans widgets maison pour les réponses | Réutiliser clavier et aide technique, garder les nombres acceptés par la formation. | Champs et sélecteurs entièrement personnalisés. |
| Focus commun documenté par action métier, pas une destination unique | Préserver les contrats de score, bilan, import et terminal déjà fixés. | Un retour systématique au bouton ou au titre de page. |
| Zones actives de 44 × 44 CSS px hors phrase | Confort au toucher ; distinction explicite du minimum AA et de ses exceptions. | Se limiter aux 24 pixels et espacements permis par le critère. |
| Retours persistants, textuels et annoncés une seule fois | Apprendre de l'erreur sans chercher un message disparu ni subir deux lectures. | Notifications fugitives ou seulement colorées. |
| Présentations cohérentes, mécaniques distinctes pour panneau, définition et confirmation | Ne pas enfermer le clavier dans Affichage ou transformer l'import en fenêtre. | Une fenêtre générique pour toutes les actions. |
| Cartes de modules ouvertes dans le plan, liens explicites | Lecture et ordre évidents sur petit écran, pas de contrôles imbriqués. | Module entier cliquable ou replié derrière un accordéon. |

**Accepté ensuite (DEC-041) :** « Recommencer » dans un exercice sans terminal demande la même
confirmation qu'au [terminal](LAB-001-reinitialisation.md), seulement si une réponse diffère du départ.
La règle est écrite dans [EDU-002-F03](EDU-002-exercice.md). Alternative écartée : recommencer sans
confirmation, comme au quiz.

## Revue et passation

Quatre relectures en lecture seule ont croisé les mandats `ela-accessibilite` /
`ela-ux-navigation`, `ela-quiz` / `ela-exercices` et les règles LAB-001,
`ela-progression-locale` / `ela-securite-plateforme`, ainsi que `ela-exigences` /
`ela-recette` / `ela-catalogue`. Aucun point bloquant n'a été relevé.
Elles ont fait lever deux ambiguïtés dans les textes amont : l'accord d'import reste
dans la page, et le focus sur son résumé respecte la condition de lecture longue lorsque
l'élève est passé à un autre contrôle. Le mainteneur a ensuite accepté
les choix ci-dessus (DEC-035). Ni ces avis ni cet accord ne valent preuve d'accessibilité réelle.

**Relecture de cohérence du 27 décembre 2026,** avant publication : `ela-exigences` et `ela-accessibilite`.
Corrigé : pas de
confirmation avant un corrigé, « Repartir de zéro » ajouté.

- **Réalisation (DEC-059) :** vérifier d'abord les contrôles natifs et leurs limites sur la
  matrice retenue ; aucune dépendance d'interface n'est justifiée par ce seul inventaire.
- **`EDU-002` / `LAB-001` :** l'interface ne change ni les valeurs admises, ni l'évaluation
  d'un essai, ni ses réinitialisations ; pas de commande du terminal exécutée sur l'hôte.
- **`USER-001` :** conserver garde-fous de format, concurrence, effacement et déduplication ;
  les contrôles visibles ne remplacent pas ces protections. L'import reste dans la page.
- **`UI-001-F03` :** définir attente, erreurs, états vides et réessais sans modifier les
  destinations de focus ci-dessus ; inclure les cas de contrôle disparu et données indisponibles.
- **`UI-001-F04` :** alternatives des illustrations et mouvements, sans reporter l'application
  des préférences d'animations réduites déjà acceptées.

**Suite :** `UI-001-F03`, états vides et erreurs.

## Sources de conception

Documentation consultée le 27 décembre 2026 ; aucune mesure ou recette produit exécutée.

- [WAI, contraste du texte](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
  et [contraste non textuel](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast) :
  seuils et exceptions, pas de palette prédéterminée.
- [WAI, taille minimale des cibles](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum) :
  minimum AA de 24 pixels et exceptions ; les 44 pixels sont notre choix de confort.
- [WAI, fenêtres modales](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) :
  choix initial, fond inaccessible et retour du focus ; un exemple n'est pas un composant certifié.
- [WAI, reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow) et
  [espacements du texte](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing) :
  tester agrandissements et styles utilisateur sans perte de fonction.
