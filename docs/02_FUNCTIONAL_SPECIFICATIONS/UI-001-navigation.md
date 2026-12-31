# UI-001-F01 — Se repérer et circuler dans la formation

**Règles acceptées, non développées · MVP · Must.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §§5.2 et 5.3](../Cahier_de_charge.md) ·
[Décisions](../00_PROJECT_AUDIT.md) · [Adresses](CORE-001-adresses.md).

**UI-001-US01.** En tant que débutant qui passe de son ordinateur à son téléphone,
je veux retrouver les parcours, comprendre où se trouve ma leçon et consulter une aide
sans perdre mon exercice par surprise.

**Objectif pédagogique.** Consacrer l'attention à la compétence travaillée, pas à la
recherche d'un bouton ; savoir que lire, changer de page et réussir sont trois actions distinctes.

**Entrée.** Ouverture de l'accueil, d'un plan, d'une leçon ou d'une étape, y compris par
une adresse directe. Aucun compte, acquis ou matériel nécessaire pour naviguer.
**Données.** Catalogue publié et son ordre, rattachement des contenus, adresse et passages
connus, contexte de consultation de l'onglet ; progression seulement pour les actions USER-001.

**Périmètre.** Accès communs, navigation locale et adaptation ordinateur/mobile.
Les composants, mesures de cibles et contrastes relèvent de `UI-001-F02`, les erreurs
détaillées de `F03`, les illustrations de `F04`. Aucun écran applicatif n'est implémenté.
Le hors-ligne et la mise à jour suivent CORE-001-F03/F04 (DEC-032, DEC-033). Ce document ne choisit
ni framework ni domaine et ne change pas les règles des acquis.

## Exemple : consulter une commande et revenir à son exercice

1. L'élève ouvre une leçon depuis son plan. Le titre et les repères indiquent son parcours
   et son module, sans exiger d'avoir terminé les leçons précédentes.
2. Il tape deux commandes dans le terminal simulé puis ouvre « Rechercher (nouvel onglet) »
   depuis l'en-tête. L'exercice reste dans son onglet.
3. Il lit une leçon trouvée, revient à l'onglet initial et y retrouve ses commandes, tant que
   le navigateur n'a pas rechargé cette page. « Reprendre » conserve son fil selon DEC-027.
4. Il ouvre « Affichage », agrandit le texte puis ferme le panneau : même travail et même
   passage. Le menu mobile et les aides restent lisibles.
5. À la fin, « Leçon suivante » ouvre la prochaine leçon publiée. Ce déplacement ne valide
   pas celle qu'il quitte et ne déclenche pas une ouverture automatique après un succès.

## Les accès communs

Les noms et destinations ne changent pas selon la largeur. « Menu » désigne seulement
une façon de montrer les liens, pas une page de plus.

| Accès proposé | Destination ou action |
| --- | --- |
| Accueil | Racine du site ; « Reprendre », progression et Sauvegarde suivent USER-001-F01. |
| Parcours | Liste des parcours publiés. Leurs plans donnent accès aux modules, leçons et projets. |
| Glossaire | Page du glossaire. Nouvelle ouverture protégée selon le tableau de contexte ci-dessous. |
| Ressources | Bibliothèque de fiches ; ce n'est ni un terminal ni un dépôt de fichiers à télécharger. |
| Sauvegarde | Partie « Sauvegarde » de l'accueil, pas une page indépendante. |
| Comment gagner des points ? | Page du barème, pas une nouvelle page de progression détaillée. |

L'en-tête garde **« Rechercher » et « Affichage »**, utilisables ensemble même à 360 px
en taille « Très grande ». Le nom du site mène à l'accueil avec un nom accessible qui le dit.
Un lien vers une page est un lien ordinaire, utilisable par les commandes du navigateur ;
« Affichage » et « Menu » sont des commandes d'ouverture, pas de fausses adresses.

L'accès commun au barème ne remplace pas le lien près du total ou du message de progression
sur l'accueil (DEC-022). L'installation reste un volet en bas de page (DEC-031),
suivi de « Crédits et licences » et « Nouveautés » (DEC-057).
Il n'y a ni profil, connexion, sélecteur de langue, ni rubrique vide « bientôt disponible ».

### Rattachement au cahier des charges

**Regroupement proposé, à valider par rapport au §5.2.** Le cahier nomme davantage de
rubriques que les pages du MVP. Ne pas inventer des adresses qui ne figurent pas dans F01 :

| Rubrique du cahier | Accès au MVP |
| --- | --- |
| Modules | Dans le plan du parcours, avec les adresses de module déjà prévues. |
| Laboratoire | Activités et terminal **simulés** des leçons et étapes concernées, pas une console générale. |
| Projets | Dans le plan après la leçon concernée, et sur l'accueil selon DEC-026. Pas d'index « tous les projets » ajouté ici. |
| Challenges | Reportés ; aucun lien inactif dans la navigation du lancement. |
| Progression | Accueil ; la page détaillée reste reportée sous USER-002-F03 (DEC-017). |
| Documentation | « Ressources », avec les versions et sources selon DEC-029. |
| Paramètres | Panneau « Affichage » dans la page, pas une page de réglages (DEC-020). |

## Ordinateur et mobile

**Espace suffisant.** Les six accès communs sont dans une navigation latérale nommée,
à côté du contenu. Un plan de parcours reste une page identifiable ; afficher toute son
arborescence à côté de chaque leçon n'est pas exigé.

**Mode compact.** Une navigation inférieure propose « Accueil », « Parcours » et le bouton
« Menu ». Celui-ci déplie, dans cet ordre : « Glossaire », « Ressources », « Sauvegarde »,
« Comment gagner des points ? ». « Rechercher » et « Affichage » restent dans l'en-tête.
Les liens gardent leur texte, leur cible et leurs éventuelles mentions « nouvel onglet ».
La navigation ne masque ni le dernier bouton de l'exercice ni le champ utilisant le clavier
virtuel. Le masquage d'un contrôle n'est pas acceptable.

**Place de la barre et de l'en-tête (DEC-057).** La barre reste collée en bas de l'écran ; elle se range en fin de
page si la place manque, si le clavier virtuel est ouvert ou si « Menu » est ouvert. « Rechercher » et
« Affichage » restent visibles en haut tant que la place suffit. La navigation compacte est lue à la fin de la page. Détails :
[maquettes](../03_UX_UI/maquettes.md).

Le passage au mode compact dépend de la place nécessaire aux libellés et au texte agrandi,
pas du type d'appareil. À 360 px, lecture verticale et libellés sur plusieurs lignes ;
pas d'icône seule ni de défilement horizontal de la navigation.

**Un seul ensemble actif.** Une variante cachée n'est ni lue ni atteinte par Tab.
Changer de largeur, tourner l'appareil ou ouvrir le clavier ne recharge pas la page,
ne ferme pas un exercice et ne modifie pas « Reprendre ».

### Menu sans fenêtre modale

- Il est fermé à l'ouverture d'une page, sauf si le rendre visible est nécessaire pour
  conserver un focus existant pendant un changement de largeur. Son état n'est pas enregistré.
- Entrée ou Espace sur « Menu » l'ouvre ou le ferme ; l'état est perceptible. Ouvrir
  ne déplace pas le focus. Les liens dépliés suivent immédiatement le bouton dans l'ordre
  de lecture : Tab atteint le premier, puis les suivants ; Maj+Tab suit l'ordre inverse.
  Après le dernier lien, Tab peut sortir normalement.
- Échap ferme le menu seulement quand le focus est sur sa commande ou dans ses liens ;
  le focus revient à « Menu ». Pas de piège de focus ni de touches fléchées imposées aux liens.
- Ouvrir ou fermer ne change ni l'adresse, ni l'historique, ni les saisies. Une navigation
  vers une autre page ferme le menu ; un nouvel onglet ne fait pas quitter la page de départ.
- Lors d'un changement de largeur, conserver le focus si son élément reste visible.
  Si un lien focalisé passe dans le menu, le garder visible en ouvrant celui-ci. Si le
  bouton « Menu » disparaît, placer le focus sur « Accueil » de la navigation encore visible.
- Pendant une confirmation modale existante, les accès de fond ne sont pas utilisables ;
  leurs règles ne remplacent pas celles de cette confirmation.

## Se repérer dans un parcours

La page du plan affiche ses objectifs et prérequis, puis modules et leçons dans
l'ordre publié. Un prérequis non acquis conseille sans bloquer. Les projets restent placés
après la leçon prévue et ne comptent pas comme des leçons (DEC-007 et DEC-026).

Dans une leçon, les repères donnent son parcours de rattachement et son module ; ils viennent
du catalogue, pas du titre ni de la dernière page visitée. Le parcours et le module mènent
au plan et à son passage de module selon F01. Le titre courant est identifiable, sans lien qui ne ferait que recharger l'essai.

« Retour au plan » reste accessible depuis la leçon, indépendamment de l'historique du
navigateur. Au bas du contenu : « Leçon précédente », si elle existe, puis
« Leçon suivante » ; première leçon sans précédent, dernière avec « Retour au plan » à la place
de la suivante. L'ordre traverse les modules du parcours et ignore les contenus non publiés.
Les noms de destination accompagnent les liens ; ni lien mort ni bouton grisé en bord de liste.
Le lien du projet reste proposé au moment fixé par PROJ-001, sans remplacer cette suite.

Un court sommaire de leçon peut viser ses passages connus, dont exercice et quiz.
Il est fermé au départ (DEC-057).
Ce sont des déplacements dans la page : ils conservent l'essai. Un lien « Aller au quiz »
issu de « Reprendre » garde les conditions USER-001 ; ce lot ne généralise pas un raccourci
vers un quiz jamais lu à tous les boutons « Commencer ».

**Quitter n'est pas sauvegarder.** Près des activités et de leurs liens de sortie, un rappel :
« Quitter cette page remet le quiz ou l'exercice au début. Les réussites déjà enregistrées
restent. » Même règle pour une étape. Dans un exercice à
terminal, la phrase de LAB-001-F05 en tient lieu. Le fichier d'export ne sauvegarde pas le travail en cours.
Pas de confirmation supplémentaire à chaque lien ordinaire : les confirmations de
réinitialisation, d'effacement ou de mise à jour gardent leurs périmètres propres. L'accord d'import reste
dans la page, sans fenêtre modale (USER-001-F03).

## Onglets et « Reprendre » : garder les différences utiles

Le comportement ci-dessous concerne l'activation ordinaire du lien. Les commandes natives
d'ouverture en nouvel onglet restent possibles. **Un nouvel onglet protège l'essai de départ,
mais ne protège pas automatiquement « Reprendre ».**

| Lien et page de départ | Ouverture | Effet d'une leçon ensuite ouverte sur « Reprendre » |
| --- | --- | --- |
| « Rechercher », depuis une leçon ou une étape | « Rechercher (nouvel onglet) » | Leçon issue de ces recherches : ne change pas le fil. |
| « Rechercher », depuis une page de projet ou une autre page | Même onglet | Leçon trouvée : règle normale, elle compte. |
| « Glossaire », depuis une leçon, une étape ou la page d'un projet | « Glossaire (nouvel onglet) » | Leçon ouverte par la définition ou ce glossaire : ne change pas le fil. Les définitions sur place restent possibles. |
| « Glossaire », depuis une autre page | Même onglet | Règles DEC-028, notamment conservation du fil si cette page vient d'une recherche protégée. |
| « Ressources », depuis une leçon ou une étape — nouvel accès proposé | « Ressources (nouvel onglet) » | Règle DEC-029 inchangée : une leçon ouverte depuis la fiche compte, sauf si la fiche vient d'une recherche protégée. Ne pas inventer une autre exception parce que l'onglet est nouveau. |
| « Ressources », depuis une autre page | Même onglet | Même règle des fiches ; leur origine de recherche éventuelle est conservée. |
| Leçon recommandée par une étape | « Relire la leçon… (nouvel onglet) » | Ne change pas le fil, même après rechargement. |
| Leçon recommandée par la page du projet | Même onglet | Ne change pas le fil non plus : DEC-026, malgré l'ouverture dans le même onglet. |
| Source externe | Nouvel onglet, annoncé dans son texte | Rien d'enregistré par sa seule consultation ; protections de référence et d'accès à l'onglet selon DEC-029. |
| Accueil, Parcours, Sauvegarde, barème, précédente ou suivante | Même onglet | Les pages sans leçon ne changent pas à elles seules la dernière leçon ; une autre leçon ouverte ensuite suit la règle normale. |

Pour recherche, glossaire et leçon de révision, l'origine protégée survit au rechargement
de l'onglet comme prévu par F01. Passer ensuite à une autre leçon par le parcours ou la suite
fait compter cette leçon normalement. Cela ne réécrit pas l'origine d'une recherche déjà
ouverte : la retrouver par Retour, y chercher un autre terme et ouvrir un résultat conserve
sa protection, selon DEC-027. L'origine n'est ni ajoutée à l'adresse, ni aux acquis, ni à l'export.
Les liens externes ne reçoivent pas les mots d'une recherche et ne peuvent pas agir sur l'onglet source.

Le texte qui accompagne les aides dit comment revenir à l'onglet d'exercice ; il ne promet
pas de garder un essai si le navigateur recharge cette page. Ne pas remplacer une ouverture
protégée refusée par un départ silencieux dans le même onglet.

Une application installée peut ouvrir une autre fenêtre et utiliser un stockage différent.
Les conditions F02 restent vraies : pas de transfert implicite d'acquis ou de cours gardés.
La propagation du contexte doit être prouvée avec les navigateurs retenus et l'application
installée, dans la limite acceptée ci-dessous pour le menu du navigateur.

**Moyen retenu (DEC-060).** La page de départ laisse une petite note, valable dix secondes : page visée, « ne change
pas le fil » oui ou non, heure. Jamais les mots cherchés. Elle porte aussi le repère d'effacement
de la progression ; s'il a changé ou ne peut pas être lu, elle n'est pas appliquée. Si le repère n'a pas
pu être lu au départ, aucune note n'est laissée (DEC-061). La page d'arrivée la lit, l'efface et garde la réponse
dans l'historique de l'onglet. Le détail est dans
[Hors connexion et onglets](../04_ARCHITECTURE/hors-connexion-et-onglets.md). Un lien vers un autre site porte
`rel="noopener noreferrer"`.

**Limite acceptée (DEC-060).** Le site ne voit pas le menu du navigateur « Ouvrir dans un nouvel onglet ». Il regarde
alors le type de la page précédente. Quand cela ne suffit pas, par exemple de la recherche vers une leçon,
l'ouverture est ordinaire : la leçon change le fil. C'est pareil si le stockage est refusé. Aucune réussite n'est
touchée.

## Clavier, retours et cas dégradés

Les régions de navigation sont nommées : accès principaux, repères du parcours, sommaire
éventuel. Liens et boutons ont des noms complets ; seul le lien qui correspond réellement
à la page affichée porte l'état « page courante », pas un simple lien parent.

Les raccourcis « Aller au contenu » et « Aller à la navigation » permettent d'éviter de
traverser tous les liens. Le premier mène au titre de niveau 1, le second au premier lien de la
navigation affichée. Ils déplacent le focus **sans réécrire l'adresse** : sur la recherche,
un fragment de raccourci ne doit jamais remplacer les mots cherchés. Dans un sommaire de
leçon, les vrais liens de passage suivent au contraire les adresses de F01.

Changer de page place le focus selon F01, sur le titre ou le passage demandé, lu une fois.
Retour retrouve le lien et la position quand ils existent ; sinon, le titre. Un essai d'une
page quittée repart du début, même si le navigateur avait gardé une image de cette page.
Tab reste une touche de navigation dans le terminal : pas de raccourci global qui capture
la saisie ou remplace les commandes de déplacement de la page.

| Situation | Issue |
| --- | --- |
| Catalogue absent ou illisible | Navigation commune encore utilisable si son contenu est disponible ; erreur du catalogue et réessai, pas de plan vide inventé ni de noms de leçons supposés. |
| Catalogue vide | « Aucun parcours publié » ; pas d'action « Commencer » sans destination. |
| Progression inaccessible ou format plus récent | Les liens et cours restent consultables ; messages et protections USER-001, sans faux total à zéro ni suggestion d'effacement pour naviguer. |
| Page connue absente du cache | Mention « Connexion nécessaire » selon le lot ; clic encore possible et page d'indisponibilité F01 si elle ne peut être chargée. |
| Ancienne liste, contenu retiré connu du catalogue actif | Explication du retrait avant toute nouvelle ouverture, pas l'ancien texte encore gardé. |
| Pas de réseau ni de fichiers du site | Erreur du navigateur ; pas de promesse d'en-tête disponible avant une première visite. |
| Rotation, zoom, taille « Très grande », clavier virtuel | Recomposition sans remise au départ ni contrôle caché par les barres du site. Ni désactivation du zoom ni geste tactile obligatoire. |

Les textes passent à la ligne à 360 px ; les parcours de recette couvrent aussi 768,
1024 et 1440 px, en agrandissant le texte et le navigateur. Ces tailles ne prouvent pas
à elles seules une conformité WCAG : mesures, reflow et technologies d'assistance restent à tester.

## Recette future

`UI-001` → `UI-001-F01` → `UI-001-US01`. Critère WBS : finir un quiz à 360 px et au clavier,
se repérer et revenir à l'exercice sans geste exclusif. **Aucun cas n'est implémenté ni exécuté.**
Noter navigateur, appareil, largeurs, taille de texte, zoom, contexte d'ouverture et état
du stockage. Les tests d'onglet protégé commencent avec la dernière leçon explicitement
enregistrée dans le contexte testé, pas supposée transférée d'un autre navigateur.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| UI-001-T01 : organiser les accès communs | TEST-UI-001-01 | 1024 puis 1440 px → parcourir la navigation latérale et l'en-tête → six destinations existantes, recherche et affichage accessibles ; Sauvegarde dans l'accueil, barème sans page de progression inventée. Aucun lien vers console hôte, compte ou rubrique vide. |
| UI-001-T01 | TEST-UI-001-02 | 360 px, puis 768 px selon la place → Accueil, Parcours, Menu en navigation inférieure ; ouvrir Menu → quatre liens complémentaires dans l'ordre ; Rechercher et Affichage restent utilisables dans l'en-tête. Barre collée en bas ; clavier virtuel ouvert, texte sur plusieurs lignes, fenêtre peu haute ou Menu ouvert : elle passe en fin de page, dernier bouton d'exercice et contrôle focalisé non masqués. Rechercher et Affichage restent visibles en haut tant que la place suffit. Lecteur d'écran : navigation lue après le contenu. |
| UI-001-T02 : ouvrir sans interrompre | TEST-UI-001-03 | Deux commandes et réponses de quiz en cours, 360 px → ouvrir/fermer Menu puis Affichage → adresse, historique, commandes et réponses intacts. Depuis Menu ouvert, Tab atteint le premier lien puis les suivants ; Maj+Tab revient en ordre inverse au bouton. Après le dernier lien, Tab sort ; Échap depuis un lien revient au bouton, aucun piège ni rôle de menu applicatif imposant les flèches. |
| UI-001-T02 | TEST-UI-001-04 | Focus sur Ressources en mode large → réduire l'espace, agrandir le texte jusqu'à « Très grande » et zoomer à 200 % → lien focalisé rendu visible dans le menu, aucune variante cachée parcourue par Tab. Focus sur Menu, agrandir l'espace → focus sur Accueil si le bouton disparaît, pas de remise au départ. |
| UI-001-T03 : relier le plan et les leçons | TEST-UI-001-05 | Adresse directe de leçon sous `/SBLinuxApp/`, puis à la racine d'un domaine d'essai → titre, rattachement et lien module issus du catalogue ; Retour au plan ouvre le bon plan, lien de module au bon passage. Renommer le titre ne change pas les destinations. |
| UI-001-T03 | TEST-UI-001-06 | Première leçon, dernière d'un module, dernière du parcours, brouillon entre deux leçons → précédente/suivante selon l'ordre publié, transition entre modules, aucun brouillon, aucun bouton sans cible ; dernière vers le plan. Changer de leçon ne valide pas la précédente, réussir n'ouvre pas automatiquement la suivante. |
| UI-001-T03 | TEST-UI-001-07 | Aucun acquis, plan avec prérequis non réussi et projet après une leçon non terminée → conseil et liens toujours utilisables. Le projet reste à sa place, séparé du décompte des leçons ; aucune nouvelle page Modules ou Projets générique n'est fabriquée. |
| UI-001-T04 : préserver le contexte d'aide | TEST-UI-001-08 | Recherche avec mots dans le fragment, résultats affichés → Aller au contenu, Aller à la navigation, Menu → mêmes mots, adresse et résultats ; aucun `#` de raccourci n'écrase la recherche. Dans une leçon, sommaire vers le quiz puis Retour → essai intact selon F01. |
| UI-001-T04 | TEST-UI-001-09 | Dernière leçon 10, exercice ouvert, puis étape ouverte dans un autre essai → recherche et glossaire annoncés en nouvel onglet ; leçon 9 consultée puis rechargée → travail source et « Reprendre » conservés. Ressources par le nouvel accès direct : onglet source intact, mais leçon 9 depuis la fiche compte selon DEC-029. Fiche issue d'une recherche protégée : elle ne change pas le fil. |
| UI-001-T04 | TEST-UI-001-10 | Repartir de « Reprendre » = leçon 10 pour chacun des cas, page de projet ouverte → leçon 9 recommandée : même onglet, fil 10 ; Rechercher puis résultat leçon 9 : même onglet, fil 9 ; Glossaire puis leçon 9 : nouvel onglet, fil 10. Ne pas uniformiser ces origines différentes. |
| UI-001-T04 | TEST-UI-001-11 | Recherche protégée ouverte depuis la leçon 10, leçon 9 relue → précédente vers la leçon 8 → « Reprendre » vise 8. Retour jusqu'à la recherche, autre terme puis résultat leçon 7 → « Reprendre » reste 8, l'origine de cette recherche n'a pas changé. Depuis l'exercice d'origine, Accueil ou Sauvegarde → rappel de remise au départ visible ; Retour remet l'essai au début, acquis enregistrés inchangés. |
| UI-001-T05 : naviguer en mode dégradé | TEST-UI-001-12 | Catalogue gardé, leçon absente puis retirée, réseau coupé → mention et messages F01 adaptés ; dans le message d'indisponibilité, liens de sortie vers parcours et recherche proposés seulement si leurs pages sont disponibles. Sans catalogue : erreur et réessai, pas de plan fictif. Indicateur réseau négatif seul : aucun lien désactivé. |
| UI-001-T05 | TEST-UI-001-13 | Progression inaccessible puis format trop récent → accéder aux parcours, au glossaire et à Affichage → lecture et réglages disponibles sans faux zéro, effacement ni promesse de sauvegarde. Depuis l'accueil, le barème reste accessible selon DEC-022. |
| UI-001-T04 | TEST-UI-001-14 | Navigateur puis application installée, chaque contexte avec sa dernière leçon enregistrée → ouvrir les aides par clic, Ctrl + clic, clic du milieu, Entrée et Ctrl + Entrée → règles de contexte prouvées sans origine dans l'URL ou l'export, aucune note restante. Par le menu du navigateur : leçon 10 → recherche, puis clic simple sur la leçon 9 → « Reprendre » reste 10 ; recherche protégée → leçon 9 par le menu → « Reprendre » vise 9 (DEC-060). Puis localStorage et sessionStorage refusés, progression disponible : règle gardée si la page précédente suffit ; sinon, ouverture ordinaire. Ouvrir une source externe → pas d'adresse d'origine transmise ni d'accès à l'onglet de départ ; si le système change de stockage, aucun acquis supposé transféré. |
| UI-001-T05 | TEST-UI-001-15 | Lien de navigation vers route inexistante, module sans passage, brouillon, destination de suite absente, page courante mal identifiée → contrôle de contenu et parcours de recette → défaut nommé. Catalogue valide, clavier/lecteur d'écran à 360 px → même ordre de lecture et d'action, lien courant réel et aucun doublon de navigation caché. |

## Décisions

**Déjà fixé :** accès sans compte et prérequis conseillés (DEC-001, DEC-007), règles de
changement de page et de réussite (DEC-008, DEC-011, DEC-015, DEC-030), accueil et reprise
(DEC-017), Affichage en place (DEC-020), projets, recherche, glossaire et sources
(DEC-026 à DEC-029), hors-ligne et mise à jour (DEC-032, DEC-033).

**Accepté ensuite (DEC-034) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Six accès communs vers les seules pages existantes | Éviter rubriques vides et doublons de pages ; regroupement du §5.2 explicite. | Ajouter des pages Modules, Laboratoire ou Projets avant d'en avoir défini le besoin. |
| Navigation latérale sur ordinateur, Accueil / Parcours / Menu en bas sur mobile | Respecter le principe du cahier, sans tasser six liens dans une barre. | Même barre supérieure pour tous les écrans. |
| Rechercher et Affichage toujours dans l'en-tête | Appliquer leurs accès déjà acceptés sans les enfouir dans un menu. | Réviser ces décisions pour les ranger dans Menu. |
| Repères du parcours et module. **Modifié par DEC-061 :** pas de chapitre au lancement | Comprendre le contexte d'une adresse directe avec les données existantes. | Arborescence complète à côté de chaque leçon. |
| Précédente et suivante selon l'ordre publié, sans blocage ni passage automatique | Faciliter lecture et révision ; ne pas confondre navigation et réussite. | Seulement la suite déjà prévue par EDU-002. |
| Accès globaux Glossaire et Ressources avec ouvertures contextualisées ci-dessus | Consulter l'aide sans quitter l'exercice, sans inventer d'exception aux règles de reprise. | Garder uniquement leurs accès déjà décrits depuis parcours, recherche et définitions. |
| Rappel avant les sorties d'activité, pas de confirmation à chaque lien | Expliquer la perte du travail sans bloquer toute circulation. | Confirmation systématique à chaque changement de page. |

## Revue et passation

Quatre relectures en lecture seule ont croisé les mandats `ela-ux-navigation` /
`ela-exigences`, `ela-accessibilite` / `ela-recette`, `ela-progression-locale` /
`ela-recherche`, ainsi que `ela-catalogue`, `ela-projets-guides` et `ela-ressources`.
Elles ont fait préciser l'ordre de lecture des liens immédiatement après le bouton Menu
et la protection d'une recherche retrouvée dans l'historique après une lecture ordinaire.
L'accès direct aux Ressources ne change pas les règles DEC-029 de reprise.
Le mainteneur a ensuite accepté les choix ci-dessus (DEC-034) ; ni la description ni un avis
d'outil ne valent essai d'une interface.

**Relecture de cohérence du 27 décembre 2026,** avant publication : `ela-exigences` et `ela-accessibilite`.
Corrigé : liste des
confirmations alignée sur les règles acceptées, cibles des raccourcis précisées.

- **`UI-001-F02` :** composants de liens, boutons, menu et repères ; disposition, cibles,
  contraste, focus visible, reflow et contrôle de la barre inférieure avec clavier virtuel.
  Définir les cartes de modules adaptées au petit écran demandées par le cahier §5.2.
  Tester le texte agrandi et le zoom, pas seulement un rendu à largeur normale.
- **`UI-001-F03` :** attente, page absente, catalogue et progression illisibles ; garder
  la navigation utilisable quand ses données sont présentes, sans inventer de destinations.
- **Premier lot de code (DEC-059, DEC-060) / CORE-001 :** prouver la conservation d'origine sans URL ni
  progression, y compris dans la fenêtre installée. Avec le menu du navigateur, vérifier la limite acceptée.
  Restaurer les focus selon F01.
- **`EDU-001` / `PROJ-001` :** ordre publié, rattachements et place des projets restent la
  source des liens ; les raccourcis ne deviennent pas une seconde liste à maintenir.

**Suite :** `UI-001-F02`, composants et focus.

## Sources de conception

Documentation consultée le 27 décembre 2026 ; pas d'essai de navigateur ou d'aide technique.

- [WAI, navigation repliable](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/) :
  une liste de liens n'est pas un menu applicatif ; l'exemple n'est pas un composant prêt à publier.
- [WAI, reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow) et
  [focus non masqué](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum) :
  vérifier les espaces réellement disponibles, notamment avec agrandissement et barres.
