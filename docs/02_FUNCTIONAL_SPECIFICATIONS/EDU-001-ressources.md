# EDU-001-F03 — Aller à la source, dans la bonne version

**Règles acceptées, non développées · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§9.1 et 17](../Cahier_de_charge.md) · [Catalogue](EDU-001-catalogue.md) ·
[Format de leçon](EDU-002-lecon.md) · [Recherche](EDU-003-recherche.md).

**EDU-001-US02.** En tant qu'apprenant, je veux ouvrir la documentation officielle qui correspond à
ma leçon, en sachant quelle version elle décrit, pour vérifier ou approfondir sans me perdre.

**Périmètre.** Ce lot fixe la bibliothèque de ressources, la façon de citer une source dans une leçon
ou un projet, le choix des versions et l'entretien des liens. Le site renvoie vers ces documents ; il
ne les héberge pas.

## Exemple

À la fin de la leçon « Du capteur à l'écran », l'élève lit :

> **Pour aller à la source**
> - *Naming and data format standards for sysfs files*, Linux 6.12, en anglais (site externe, nouvel
>   onglet). Où trouver l'unité des températures.

Il ouvre la page et y retrouve ce que dit la leçon : le lien vise la version 6.12, celle que
l'auteur a lue, et non la dernière parue.

## Ressource et source

- Une **ressource** est une documentation entière, comme celle du noyau Linux. Elle a une fiche dans
  la page « Ressources ».
- Une **source** est la page précise qu'une leçon ou un projet cite. Elle appartient à une ressource.

| Fiche d'une ressource | Obligatoire | Règle |
| --- | --- | --- |
| Identifiant | Oui | Stable, jamais réutilisé. Attribué quand la fiche est rédigée. |
| Titre et organisme | Oui | Le titre d'usage, puis qui publie. |
| Nature | Oui | Officielle ou non. Affichée si elle ne l'est pas. |
| Sujet | Oui | Une phrase en français : ce que l'on y trouve et quand l'ouvrir. |
| Langue | Oui | Affichée. |
| Accès | Oui | Libre, compte demandé, payant ou « selon le document ». Affiché s'il n'est pas libre. |
| Version des cours | Oui | Celle que les leçons utilisent ; sinon « non figée », ou « selon le document » si la fiche réunit plusieurs manuels. Chaque source porte alors la version ou la date du sien. |
| Adresse | Oui | En `https`, vers la version des cours. |
| Adresse de la dernière version | Non | Pour un élève dont le système est plus récent. |
| Famille du cahier | Si elle en couvre une | L'une des huit du §9.1. |
| Dernière vérification | Oui | Date à laquelle une personne a ouvert l'adresse. |
| Titre et adresse constatés | Oui | Relevés ce jour-là, sans être affichés. Si la page n'a pas de titre lisible, la fiche le note. Ils servent au contrôle mensuel. |

| Source citée | Obligatoire | Règle |
| --- | --- | --- |
| Ressource | Oui | Une fiche existante. |
| Titre et adresse de la page | Oui | La page précise, pas l'accueil de la documentation. Le titre est celui d'origine, dans sa langue. |
| Ce qu'elle apporte | Oui | Une courte phrase en français. |
| Version, ou date de consultation | Oui | Celle qui a été lue. Affichée. |
| Raison d'une autre version | Si elle diffère de la référence | Une phrase, affichée avec la source. |
| Accès | S'il diffère de la fiche, ou si elle dit « selon le document » | Libre, compte demandé ou payant. Affiché s'il n'est pas libre. |
| Dernière vérification, titre et adresse constatés | Oui | Comme pour une fiche. |

- **Documentation officielle d'abord.** Un support de formation ou un article ne sert de source que
  si aucun document officiel ne répond, et la fiche le dit.
- **Accès libre d'abord.** Une source se lit sans compte, sans paiement et sans accord de
  confidentialité. Si aucun document libre ne répond, le lien dit « compte demandé » ou « payant ».
  Jamais de document confidentiel, ni de lien vers une copie non autorisée.
- **La leçon se comprend sans ouvrir ses sources.** Elles servent à vérifier et à approfondir.
- **Rien à gagner.** Ouvrir une ressource ne rapporte rien et n'est pas enregistré par le site.

### Renvoyer ou reprendre

- **Renvoyer n'est pas reprendre.** Une source est un lien, avec son titre et sa version. Le texte
  des leçons est original : lire une page, puis expliquer avec ses propres mots et ses propres
  exemples.
- **Copier, traduire ou adapter de près, c'est reprendre,** même quelques lignes, un exemple de code
  ou un schéma redessiné. Avant de publier, une personne vérifie que la licence de ce document précis
  le permet et en suit les conditions. Le crédit est affiché à côté de l'élément : auteur ou
  organisme, titre, version, lien, licence et modifications. L'élément garde sa licence et ne passe
  pas sous MIT (DEC-004).
- **Licence absente, inconnue ou incompatible : ne pas reprendre.** Mettre un lien, ou demander
  l'accord écrit de l'ayant droit. Une courte citation suit les
  règles de [OSS-001-F01](OSS-001-licence-attribution.md) (DEC-042).
- **Leçons 21 et 31.** Elles montrent une option Kconfig, une ligne Kbuild et un *binding*. Comme dans le
  [projet 2](PROJ-001-device-tree.md), ces textes sont écrits pour le cours, pas copiés du noyau.
- **Messages d'un outil.** Le projet 2 montre deux messages de `dtc`, obtenus par l'auteur, avec le
  nom et la version de l'outil. C'est accepté, aux conditions de
  [OSS-001-F01](OSS-001-licence-attribution.md) (DEC-042).

## Choisir et changer de version

1. **Une version de référence par ressource,** la même pour tout le site. Exemple : Linux 6.12.
2. **Une adresse liée à cette version.** Si l'éditeur ne publie que la dernière, la fiche porte
   « version non figée » et la source, sa date de consultation. Même une adresse de version peut
   recevoir des corrections : la date de vérification reste utile.
3. **Une leçon peut citer une autre version,** par exemple pour montrer ce qui a changé. Elle dit
   alors pourquoi.
4. **Changer la version de référence est un travail, pas un réglage.** Le contrôle avant publication
   liste les leçons, projets et notions concernés, « à relire ». Chacun est relu, puis passe à la nouvelle version.
   D'ici là, une leçon ou un projet garde et affiche l'ancienne : l'élève lit la version qui a servi à
   l'auteur. Pour une notion, elle reste notée, sans être affichée (DEC-028).
5. **Les acquis restent.** Changer une source ne retire aucune réussite. Si le contenu d'une leçon
   change aussi, les règles de [EDU-002-F05](EDU-002-reussite.md) s'appliquent.

**Quand revoir une version ?** Deux fois par an, et dès que l'éditeur annonce la fin de son suivi. La
revue fait aussi le point sur ce qui reste « à relire ». Une version ancienne n'est pas fausse : elle
reste la bonne pour les leçons qui la citent.

## La page « Ressources »

- **Accès.** Depuis la page des parcours et par la recherche. Chaque fiche a son adresse.
- **Deux groupes.** « Utilisées dans les cours », puis « Pour aller plus loin » : ces dernières sont
  demandées par le cahier, mais aucune leçon du lancement ne les cite.
- **Chaque fiche** montre titre, organisme, sujet, langue et version, le lien vers la version des
  cours, celui vers la dernière version s'il existe, puis les leçons et projets qui la citent.
- **« Reprendre ».** Une leçon ouverte depuis cette page compte, sauf si la fiche a été ouverte depuis
  une recherche lancée dans une leçon ou une étape (DEC-027).
- **Pas de filtre :** quatorze fiches se lisent d'un coup d'œil.
- **Noms et marques.** Les noms servent seulement à désigner la documentation. Aucun logo sans
  vérifier les conditions de son propriétaire. En bas de page : « Ces documents appartiennent à leurs
  auteurs et gardent leurs licences. Les marques citées appartiennent à leurs propriétaires. Ce site
  n'est ni affilié à ces organismes, ni approuvé par eux. »

### Ressources du lancement

Le 27 décembre 2026, un outil a obtenu une réponse de toutes les adresses de DEC-029, sauf celle des manuels
GNU, injoignable depuis le poste utilisé ; celle d'Arm a ensuite refusé la lecture automatique. **Une
personne doit encore les ouvrir** avant publication : cette date ne vaut pas « dernière
vérification ». Les manuels systemd, ajoutés par DEC-062, ont été lus par un outil le 31 décembre 2026 (version affichée :
systemd 263). Toutes sont à présenter comme étant en anglais, ce qui reste à confirmer pour Bootlin. Le groupe est provisoire : il suivra les sources des leçons.

| Ressource · organisme | Ce que l'on y trouve | Version des cours | Groupe prévu |
| --- | --- | --- | --- |
| [Documentation du noyau Linux](https://docs.kernel.org/6.12/) · projet du noyau Linux | Fonctionnement et réglages du noyau, description des pilotes. | 6.12 | Cours |
| [Guide de l'API des pilotes](https://docs.kernel.org/6.12/driver-api/index.html) · projet du noyau Linux | Écrire un pilote : modèle, bus, GPIO, interruptions. | 6.12 | Cours |
| [Pages de manuel Linux](https://man7.org/linux/man-pages/) · projet Linux man-pages, publié par man7.org | Appels système, fichiers et bibliothèque C. | Non figée | Cours |
| [Manuels systemd](https://www.freedesktop.org/software/systemd/man/263/) · projet systemd, publié par freedesktop.org | Système d'init, services et journal. | 263 | Cours |
| [Manuels GNU](https://www.gnu.org/manual/) · projet GNU | Commandes de base, recherche dans les fichiers et shell Bash. | Selon le document | Cours |
| [Devicetree Specification](https://github.com/devicetree-org/devicetree-specification/releases/tag/v0.4) · devicetree.org | Syntaxe et propriétés standard d'un Device Tree. | 0.4 | Cours |
| [Documentation U-Boot](https://docs.u-boot-project.org/en/v2024.10/) · projet U-Boot | Démarrage d'une carte, variables et commandes du bootloader. | 2024.10 | Cours |
| [Manuel GCC](https://gcc.gnu.org/onlinedocs/gcc-14.2.0/gcc/) · projet GNU | Options du compilateur, dont celles de la compilation croisée. | 14.2.0 | Cours |
| [Manuel Buildroot](https://buildroot.org/downloads/manual/manual.html) · projet Buildroot | Construire un petit système Linux complet. | Non figée | Plus loin |
| [Documentation Yocto Project](https://docs.yoctoproject.org/5.0/) · Yocto Project | Construire et maintenir une distribution sur mesure. | 5.0 | Plus loin |
| [Documentation GDB](https://sourceware.org/gdb/documentation/) · projet GNU | Suivre un programme pas à pas, sur place ou à distance. | Non figée | Plus loin |
| [BusyBox](https://busybox.net/) · projet BusyBox | Commandes Linux réunies dans un seul petit programme. | Non figée | Plus loin |
| [Documentation Arm](https://support.arm.com/documentation) · Arm | Manuels des processeurs et de leurs composants. Accès sans compte à vérifier. | Selon le document | Plus loin |
| [Supports de formation Bootlin](https://bootlin.com/docs/) · Bootlin, entreprise de formation et de services | Cours complets de Linux embarqué. Ce n'est pas une documentation officielle. | Non figée | Plus loin |

- Elles couvrent les huit familles du §9.1 et les dix références du §17 du cahier. D'autres
  s'ajouteront si une leçon en a besoin.
- **Noyau et guide des pilotes.** Le guide fait partie de la documentation du noyau ; il a sa fiche
  parce que le cahier le demande. Une page sous `driver-api/` relève du guide, les autres et le code
  source, de la première fiche. Les deux changent de version ensemble.
- **Pages de manuel.** Une page lue sur man7.org relève de cette fiche. Si elle vient d'un autre
  projet, comme Bash, la source nomme ce projet et sa version.
- **Familles du §9.1.** Noyau : documentation du noyau ; U-Boot, Buildroot, Yocto, GCC et ARM : la
  fiche du même nom ; Device Tree : Devicetree Specification ; pilotes : guide de l'API des pilotes.

**Deux adresses du cahier ont déjà changé.** `docs.u-boot.org` renvoie vers
`docs.u-boot-project.org`, que cite aussi le README de U-Boot et qui publie la version 2024.10.
`developer.arm.com/documentation` renvoie vers `support.arm.com`. Le cahier n'est pas modifié ; cette
page fait foi pour le site.

## Entretenir les liens

| Constat | Ce que fait l'équipe |
| --- | --- |
| La page répond, à la même adresse et avec le titre attendu | Rien. |
| Elle renvoie vers une autre adresse | Une personne vérifie que la nouvelle est bien celle de l'éditeur et que le contenu correspond, puis corrige la fiche. Un domaine abandonné peut être repris par un inconnu. |
| Elle ne répond plus, deux jours de suite | Chercher la même page, dans la même version, chez l'éditeur. Sinon, citer une autre source officielle et relire la leçon. Ne pas déposer de copie dans le dépôt. |
| Elle refuse les outils automatiques | Une personne l'ouvre, à chaque revue de version. |
| Elle répond, mais son titre ou son contenu a changé | Relire la leçon, puis viser une adresse liée à la version si elle existe. |
| Elle mène à un site douteux ou sans rapport | Retirer le lien sans attendre. Titre, version et « Lien retiré, remplacement en cours » restent affichés ; la source ou la fiche est listée « à remplacer ». |

- **Contrôle automatique chaque mois,** hors du site : il ouvre chaque adresse, réessaie le lendemain
  celles qui ont échoué et compare l'adresse d'arrivée et le titre avec ceux de la dernière
  vérification. Il signale toute arrivée hors `https`. Sans titre lisible, un PDF par exemple, seules la
  réponse et l'adresse sont comparées. Un contenu modifié sous le même titre n'est vu qu'au contrôle
  humain. Si le second essai n'a pas lieu, l'échec est signalé « à confirmer ».
- **Il prévient les mainteneurs, sans rien modifier ni bloquer :** un site externe peut être en panne
  un moment. Seul un constat nouveau donne une alerte ; un refus d'outil déjà connu reste dans le
  rapport. Un mainteneur désigné la reçoit et reprend lui-même ce qui est à traiter dans le suivi du
  projet.
- **S'il s'arrête, son silence ne veut pas dire que tout va bien.** Le rapport porte sa date. Un
  mainteneur la vérifie à chaque revue de version et après une pause du projet. Au-delà de 35 jours,
  il relance le contrôle.
- **Contrôle humain** avant de publier une nouvelle adresse et à chaque revue de version.
- **« Signaler un lien »,** en bas de la page « Ressources », ouvre le suivi public du projet sur
  GitHub. Avant le lien : « Il faut un compte GitHub et votre message sera public. N'y écrivez rien de
  personnel. » Le lien peut indiquer la ressource, rien sur l'élève.

### Contrôler avant publication

La publication est refusée, en nommant la ressource, la leçon ou le projet, si :

- un élément obligatoire manque, ou si un identifiant est en double ou réutilisé ;
- une adresse, dernière version comprise, n'est pas en `https`, ou contient un identifiant de
  connexion, un jeton ou un lien de session ;
- une source cite une ressource inconnue, ou n'a ni version ni date de consultation ;
- une leçon ou un projet n'a aucune source ;
- une source cite une autre version que la référence, sans dire pourquoi et sans être « à relire » ;
- un élément repris d'un tiers est déclaré sans auteur ou organisme, titre, version, lien ou licence,
  ou sans dire s'il a été modifié ;
- une famille du §9.1 du cahier n'a plus de ressource.

Ce contrôle lit seulement les fichiers du projet ; il n'ouvre aucune adresse. Une source ou une fiche
dont le lien vient d'être retiré compte encore : elle est listée « à remplacer », sans
refus. Un élément repris mais non déclaré ne peut être repéré que par la relecture humaine.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Hors connexion | Les fiches sont en cache avec le catalogue. « Connexion nécessaire » précède chaque lien externe, « Signaler un lien » compris. |
| Attente | Si elle se prolonge, « Chargement des ressources… » est affiché et annoncé une fois. |
| Liste des ressources illisible | « Les ressources n'ont pas pu être chargées. », avec « Réessayer ». Les leçons restent lisibles, avec leurs propres sources. |
| Lien externe en panne | Le site ne peut pas le savoir. L'élève revient à son onglet ; la leçon se comprend sans ce lien. |
| Fiche retirée ou inconnue | Page « Ressources » complète, avec « Cette ressource n'existe plus. » ou « Cette ressource n'existe pas. » |
| Fiche citée nulle part | « Pas encore citée par une leçon ni un projet. » |

**Vie privée.** Rien n'est chargé depuis un site externe tant que l'élève n'ouvre pas le lien : ni
image, ni aperçu, ni page incluse, ni connexion préparée à l'avance. Le site ouvert ne reçoit pas
l'adresse de la page d'origine et ne peut pas agir sur elle. Comme pour toute visite, il voit
l'adresse réseau de l'élève.

### Clavier, lecteur d'écran et petit écran

- **Lien externe.** Toujours dans un nouvel onglet. Son texte dit le titre, la version ou la date de
  consultation, la langue et « site externe, nouvel onglet ». Une icône seule ne suffit pas.
- **Titre d'origine.** Il garde sa langue, signalée au lecteur d'écran. La phrase en français dit ce
  que l'on y trouve.
- **Deux liens dans une fiche.** Chacun a son texte : « Documentation du noyau Linux, version des
  cours 6.12, en anglais (site externe, nouvel onglet) », puis « Documentation du noyau Linux, dernière
  version, en anglais (site externe, nouvel onglet) ».
- **Dans une leçon,** « Pour aller à la source » est un titre et les sources forment une liste.
- **Page.** Titre de niveau 1 « Ressources », groupes de niveau 2, fiches de niveau 3. En arrivant sur
  une fiche, le focus va à son titre ; sur la page seule, au titre « Ressources ». Un message d'erreur
  ou de fiche absente reçoit le focus et est lu une fois.
- **« Réessayer ».** Réussite : focus sur la fiche demandée, sinon sur « Ressources ». Nouvel échec :
  focus sur le bouton, erreur annoncée une fois.
- **À 360 px,** en « Très grande » : une fiche sous l'autre, sans tableau ni défilement horizontal. Le
  texte d'un lien passe à la ligne. Une adresse n'est jamais affichée à la place d'un titre.

## Effet sur la recherche

Une ressource est trouvée par son titre, son organisme et son sujet (DEC-027). L'essai des
[recherches de référence](EDU-003-recherche.md) a été refait avec ces treize fiches, par le même
script jetable : aucun résultat du tableau ne change. Deux recherches s'y ajoutent, car aucune
définition n'y répond : `buildroot` et `gdb`, dont le premier résultat est la fiche. La fiche des manuels systemd,
ajoutée ensuite (DEC-062), n'a pas été essayée : refaire l'essai avec elle avant la publication.

## Recette future

`EDU-001` → `EDU-001-F03` → `EDU-001-US02`. Critère du cahier (§9.1) : les ressources externes sont
référencées et maintenues. Aucun de ces cas n'est encore développé ni exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| EDU-001-T08 : afficher les ressources | TEST-EDU-001-08 | Clavier, lecteur d'écran, 360 px, « Très grande » → ouvrir « Ressources » depuis les parcours → focus sur le titre, deux groupes, quatorze fiches atteintes par leurs titres. Chercher « buildroot », ouvrir le premier résultat → focus sur sa fiche, « Pas encore citée par une leçon ni un projet ». Fiche avec dernière version → deux liens au texte différent. Page jamais élargie. Accueil, « Ressources », fiche Linux, leçon 9 → « Reprendre » vise la leçon 9. Leçon 10, « Rechercher (nouvel onglet) », fiche Linux, leçon 9 → « Reprendre » vise toujours la leçon 10. |
| EDU-001-T08 | TEST-EDU-001-09 | Leçon témoin, exercice commencé → ouvrir une source → nouvel onglet, page de la version 6.12. Lien lu avec titre, version, langue, « site externe » et « nouvel onglet » ; titre anglais lu en anglais. Revenir → travail intact, focus sur le lien. Source d'une ressource non figée → date de consultation affichée et lue. Source d'une autre version → raison affichée. Ressource non officielle → sa fiche le dit. Source demandant un compte, puis payante → « compte demandé », puis « payant », lu avec le lien. Lien retiré → titre, version et « Lien retiré, remplacement en cours » affichés, sans lien. Élément repris → crédit complet affiché à côté. |
| EDU-001-T08 | TEST-EDU-001-10 | Observer les requêtes → afficher « Ressources », une leçon et un projet → aucune vers un site externe. Ouvrir un lien depuis chacun → le site ouvert ne reçoit pas l'adresse d'origine et n'a pas accès à l'onglet de départ. « Signaler un lien » → avertissement lu avant l'ouverture, nouvel onglet, aucune donnée de l'élève. Trois liens ouverts → ni point, ni donnée enregistrée. |
| EDU-001-T08 | TEST-EDU-001-11 | Catalogue en cache, réseau coupé → fiches lisibles, « Connexion nécessaire » lu avec chaque lien externe. Attente prolongée → annoncée une fois. Liste illisible → focus sur le message, lu une fois ; « Réessayer », nouvel échec → focus sur le bouton, erreur annoncée une fois ; réussite → focus sur la fiche demandée, sinon sur « Ressources ». Fiche retirée, puis inconnue → message propre à chaque cas, focus dessus, liste présente. |
| EDU-001-T09 : contrôler les ressources | TEST-EDU-001-12 | Un défaut à la fois : langue, sujet, nature ou accès absent ; titre de page ou « ce qu'elle apporte » absent ; version et date absentes ; adresse ou dernière version en `http` ; adresse avec identifiant ou jeton ; ressource inconnue ; identifiant en double, puis réutilisé ; leçon, puis projet sans source ; version différente sans raison ; élément repris sans licence, puis sans dire s'il est modifié ; dernière vérification, titre ou adresse constatés absents ; famille « Yocto » retirée → demander la publication → refus nommant la ressource, la leçon ou le projet. Seule source d'une leçon au lien retiré → publication acceptée, source « à remplacer ». Même résultat pour une fiche au lien retiré, et pour un PDF noté sans titre lisible. |
| EDU-001-T09 | TEST-EDU-001-13 | Référence Linux 6.12 citée par deux leçons, un projet et une notion → la changer, relire une seule leçon → publication acceptée ; l'autre leçon, le projet et la notion sont « à relire » ; leçon et projet affichent la version qu'ils citent. Acquis inchangés. |
| EDU-001-T10 : surveiller les adresses | TEST-EDU-001-14 | Site d'essai : page valide, panne d'un seul jour, page absente, redirection, arrivée en `http`, titre changé, page qui refuse les outils → lancer le contrôle deux jours de suite → panne passagère non signalée ; redirection, `http`, titre changé et refus signalés le premier jour, page absente le second ; mainteneur prévenu, aucune fiche modifiée, publication toujours possible. Recommencer sans rien changer → aucune nouvelle alerte. Rapport de plus de 35 jours → arrêt constaté, contrôle relancé. |

## Décisions et hypothèses

**Déjà fixé :** référencer plutôt que recopier et laisser aux tiers leurs conditions (audit §4,
DEC-004) ; ressources trouvées par la recherche (DEC-027) ; liens vers les ressources officielles dans
chaque leçon (cahier §5.3), documentation officielle en priorité (cahier §17) ; pas de serveur au
lancement (DEC-001).

**Décidé ensuite (DEC-029) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Treize ressources (quatorze depuis DEC-062), même celles qu'aucune leçon ne cite encore | Couvre les §§9.1 et 17 du cahier. | Seulement celles des cours. |
| Deux groupes, sans filtre | Distingue ce que les cours utilisent. | Un classement par famille. |
| Une version de référence par ressource | Des leçons cohérentes entre elles. | Chaque auteur choisit. |
| Linux 6.12, U-Boot 2024.10, Devicetree Specification 0.4, GCC 14.2.0 et Yocto 5.0 | Déjà lues pour les leçons, projets et définitions, sauf Yocto. D'après la page [Releases](https://www.kernel.org/category/releases.html) de kernel.org, consultée le 27 décembre 2026, le suivi de Linux 6.12 est annoncé jusqu'à décembre 2028. | Des versions plus récentes, avec relecture de l'existant. |
| Changement de version leçon par leçon, l'ancienne restant affichée | L'élève lit toujours ce que l'auteur a vérifié. | Tout relire avant de publier. |
| Versions revues deux fois par an | Rythme tenable à peu de personnes. | À chaque nouvelle version. |
| Source non officielle, ou demandant un compte, admise en dernier recours et signalée | Le cahier dit « prioritairement ». | Sources officielles et libres seulement. |
| Publication refusée pour une leçon ou un projet sans source, ou une famille du cahier sans ressource | L'oubli est vu avant l'élève. | Un simple avertissement. |
| Lien douteux retiré aussitôt, même si c'est la seule source d'une leçon | La sécurité de l'élève passe avant. | Garder le lien jusqu'à son remplacement. |
| Contrôle mensuel des adresses, sans bloquer la publication | Une panne externe ne doit pas arrêter le site. | Refuser de publier si un lien échoue. |
| Alerte à un mainteneur désigné ; arrêt du contrôle vérifié à chaque revue, donc parfois vu six mois plus tard | Rien à héberger, aucun message automatique publié. | Un rappel mensuel tenu par une personne. |
| Liens externes toujours dans un nouvel onglet | L'essai en cours n'est pas perdu. | Le même onglet hors des leçons. |
| « Signaler un lien » par GitHub | Aucun serveur ni adresse e-mail à gérer. Un élève sans compte ne peut pas l'utiliser. | Un formulaire. |
| Deux recherches de référence de plus, `buildroot` et `gdb`, **ce qui complète DEC-027** | Vérifie que les fiches sont trouvées. | Laisser le tableau tel quel. |

**Ajouté par DEC-062 :** une quatorzième ressource, les manuels systemd, pour la leçon 14.

**Revue spécialisée.** `ela-ressources`, `ela-exigences`, `ela-accessibilite`,
`ela-securite-plateforme`, `ela-licences` et `ela-ci-pages` n'ont rien relevé de bloquant. Ils ont fait ajouter les
manuels GNU, séparer « renvoyer » de « reprendre », prévoir les domaines repris et les liens à retirer
d'urgence, distinguer les liens d'une fiche, séparer le contrôle mensuel de la publication et compléter les
tests. Ces avis ne valent pas validation
humaine.

**Passation.**

- **`EDU-002-F01` :** chaque source d'une leçon suit le tableau « Source citée ». La leçon témoin
  donne encore des titres traduits, sans la phrase « ce qu'elle apporte ».
- **`PROJ-001` :** mêmes règles pour les sources des deux projets.
- **`EDU-003-F02` :** les sources des définitions pointent vers ces ressources ; elles restent non
  affichées (DEC-028).
- **`CORE-001` :** fiches en cache avec le catalogue.
- **`OPS-001-F03` :** contrôle avant publication, sur chaque PR puis sur le commit exact qui est publié ;
  un refus empêche de produire le site. Les identifiants retirés restent listés, pour repérer une réutilisation.
- **`OPS-001` :** contrôle mensuel, sur la branche principale seulement. Il est séparé : ni contrôle
  obligatoire, ni condition de publication, même s'il apparaît en échec sur le dernier commit.
  Lecture seule, sans secret ajouté ; il n'exécute rien de ce qu'il reçoit et limite durée, taille et
  redirections. Aucun message ni commit d'un compte automatique, même pour le garder actif : GitHub
  [désactive les tâches planifiées](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
  d'un dépôt public après 60 jours sans activité. GitHub ne
  prévient qu'une personne, celle qui a créé, modifié en dernier ou réactivé la
  [planification](https://docs.github.com/en/actions/concepts/workflows-and-actions/notifications-for-workflow-runs) :
  ce doit être le mainteneur désigné.
- **`OSS-001-F01`,** traité (DEC-042) : modèle de crédit d'un élément repris, licences acceptées, courte citation,
  messages affichés par un outil, mentions de marques, dont l'usage de « Linux » dans le nom du projet.
- **`UI-001` :** aspect d'un lien externe ; accès à « Ressources ».
- **Architecture (DEC-059) :** aucun contenu externe chargé ; adresse d'origine non transmise.

**Suite :** [`CORE-001-F01`](CORE-001-adresses.md), ouvrir chaque page par son adresse et l'actualiser.
