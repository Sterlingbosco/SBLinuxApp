# OSS-001-F01 — Savoir ce que l'on peut publier, et le créditer

**Règles acceptées, non développées.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §§17 et 18](../Cahier_de_charge.md) ·
[Licence du projet](../../LICENSE) · [Ressources et versions](EDU-001-ressources.md) ·
[Illustrations](UI-001-illustrations-mouvement.md).

**OSS-001-US01.** En tant que contributeur, je veux savoir si je peux mettre un texte, une image ou un
bout de code dans un cours, pour ne pas publier ce qui appartient à quelqu'un d'autre.

**OSS-001-US02.** En tant que lecteur, je veux voir d'où vient un élément et sous quelle licence, pour
le réutiliser correctement.

**Prérequis.** Aucun pour le lecteur. Le contributeur connaît la source exacte de ce qu'il propose.
**Déclencheur.** Proposer un contenu, ou lire un crédit sur le site.
**Données.** La licence du projet, la fiche de chaque élément repris et le texte de sa licence.

**Périmètre.** Ce que le projet accepte, le crédit affiché, les citations, les messages d'outils et les
marques. Une PR est une proposition de modification du dépôt. Sa revue relève de `OSS-001-F02`, le guide
de contribution de `OSS-001-F03`.

> Ces règles sont celles du projet. Elles sont volontairement simples et prudentes. Ce n'est pas un
> avis juridique : la loi change selon les pays.

## Un exemple

Lina prépare la leçon sur les bus. Elle trouve un beau schéma sur le blog d'un ingénieur.

1. **Le blog n'indique aucune licence.** Sans licence, rien ne l'autorise à reprendre le schéma. Lina ne
   le copie pas et ne le redessine pas trait pour trait.
2. **Elle peut faire son propre dessin.** Elle ferme la page, part de ce qu'elle a compris et de la
   documentation officielle, puis choisit son exemple. Ce dessin est original : il passe sous MIT.
3. **Elle peut mettre un lien** vers le blog. Un lien ne copie rien.
4. **Elle trouve ensuite une photo de carte sous CC BY 4.0.** Elle peut la reprendre : elle remplit la
   fiche de l'élément, et le crédit s'affiche sous la photo.

## La licence du projet

- **Une seule licence pour les créations du projet : MIT** (DEC-004). Elle couvre le code, les textes,
  les schémas, les exercices et leurs corrigés.
- **Ce que le lecteur peut faire :** copier, modifier et redistribuer, même pour vendre, en gardant la
  mention de copyright et le texte de la licence.
- **Ce que le contributeur accepte :** publier sa création sous MIT. Il garde ses droits d'auteur et
  confirme qu'il peut la publier, y compris vis-à-vis de son employeur ou de son école. GitHub
  prévoit déjà cette règle pour un dépôt qui affiche une licence ; aucun contrat à signer en plus.
- **Il répond de ce qu'il propose,** même s'il s'est aidé d'un assistant. Il vérifie que le texte ou le code
  n'est pas la copie d'une œuvre existante. L'assistant n'est jamais cité comme auteur ;
  les personnes et les sources restent créditées (DEC-005).

## Puis-je reprendre cet élément ?

Reprendre, c'est copier, traduire ou adapter de près, même quelques lignes
([règle déjà acceptée](EDU-001-ressources.md)). Les noms de commandes, d'options, de fichiers ou de
propriétés ne sont pas des reprises : un cours sur Linux doit les employer.

| Licence de l'élément | Réponse | Pourquoi |
| --- | --- | --- |
| MIT, BSD à 2 ou 3 clauses, Apache 2.0, CC BY, CC0 ; OFL pour une police | **Oui,** avec sa fiche et ses conditions | Elles permettent de copier et de modifier, sous des conditions simples. |
| CC BY-SA, GPL, LGPL ou autre licence libre | **Demander d'abord au mainteneur** | Une version modifiée doit souvent garder la même licence, et la GPL peut obliger à fournir le code source. L'élément doit rester dans un fichier à part, avec sa licence. |
| Usage commercial interdit (NC) ou partage d'une version modifiée interdit (ND) | **Non,** sauf accord écrit de l'auteur | Un lecteur croirait pouvoir tout réutiliser comme le reste du site. |
| Licence absente, inconnue ou impossible à vérifier | **Non,** sauf accord écrit de l'auteur | Rien n'autorise la copie. Mettre un lien si le document est public et accessible légalement. |
| Document confidentiel | **Non, jamais** | Ni repris, ni lié. |

**Lire les sigles :** BY, citer l'auteur ; SA, partager sous la même licence ; NC, pas d'usage commercial ;
ND, pas de partage d'une version modifiée ; CC0, l'auteur renonce à ses droits autant que la loi le permet ;
OFL, licence de polices.

- **Vérifier la licence de l'élément lui-même,** dans sa version, pas celle du site qui l'héberge. Une
  documentation libre peut contenir une photo qui ne l'est pas.
- **Plusieurs licences au choix :** retenir celle qui figure dans la première ligne et le noter.
  Exemple : le fichier `gpio.h` cité par le [projet 2](PROJ-001-device-tree.md) est proposé sous
  « GPL-2.0 ou BSD à 2 clauses ». Le site n'en montre que le nom ; s'il fournissait un jour le fichier,
  il le ferait sous BSD.
- **Accord du mainteneur :** il suffit seulement pour la deuxième ligne, celle des licences libres. S'il
  propose lui-même l'élément, il écrit sa raison dans la PR.
- **Accord écrit de l'auteur, ou de celui qui détient les droits :** nécessaire pour NC, ND ou une licence
  absente, en plus de l'accord du mainteneur. Il doit couvrir la publication dans un dépôt public, la
  modification et la réutilisation par les lecteurs. Un accord limité au site ne suffit pas.
- **Trace :** la PR note la date, l'usage et le nom public ou l'organisme, avec son consentement. L'accord
  original reste chez la personne qui l'a obtenu, hors du dépôt : ni adresse, ni message privé.
- **Police sous OFL :** même modifiée, elle reste sous OFL et ne se vend pas seule. Si son nom est
  réservé, une version modifiée doit en changer ; le vérifier aussi avant de l'alléger ou de la convertir.
- **Bibliothèques, polices et icônes :** mêmes règles et mêmes accords que pour un contenu.

Au 27 décembre 2026, le dépôt ne contient aucune image, police ou bibliothèque de tiers. Sa seule image, la
[planche visuelle](../03_UX_UI/planche-visuelle.svg), est une création du projet, sous MIT. Le
projet 2 montre aussi deux messages d'outil, traités à part plus bas.

## Le crédit d'un élément repris

### La fiche

| Information | Obligatoire | Exemple inventé |
| --- | --- | --- |
| Titre | Oui ; « sans titre » s'il n'en a pas | Carte vue de dessus |
| Auteur ou organisme, tel qu'il demande à être cité | Oui ; « nom retiré à sa demande » s'il l'a demandé | Atelier Exemple |
| Mentions d'origine : copyright, garanties, fichier `NOTICE` | Si elles existent | © 2025 Atelier Exemple |
| Adresse de l'élément et version ou date de consultation | Oui ; « lien retiré à la demande de l'auteur » s'il l'a demandé | `https://exemple.invalid/carte`, consultée le 27 décembre 2026 |
| Licence, avec sa version, et lien vers son texte | Oui | CC BY 4.0 |
| Modifications | Oui, même « aucune » | Recadrée, légendes traduites |
| Accord particulier | S'il y en a un | — |

### Ce que voit le lecteur

Le crédit est un texte visible, juste après l'élément, avant la suite du cours :

> **Crédit.** « Carte vue de dessus », Atelier Exemple, © 2025. Original consulté le 27 décembre 2026.
> Licence CC BY 4.0. Image recadrée, légendes traduites.

Le titre mène à l'original et le nom de la licence à son texte. Ces liens suivent les règles des autres
liens externes. Le crédit n'est ni dans une bulle, ni seulement dans l'image. Il ne laisse jamais
croire que l'auteur approuve le site.

**Le crédit suit l'élément.** Il apparaît aussi hors ligne et partout où l'élément est repris.

### Le texte des licences

Un crédit ne suffit pas toujours. MIT, BSD, Apache et OFL demandent de joindre leur texte et les mentions
de copyright ; Apache demande aussi de garder le fichier `NOTICE`, un
fichier de mentions livré avec certains logiciels, et de signaler les
fichiers modifiés.

- **Dans le dépôt :** le texte complet de chaque licence utilisée est gardé, une fois.
- **Sur le site :** une page « Crédits et licences » réunit la licence MIT du projet, tous les éléments
  repris et les bibliothèques livrées au navigateur, avec leurs mentions et leurs textes. Un lien en
  bas de chaque page y mène.
- **« Vos données », sur la même page dès le lancement (DEC-056) :** ce que le site garde sur l'appareil, y
  compris la petite note laissée entre deux pages (DEC-060), et le fait que GitHub enregistre l'adresse réseau des
  visiteurs.
- **La partie des crédits est préparée à partir des fiches.** Personne ne la recopie à la main.
- **Deux pages différentes :** « Ressources » liste ce vers quoi le site renvoie ; « Crédits et licences »,
  ce qu'il reprend ou livre.

## Citer quelques mots

La règle normale : expliquer avec ses propres mots et mettre un lien. Une citation sert seulement quand
**les mots exacts comptent**, par exemple pour commenter une définition ambiguë d'une norme.

Une citation est acceptée si toutes ces conditions sont réunies :

- le document est déjà public, et légalement ;
- trois phrases au plus, entre guillemets, sans en changer le sens ;
- le cours commente ces mots tout de suite après ;
- auteur ou organisme, titre, version ou date de consultation, et lien sont affichés à côté ;
- si elle est en anglais, l'original est montré, suivi de « traduction du projet ».

Une citation n'a besoin ni de fiche, ni de licence. Pas de citation pour une image, un schéma, un
tableau entier ou du code : c'est une reprise. Plusieurs citations du même document qui, mises bout à
bout, le remplacent sont refusées.

La limite de trois phrases est un choix du projet, pas un seuil légal. La convention de Berne parle
d'une longueur justifiée par le but, d'usages honnêtes, de la source et du nom de l'auteur. Chaque pays
a ses règles.

## Montrer le message d'un outil

Le projet 2 montre deux messages de `dtc`. **Le projet l'accepte,** aux conditions suivantes :

- le message vient d'un essai réel, fait sur un fichier du projet, et reste court ;
- la page donne le nom et la version de l'outil, et dit ce qui a été retiré ou coupé ;
- aucun nom de personne, de machine ou de dossier personnel n'y figure ;
- un message simulé est présenté comme simulé, jamais comme un vrai.

Pourquoi : la licence de `dtc`, la GPL, ne couvre ce qu'affiche un programme que si le résultat contient
lui-même une partie de ce programme. Deux courts messages sur notre propre fichier ne sont pas traités
ici comme une reprise. **En revanche,** l'aide complète d'une commande, une page de manuel ou un fichier
livré avec l'outil sont des textes d'auteur : les règles de reprise s'appliquent.

## Les noms et les marques

- **Nommer un produit pour en parler est normal.** Pas de logo, y compris Tux, sans avoir vérifié ses
  conditions. Jamais « officiel », « certifié » ou « partenaire » sans accord.
- **Phrase de la page « Crédits et licences »,** dans l'esprit de celle des
  [Ressources](EDU-001-ressources.md) : « Les marques citées appartiennent à leurs propriétaires. Ce
  site n'est ni affilié à ces organismes, ni approuvé par eux. »
- **Mention demandée pour Linux.** La Linux Foundation demande d'écrire « Linux® » à la première
  apparition bien visible, puis une phrase. Le ® est placé sur l'accueil à la première visite (DEC-058), puis
  sur la page « Crédits et
  licences », avec ce texte : « Linux® est une marque déposée de Linus Torvalds aux États-Unis et dans
  d'autres pays. »

### Le nom « Embedded Linux Academy » : à régler avant la mise en ligne

« Linux » est une marque. La Linux Foundation demande une sous-licence, c'est-à-dire une autorisation
d'employer la marque, à qui la met dans le nom de son propre produit ou service. Elle est gratuite. Elle
pose trois questions ; il en faut une si les trois réponses sont « oui ».

| Question | Pour ce projet |
| --- | --- |
| Le nom sert-il de marque, c'est-à-dire à reconnaître le site ? | Probablement oui. Un nom non déposé ou un site gratuit peuvent aussi être concernés. |
| Contient-il « Linux » ? | Oui. |
| Désigne-t-il un produit ou un service lié au logiciel ? | Probablement oui : la définition comprend les services qui documentent des systèmes informatiques ou en facilitent l'usage. |

**Conclusion provisoire :** une sous-licence semble nécessaire. Seule la Linux Foundation peut le
confirmer, et seul le mainteneur peut faire la demande, car il s'engage en son nom. Trois possibilités,
dont la première est retenue (DEC-042) :

1. poser la question ou demander la sous-licence avant la mise en ligne ;
2. choisir un nom sans « Linux » ;
3. accepter le risque, par une décision notée, de devoir changer de nom et d'adresse après le lancement.

Ce choix est lié à celui du [domaine](CORE-001-adresses.md) : mieux vaut régler le nom avant d'acheter
une adresse qui le contient. Si une sous-licence est accordée, la phrase affichée sera celle qu'elle
impose.

## Contrôler avant publication

**Refus automatique,** en nommant l'élément, si :

- une information obligatoire de la fiche manque, ou si un lien n'est pas en `https` ;
- la licence n'est ni dans la première ligne du tableau, ni accompagnée du bon accord : celui du mainteneur
  pour une licence libre, celui de l'auteur et du mainteneur pour les autres ;
- le texte d'une licence utilisée manque ;
- une bibliothèque livrée au navigateur n'a pas de licence identifiée.

**Relecture humaine :** repérer un élément non déclaré, juger si un dessin est trop proche d'un autre,
vérifier qu'une citation est justifiée et que l'auteur avait le droit de choisir cette licence. Un
contrôle automatique ne prouve rien de cela.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| L'original a disparu | L'élément reste, avec sa fiche et la date de consultation. L'adresse morte n'est plus un lien. Si la licence ne peut plus être vérifiée et n'avait pas été notée, retirer l'élément. |
| L'auteur change de licence | Vérifier si celle de la copie utilisée reste valable, comme pour les licences Creative Commons. La fiche garde la version et la date. |
| Une personne dit que l'élément lui appartient | Publier sans attendre une version sans l'élément, le temps de vérifier. Noter la date, l'élément et la décision, sans donnée privée. Une ancienne copie hors ligne part au nettoyage prévu par [CORE-001-F04](CORE-001-mise-a-jour.md). L'historique Git garde l'ancien fichier : le mainteneur décide s'il faut aller plus loin. |
| Un auteur demande à ne plus être nommé | Si sa licence le prévoit, retirer ce qu'il demande, lien compris, dans la mesure du possible. Garder la licence et les modifications. La fiche note « nom retiré à sa demande ». |
| L'élément retiré était nécessaire à une leçon | Le remplacer ou suspendre la leçon. Les réussites déjà obtenues restent. |
| Image absente ou site hors ligne | Le crédit reste lisible avec la description. Les liens externes demandent une connexion. |
| Petit écran, clavier, lecteur d'écran | Crédit en texte, sans défilement horizontal, lu après la description. Liens atteignables et compréhensibles hors contexte. |

## Traçabilité et recette future

`OSS-001` → `OSS-001-F01` → `OSS-001-US01` (T01, T04, T05, T06) et `OSS-001-US02` (T02, T03). Critère de
la WBS : les sources externes restent créditées. **Aucun de ces cas n'est encore développé ni exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| OSS-001-T01 : décrire un élément repris | TEST-OSS-001-01 | Photo CC BY 4.0 avec fiche complète → contrôler → acceptée. Retirer une information obligatoire à la fois → refus qui nomme la photo et l'information. Lien en `http` → refus. Nom ou lien retiré à la demande de l'auteur et noté → acceptée. |
| OSS-001-T01 | TEST-OSS-001-02 | Éléments MIT, CC0, « GPL-2.0 ou BSD » avec BSD retenue → contrôler → acceptés. CC BY-SA → refusé, puis accepté avec l'accord du mainteneur. CC BY-NC, CC BY-ND, sans licence → refusés, même avec ce seul accord ; acceptés s'il s'ajoute à l'accord écrit de l'auteur couvrant dépôt, modification et réutilisation. |
| OSS-001-T02 : afficher le crédit | TEST-OSS-001-03 | Leçon avec une photo recadrée → ouvrir → titre, auteur, version ou date, licence et modification visibles juste après, liens vers l'original et la licence. Même photo dans une autre leçon → même crédit. |
| OSS-001-T02 | TEST-OSS-001-04 | Même leçon gardée hors ligne, puis image refusée → crédit et description lisibles. |
| OSS-001-T02 | TEST-OSS-001-05 | 360 px, texte agrandi, clavier et lecteur d'écran → crédit lu après la description, liens nommés, aucun défilement horizontal. |
| OSS-001-T03 : réunir crédits et licences | TEST-OSS-001-06 | Un élément Apache 2.0 avec `NOTICE` et une bibliothèque MIT → préparer le site → page « Crédits et licences » avec mentions, `NOTICE` et textes. Retirer un texte de licence, puis la licence déclarée de la bibliothèque → deux refus. |
| OSS-001-T03 | TEST-OSS-001-07 | Site publié → bas de l'accueil, d'une leçon et d'un projet → lien vers la page ; licence MIT du projet et phrases sur les marques présentes ; « Linux® » sur l'accueil à la première visite ; aucun logo de tiers non déclaré. |
| OSS-001-T04 : relire une citation | TEST-OSS-001-08 | Deux phrases commentées, avec source → acceptées. Quatre phrases, schéma, extrait de code ou citation sans commentaire → refus à la relecture. |
| OSS-001-T04 | TEST-OSS-001-09 | Projet 2 → relire les messages de `dtc` → outil, version et coupures indiqués, aucun chemin personnel. Aide complète d'une commande collée dans un cours → traitée comme une reprise. |
| OSS-001-T05 : retirer un élément contesté | TEST-OSS-001-10 | Leçon déjà réussie contenant l'élément → le retirer et publier → élément et crédit absents de la nouvelle version ; ancienne copie hors ligne retirée au nettoyage de CORE-001-F04 ; réussite et points inchangés. |
| OSS-001-T06 : régler le nom et les marques | TEST-OSS-001-11 | Avant la mise en ligne → réponse de la Linux Foundation, sous-licence, nouveau nom ou risque accepté, noté par le mainteneur. Sans décision notée → pas de mise en ligne. |

## Outils de fabrication (DEC-059)

Des outils sous LGPL (sharp) ou MPL (lightningcss) sont acceptés **pour fabriquer le site seulement**. Ils ne
sont ni modifiés, ni copiés dans le dépôt, ni envoyés à l'élève. Si une partie devait arriver dans le navigateur,
la règle du tableau ci-dessus s'appliquerait : demander d'abord au mainteneur.

## Décisions

**Déjà fixé :** licence MIT, sans seconde licence pour les contenus originaux (DEC-004) ; outils jamais
auteurs (DEC-005) ; renvoyer plutôt que reprendre et crédit à côté de l'élément (EDU-001-F03,
accepté par DEC-029).

**Hypothèse :** très peu d'éléments repris au lancement ; les cours et schémas sont originaux.

**Accepté ensuite (DEC-042) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Trois réponses selon la licence : oui, demander, non | Un contributeur décide vite, sans être juriste. | Examiner chaque élément au cas par cas. |
| CC BY-SA et GPL sur accord du mainteneur ; NC et ND refusées sans accord écrit de l'auteur | Le lecteur peut réutiliser le site sans piège caché. | Tout accepter si le crédit est affiché. |
| Citation de trois phrases au plus, toujours commentée | Règle facile à vérifier. | Aucune citation, ou aucune limite chiffrée. |
| Courts messages d'outils permis, avec nom et version | L'élève voit de vrais messages. | Les réécrire tous. |
| Licence absente, NC ou ND : accord écrit de l'auteur, valable aussi pour les lecteurs | Le site ne promet pas plus que ce qui est permis. | Admettre un accord limité au site, signalé dans le crédit. |
| Élément contesté retiré pendant la vérification | Respecter les droits d'abord ; la remise en place reste possible. | Le laisser jusqu'à la conclusion. |
| Page « Crédits et licences » avec un lien en bas de chaque page, **ce qui complète DEC-030, DEC-032 et DEC-034** (adresse, hors-ligne, accès) | Un seul endroit pour les textes obligatoires. | Tout écrire dans chaque leçon. |
| Question du nom réglée avant la mise en ligne, en contactant la Linux Foundation | Éviter de changer de nom et d'adresse après coup. | Choisir un autre nom, ou accepter le risque. |

## Revue spécialisée

Profils consultés en lecture seule sur le texte complet : `ela-licences`, `ela-gouvernance`,
`ela-exigences`, `ela-ressources`. Aucun point bloquant. Corrections reprises :

- accord du mainteneur distingué de l'accord de l'auteur ; accord limité au site refusé ;
- conditions de l'OFL, de la GPL et des mentions d'origine complétées ;
- retrait d'un élément contesté sans attendre, en accord avec les règles hors ligne ;
- version ou date dans le crédit ; retrait d'un nom prévu ; sigles expliqués ;
- choix du nom laissé entier au mainteneur ; règles sans test couvertes.

Contre-relecture par `ela-licences`, `ela-gouvernance` et `ela-exigences` : conforme sur le fond ; les
dernières contradictions de texte signalées sont corrigées.

Le mainteneur a ensuite accepté les choix ci-dessus (DEC-042). Ces avis ne valent ni validation humaine, ni
avis juridique.

## Passation

- **Mainteneur :** contacter la Linux Foundation avant la mise en ligne, puis noter sa réponse. Un autre
  nom ou un risque accepté reste possible selon cette réponse.
- **`OSS-001-F02` :** ligne « création originale ou élément déclaré » dans le modèle de PR ; où noter un
  accord ; par où signaler un élément contesté.
- **`OSS-001-F03` :** résumé de ces règles et de l'exemple dans le guide de contribution ; décider si la
  mention de copyright du projet cite aussi les autres contributeurs.
- **`OSS-001-F04` :** signaler retraits d'éléments et changements de licence dans les notes de
  livraison.
- **DEC-061 :** le paquet `yaml` (licence ISC) sert à la fabrication ; il n'est pas livré au navigateur. Les droits d'une
  figure sont écrits dans sa fiche de `licences/`.
- **`OPS-001-F03` :** contrôles automatiques et inventaire des bibliothèques.
- **`UI-001` / `CORE-001` :** adresse, lien de bas de page et présence hors ligne de « Crédits et
  licences ».
- **`PROJ-001` :** le fichier que l'élève peut copier vient du projet ; dire simplement qu'il est sous
  MIT.
- **Architecture (DEC-059) :** forme et emplacement des fiches et des textes de licence.

**Suite :** `OSS-001-F02`, issues, PR et revue.

## Sources

Consultées le 27 décembre 2026.

- [Conditions d'utilisation de
  GitHub](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service), section D.6 :
  une contribution suit la licence du dépôt.
- GitHub, [absence de licence](https://choosealicense.com/no-permission/) : pas d'autorisation de
  copier.
- Creative Commons, [bonnes pratiques de
  crédit](https://wiki.creativecommons.org/wiki/Recommended_practices_for_attribution), [CC BY
  4.0](https://creativecommons.org/licenses/by/4.0/legalcode.fr) et [CC BY-SA
  4.0](https://creativecommons.org/licenses/by-sa/4.0/legalcode.fr) : crédit, modifications, partage
  sous la même licence.
- [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt), section 4 : licence, modifications et
  `NOTICE`.
- [OFL](https://openfontlicense.org/open-font-license-official-text/) : licence des polices.
- [Convention de Berne](https://www.wipo.int/wipolex/en/text/283698), article 10 : citations.
- [GPL version 2 fournie avec `dtc` 1.8.1](https://github.com/dgibson/dtc/blob/v1.8.1/GPL), section 0 :
  résultat d'un programme.
- [`gpio.h` de Linux 6.12](https://github.com/torvalds/linux/blob/v6.12/include/dt-bindings/gpio/gpio.h)
  : deux licences au choix.
- Linux Foundation, [la marque Linux](https://www.linuxfoundation.org/legal/the-linux-mark) : mention,
  sous-licence et questions.
