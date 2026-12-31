# EDU-003-F01 — Chercher un cours, une commande ou une notion

**Règles acceptées, non développées · MVP · Must.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §9.3](../Cahier_de_charge.md) · [Catalogue](EDU-001-catalogue.md) ·
[Leçons du lancement](EDU-001-couverture-mvp.md) · [Commandes](LAB-001-commandes.md).

**EDU-003-US01.** En tant qu'apprenant, je veux retrouver une notion ou une commande avec les mots
que je connais, même sans accent ou en anglais, pour ouvrir directement la bonne page.

**Périmètre.** Ce lot fixe ce que l'on peut chercher, comment les mots sont comparés, l'ordre des
résultats et ce qui s'affiche quand rien n'est trouvé. Les définitions viennent de `EDU-003-F02`,
les ressources de `EDU-001-F03`. Les favoris et l'historique relèvent de `USER-002`.

## Exemple

Pendant l'exercice de la leçon 10, une élève ne sait plus comment changer les droits d'un fichier.
Elle ouvre « Rechercher (nouvel onglet) », tape `CHMOD` et valide :

> **2 résultats pour « CHMOD »**
>
> **`chmod`** · Commande
> Changer les droits d'un fichier. Expliquée dans la leçon « Qui peut lire ce fichier ? ».
>
> **Qui peut lire ce fichier ?** · Leçon, parcours Commandes Linux
> Lire les droits d'un fichier, puis les corriger.

Elle ouvre le premier résultat et arrive au passage qui explique `chmod`. Son exercice l'attend dans
l'autre onglet. Si elle avait tapé « comment changer les droits d'un fichier », la commande serait
aussi arrivée en premier.

## Ce que l'on peut trouver

| Type affiché | Ce qui est comparé | Ce qui s'ouvre |
| --- | --- | --- |
| Définition | Nom de la notion et autres noms | Sa définition (`F02`) |
| Commande | Nom, phrase affichée | Sa leçon principale, au passage qui l'explique |
| Leçon | Titre, phrase affichée, objectifs, résumé de l'exercice, notions abordées | La leçon |
| Projet | Nom, phrase affichée, objectif, noms des étapes, notions abordées | La page du projet |
| Parcours | Titre, phrase affichée, objectif | Le plan du parcours |
| Module, avec son parcours | Titre, phrase affichée | Le plan du parcours, à cet endroit |
| Ressource | Titre, organisme, sujet | Sa fiche, qui mène au site externe |

- **Notions abordées.** Chaque leçon et chaque projet déclare les siennes, prises dans le
  glossaire. Seul le nom de la notion est comparé ; ses autres noms jouent par équivalence (règle 7
  ci-dessous). C'est ainsi que « Device Tree » trouve le projet 2, dont l'objectif parle de DTS.
- **Contenus publiés seulement,** selon le catalogue utilisé. Ni brouillon, ni contenu retiré.
- **Dix commandes au lancement,** celles du [terminal simulé](LAB-001-commandes.md). Les autres
  leçons qui emploient une commande apparaissent comme leçons.
- **Module seul dans son parcours :** pas de ligne à lui, car il ouvrirait le même plan.
- **Exercices.** Ils se trouvent par leur leçon ; ils n'ont pas de ligne à eux. Le site n'a pas de chapitres au
  lancement (DEC-061).
- **Jamais de réponse dévoilée.** Les questions de quiz, indices, corrigés et réponses attendues ne
  sont pas dans la liste de recherche : ni comparés, ni montrés, ni proposés. Le résumé d'un
  exercice dit ce qu'il faut faire, pas la réponse.
- **Le texte complet des leçons n'est pas comparé** au lancement.

## Comment les mots sont comparés

1. **Écriture.** Majuscules et accents ne comptent pas. `²` vaut `2` et `œ` vaut `oe` : « I²C » et
   « i2c » sont identiques.
2. **Signes.** Tout ce qui n'est ni lettre ni chiffre sépare les mots : `/dev` devient « dev »,
   `CONFIG_I2C` devient « config i2c ».
3. **Petits mots.** Ils sont ignorés, sauf si la recherche ne contient rien d'autre : « le, la,
   les, l, un, une, des, du, de, d, et, ou, à, au, aux, en, dans, sur, avec, pour, comment,
   pourquoi, quoi, que, qui, est, ce, mon, ma, mes, ne, pas, plus ». De même « c, j, n, s, qu »,
   mais seulement devant une apostrophe, droite ou courbe : « langage C » garde son « C ».
4. **Pluriel.** Deux mots d'au moins trois lettres sont identiques s'ils ne diffèrent que par un `s`
   ou un `x` final, comme « noyau » et « noyaux », ou par les fins `al` et `aux`, comme « journal »
   et « journaux ».
5. **Tous les mots.** Un contenu est trouvé s'il contient tous les mots cherchés, dans n'importe
   quel ordre. Le type compte aussi : « commande chmod » ou « cours noyau » fonctionnent. « Cours »
   vaut « leçon », et « notion » vaut « définition ».
6. **Début de mot.** À partir de trois caractères, le début suffit : « interrup » trouve
   « Interruptions ». Un mot plus court doit être entier : « ls » ne trouve que `ls`.
7. **Autres noms.** Les noms d'une même notion sont équivalents partout : chercher « kernel »
   trouve aussi les leçons qui disent « noyau ». Tous les mots du nom doivent être présents et
   entiers : « système » seul ne vaut pas « appel système ». Un autre nom est un vrai synonyme :
   DTS et DTB restent deux notions.
8. **Nom contenu dans un autre**. « Device Tree » contient
   « Device », autre nom de « Périphérique ». Un contenu où l'équivalence de la règle 7
   ne tient qu'à un tel morceau passe en fin de liste, comme « À quoi sert un Device Tree ? »
   pour « périphérique ». Un mot tapé qui figure tel quel garde son rang : « noyau » trouve
   normalement « Lire la ligne de commande du noyau ».

## Dans quel ordre

1. Le nom, ou un autre nom, est exactement ce qui est cherché, petits mots mis à part.
2. Tous les mots sont entiers et dans le titre ou les noms.
3. Tous les mots sont entiers, mais certains sont ailleurs.
4. Un mot au moins n'est trouvé que par son début, ou par un nom contenu dans un autre (règle 8).

Un autre nom compte comme un mot entier. Le type tapé ne change pas le rang. À égalité :
définition, commande, leçon, projet, parcours, module, ressource ; puis l'ordre du catalogue.
L'ordre ne dépend ni de la progression, ni des recherches passées : tout le monde obtient la même
liste.

### Recherches de référence

Ces recherches servent de contrôle quand le catalogue du lancement est complet. Les contenus y sont
désignés ici par leur titre provisoire ; dans le contrôle, par leur identifiant. Les définitions
sont celles de la [liste des notions](EDU-003-notions.md), qui a permis de compléter ce tableau.

| Recherche | Premier résultat | Doit aussi apparaître | Contrôle particulier |
| --- | --- | --- | --- |
| `noyau` | Définition « Noyau » | Leçon « Intégré au noyau ou en module ? » | Sans « Créer une arborescence » |
| `kernel` | Définition « Noyau » | Mêmes contenus que `noyau` | L'ordre peut différer |
| `Device Tree` | Définition « Device Tree » | Leçon « À quoi sert un Device Tree ? » ; projet « Décrire le matériel d'un boîtier » | — |
| `chmod` | Commande `chmod` | Leçon « Qui peut lire ce fichier ? » | — |
| `commande chmod` | Commande `chmod` | — | — |
| `comment changer les droits d'un fichier` | Commande `chmod` | — | — |
| `ls` | Commande `ls` | Leçon « Se repérer dans l'arborescence » | Aucun mot qui contient seulement ces lettres |
| `/dev` | Leçon « Ce que le noyau laisse voir » | — | Avant tous les contenus trouvés par « Device » |
| `/sys` | Leçon « Ce que le noyau laisse voir » | — | Avant tous les contenus trouvés par « système » |
| `interruption` | Définition « Interruption » | Leçons « Quand le matériel demande l'attention » et « Interruptions et GPIO dans un DTS » | — |
| `i2c` | Définition « I²C » | Leçon « Décrire un composant I²C, activer un port série » ; projet « Décrire le matériel d'un boîtier » | — |
| `peripheriques` | Définition « Périphérique » | Leçon « Ce que le noyau laisse voir » | Avant les leçons trouvées seulement par « Device Tree » |
| `dossier` | Définition « Répertoire » | Leçon « Créer une arborescence » | — |
| `journaux` | Définition « Journal système » | Leçon « Retrouver une panne dans un journal » | — |
| `démarrage` | Définition « Démarrage » | Leçon « Le système ne démarre plus » | Avant la leçon « Pourquoi un SPL avant U-Boot sur certaines cartes ? » |
| `userspace` | Définition « Espace utilisateur » | Leçon « De quel côté de la frontière ? » | — |
| `permissions` | Définition « Droits » | Commande `chmod` ; leçon « Qui peut lire ce fichier ? » | — |
| `driver` | Définition « Pilote » | Leçon « Du nœud au pilote » | — |
| `uboot` | Définition « U-Boot » | Leçon « Pourquoi un SPL avant U-Boot sur certaines cartes ? » | — |
| `terminal` | Définition « Terminal » | Leçon « Se repérer dans l'arborescence » | — |
| `ligne de commande` | Définition « Ligne de commande du noyau » | Leçon « Lire la ligne de commande du noyau » | — |
| `buildroot` | Ressource « Manuel Buildroot » | — | — |
| `gdb` | Ressource « Documentation GDB » | — | — |
| `mon système ne démarre pas` | Leçon « Le système ne démarre plus » | — | — |
| `arborescnce` | Aucun | — | Propose « arborescence » |
| `devise tree` | Aucun | — | Propose « device tree » |
| `noyau chmod` | Aucun | — | Propose « noyau » et « chmod » |
| `rm` | Aucun | — | Aucune proposition |

## Quand rien n'est trouvé

> **Aucun résultat pour « arborescnce ».**
> Essayez : **arborescence**
> Vous pouvez aussi parcourir les cours ou le glossaire.

- **Faute de frappe.** Pour un mot inconnu d'au moins cinq lettres, le site cherche les mots connus
  qui n'en diffèrent que par une lettre ajoutée, oubliée, remplacée ou inversée avec sa voisine.
  Quatre lettres suffisent pour un nom de commande : « grpe » propose « grep ». La proposition
  reprend toute la recherche, avec le mot corrigé.
- **Mots jamais réunis.** Si la recherche a plusieurs mots et qu'aucune correction ne donne de
  résultat : « Aucun contenu ne réunit tous ces mots. Essayez : **noyau** · **chmod** ». Les mots
  sont proposés séparément, corrigés s'il le faut. Un mot d'une seule lettre n'est pas proposé.
- **Trois propositions au plus,** qui donnent toutes au moins un résultat. En activer une remplit
  le champ et lance la recherche. Le site ne cherche jamais autre chose que ce qui est demandé.
- **Sans proposition,** la ligne « Essayez » est absente. Les liens vers les parcours et le
  glossaire restent.

## Ce que voit l'élève

- **Accès.** Un lien « Rechercher » dans l'en-tête de toutes les pages. Sur une page de leçon ou
  d'étape de projet, il devient « Rechercher (nouvel onglet) » : l'essai en cours n'est pas perdu.
- **Page avant toute recherche.** Le champ, le bouton « Rechercher », puis « Parcourir les cours »
  et « Glossaire ».
- **Lancer.** Avec la touche Entrée ou le bouton. Rien ne change pendant la saisie.
- **Résultats.** Leur nombre (« 1 résultat », « 2 résultats »), puis tous, dans une seule liste.
  Chacun montre son nom, son type et une phrase. Pas de filtre.
- **Retour et partage.** Revenir en arrière ramène à la recherche et à ses résultats. Un lien vers
  une recherche peut être partagé ; elle se lance à l'ouverture.
- **Le site n'envoie pas et n'enregistre pas les recherches.** Elles se font dans le navigateur. Le
  site ne transmet les mots tapés à aucun serveur, même quand la page est rechargée ou ouverte
  depuis un lien partagé, et ne les ajoute pas à la progression. Ils restent dans l'historique du
  navigateur, et un lien partagé les contient : la personne qui le reçoit peut les lire.
- **« Reprendre ».** Une leçon ouverte depuis une recherche devient la « dernière leçon ouverte »,
  sauf si la recherche a été lancée depuis une leçon ou une étape : l'élève vérifie alors un point,
  sans quitter son fil. L'exception vaut pour toutes les recherches faites dans cet onglet. S'il
  passe ensuite à une autre leçon par le parcours ou « Leçon suivante », celle-ci compte. Chercher
  ne rapporte rien.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Champ vide, ou seulement des signes | « Tapez au moins une lettre ou un chiffre. » Les résultats précédents disparaissent. |
| Plus de 100 caractères | Rien n'est coupé. À la validation : « Votre recherche compte 150 caractères. Le maximum est 100. » |
| Lien partagé trop long ou illisible | Champ vide et « Ce lien de recherche ne peut pas être utilisé. » Aucune recherche n'est lancée. |
| Texte qui ressemble à du code ou à une balise | Affiché comme du texte partout : champ, titre, onglet, propositions. Jamais interprété. |
| Lecture de la liste en cours | Le champ reste utilisable. Recherche déjà validée : « Préparation de la recherche… », puis ses résultats, sans nouvel appui. Jamais « Aucun résultat » en attendant. |
| Hors connexion, liste en cache | La recherche fonctionne. « Connexion nécessaire » précède le lien d'un contenu absent du cache ; une commande suit l'état de sa leçon. Même mention pour les liens vers les parcours et le glossaire, si leur page est absente du cache. |
| Hors connexion, liste absente | « Une connexion est nécessaire pour préparer la recherche. », avec « Réessayer ». Pas de lien vers les parcours : le catalogue est absent aussi. |
| Liste impossible à lire malgré le réseau | « La recherche n'a pas pu être préparée. », avec « Réessayer » et, si le catalogue est disponible, le lien vers les parcours. Jamais d'attente sans fin. |
| Progression illisible | Aucun effet : la recherche n'utilise pas la progression. |
| Catalogue vide | « Aucun parcours publié » (`EDU-001`). Pas de champ. |
| Contenu retiré depuis la mise en cache | Avec du réseau : indisponibilité expliquée, retour aux parcours. Sans réseau, si le catalogue actif connaît le retrait : même explication, sans ouvrir l'ancien contenu, même encore en cache. Si le retrait est inconnu de ce catalogue : la leçon s'ouvre si elle est en cache ; sinon, « Connexion nécessaire ». Les liens de sortie ne sont proposés que si leur page est disponible. |

**Une seule version à la fois.** La liste de recherche est produite avec le catalogue : les deux sont
mis en cache et remplacés ensemble, ou pas du tout. Si la mise à jour s'interrompt, l'ancienne
version continue de servir. Une page ouverte garde sa liste : ses résultats ne changent pas sous
les yeux de l'élève. Au rechargement ou au retour en arrière, la recherche est refaite avec la
version active.

La liste figée ne fige pas le droit d'ouvrir un contenu : au clic, le catalogue actif fait
foi pour les retraits, comme pour une ouverture directe par l'adresse. L'explication d'un
retrait connu reste disponible hors connexion avec ce catalogue, sans requérir l'ancien texte.

### Contrôler avant publication

La publication est refusée, en nommant le contenu ou la recherche, si :

- un contenu publié n'a pas de titre ou de phrase à afficher ;
- un résultat mène à un contenu absent ou non publié ;
- deux notions ont un nom ou un autre nom identique, une fois comparés selon les règles ci-dessus ;
- une commande n'a pas de leçon principale publiée, ou celle-ci n'a pas le passage annoncé ;
- la liste contient autre chose que les textes prévus dans « Ce que l'on peut trouver » ;
- le catalogue du lancement est complet et une recherche de référence n'a pas le résultat attendu.

Une personne relit aussi les résumés d'exercices : aucun contrôle automatique ne peut garantir
qu'ils ne donnent pas la réponse.

### Clavier, lecteur d'écran et petit écran

- **Page.** Titre de niveau 1 « Rechercher », repris dans l'onglet avec les mots cherchés. Le champ
  a une étiquette visible, « Que cherchez-vous ? », et pas de correction orthographique.
- **Focus à l'arrivée.** Sur le titre de la page. Avec une recherche déjà faite (lien partagé, page
  rechargée) : sur le titre des résultats, une fois ceux-ci prêts. Lien trop long ou illisible : sur
  le champ, vide, lu avec son message, une fois.
- **Après une recherche.** Le focus va au titre de niveau 2, « 2 résultats pour « CHMOD » » ou
  « Aucun résultat pour… », lu une fois.
- **Recherche refusée** (vide ou trop longue). Le focus va au champ, lu avec son message, une fois.
  Le texte tapé reste en place.
- **Attente.** Si elle se prolonge, « Préparation de la recherche… » est annoncé une fois, sans
  déplacer le focus. En cas d'échec, le message reçoit le focus et est lu une fois.
- **« Réessayer ».** Les mots tapés restent. Réussite : la recherche en attente se lance et le focus
  va au titre des résultats ; sans recherche en attente, au champ. Nouvel échec : focus sur le
  bouton, erreur annoncée une fois.
- **Liste.** Une vraie liste. Chaque nom est un titre de niveau 3 et le seul lien du résultat. Le
  lien est lu avec son type : « chmod, commande ». Plusieurs propositions forment aussi une liste.
- **Ouvrir une commande.** Le focus va au titre du passage qui l'explique.
- **Retour en arrière.** Le focus revient au résultat ouvert, s'il existe encore ; sinon, au titre
  des résultats.
- **À 360 px,** en « Très grande » : champ, bouton et résultats l'un sous l'autre, « Rechercher » et
  « Affichage » utilisables ensemble dans l'en-tête, sans défilement horizontal de la page.

## Recette future

`EDU-003` → `EDU-003-F01` → `EDU-003-US01`. Critère de la WBS : une recherche vide explique comment
continuer. Aucun de ces cas n'est encore développé ni exécuté.

| Tâche | Test | État initial → action → résultat attendu |
| --- | --- | --- |
| EDU-003-T01 : comparer les mots | TEST-EDU-003-01 | Catalogue du lancement → faire chaque recherche de référence → premier résultat, présences et contrôles du tableau. |
| EDU-003-T01 | TEST-EDU-003-02 | « PÉRIPHÉRIQUE », « peripheriques » et « périphériques » → même liste. « tree device » et « Device Tree » → mêmes contenus. « nœud » et « noeud » → même liste. « interrup » → « Interruptions ». « signal » et « signaux » → même liste. « cours noyau » → les leçons trouvées par « noyau », sans la définition. « c’est quoi un noyau » → même liste que « noyau ». « noyau » et « kernel » → mêmes contenus ; « Lire la ligne de commande du noyau » n'est en fin de liste que pour « kernel ». « système » seul → la définition « Appel système » n'est pas traitée comme un nom exact. « le » seul → recherche faite. Même liste avec et sans progression. |
| EDU-003-T01 | TEST-EDU-003-03 | Mot inventé, présent seulement dans un corrigé, un quiz ou un indice → le chercher, puis lire la liste produite → absent des deux. Leçon en brouillon → chercher son titre → absente. |
| EDU-003-T02 : aider quand rien n'est trouvé | TEST-EDU-003-04 | « arborescnce » → « Essayez : arborescence » ; l'activer → champ rempli, résultats. « grpe » → « grep ». « noyau chmod » → deux propositions, un résultat au moins pour chacune ; « noyeau chmod » → les deux mêmes. « installer linux » → « linux ». Mot long inconnu → aucune proposition, liens vers les parcours et le glossaire. |
| EDU-003-T03 : présenter la recherche | TEST-EDU-003-05 | Clavier, lecteur d'écran, 360 px, « Très grande » → « Rechercher » depuis l'en-tête → focus sur le titre. Chercher « noyau » → focus sur le titre des résultats, nombre lu une fois, type lu avec chaque lien. Ouvrir le deuxième, revenir → mots et résultats présents, focus sur ce résultat. Ouvrir un résultat de chaque type → bonne page. Page et en-tête jamais élargis. |
| EDU-003-T03 | TEST-EDU-003-06 | Champ vide, avec Entrée puis avec le bouton → focus sur le champ, message lu une fois. `<b>noyau</b>` → affiché tel quel, aucun résultat, « Essayez : noyau ». Coller 150 caractères → rien n'est coupé, limite expliquée. Mêmes essais avec un lien, puis un lien mal encodé → aucune recherche lancée pour les liens trop long et illisible, focus sur le champ, message lu une fois. |
| EDU-003-T03 | TEST-EDU-003-07 | Observer toutes les requêtes avec le mot inventé « zqxtemoin » → le chercher avec Entrée et avec le bouton, y compris pendant la préparation ; recharger ; ouvrir le lien dans un navigateur neuf ; depuis cette page sans résultat, suivre « Parcourir les cours » ; chercher ensuite « noyau », ouvrir un résultat, puis un site externe depuis une fiche → « zqxtemoin » n'est dans aucune requête, ni dans le stockage du site, ni dans l'export. Après la recherche « noyau », l'adresse d'origine transmise avec chaque requête ne contient pas les mots cherchés. |
| EDU-003-T03 | TEST-EDU-003-10 | Leçon 10 ouverte, deux commandes tapées → « Rechercher (nouvel onglet) », chercher « chmod », ouvrir le premier résultat → focus sur le passage qui l'explique ; revenir à l'exercice → deux commandes toujours là, « Reprendre » vise la leçon 10. Recherche lancée depuis l'accueil, leçon 9 ouverte → « Reprendre » vise la leçon 9. |
| EDU-003-T04 : chercher hors connexion | TEST-EDU-003-08 | Catalogue et liste en cache, leçon « Qui peut lire ce fichier ? » absente, réseau coupé → chercher « chmod » → deux résultats, chacun avec « Connexion nécessaire » lu avec le lien. Leçon en cache → pas de mention, elle s'ouvre. |
| EDU-003-T04 | TEST-EDU-003-11 | Ni catalogue ni liste, réseau coupé → chercher « chmod » → message et « Réessayer », sans lien vers les parcours. Réessayer, toujours coupé → focus sur le bouton, erreur annoncée une fois. Réseau rétabli, réessayer → résultats, focus sur leur titre. Réseau présent, liste en erreur → « n'a pas pu être préparée ». Préparation ralentie → attente annoncée une fois. Catalogue vide → « Aucun parcours publié ». |
| EDU-003-T04 | TEST-EDU-003-12 | Résultats affichés, version 1, leçon L en cache → publier une version 2 qui retire L, interrompre sa mise en cache, couper le réseau → version 1 toujours active, L s'ouvre. Revenir aux résultats v1, rétablir le réseau et terminer l'activation de v2 → résultats affichés inchangés. Garder l'ancien texte de L en cache pour cet essai, couper le réseau et ouvrir L depuis ces résultats → retrait expliqué, texte non affiché ; même résultat par son adresse directe. Revenir → L a disparu, focus sur le titre des résultats. |
| EDU-003-T05 : contrôler la liste | TEST-EDU-003-09 | Un défaut à la fois : phrase absente, lien vers un brouillon, « IRQ » déclaré par une notion et « irq » par une autre, commande sans leçon principale ou sans passage, corrigé présent dans la liste, recherche de référence qui échoue → demander la publication → refus nommant le contenu ou la recherche. |

**Essai des règles, hors du produit.** Elles ont été appliquées par un script jetable aux 32 titres
et activités prévus. Toutes les recherches de référence donnent le résultat du tableau. L'essai
a été refait avec les [59 notions](EDU-003-notions.md) du glossaire. Limite : les phrases des
commandes étaient provisoires.

## Décisions et hypothèses

**Déjà fixé :** recherche au lancement, avec une issue quand rien n'est trouvé ([audit
§2](../00_PROJECT_AUDIT.md)) ; site sans compte ni serveur au lancement (DEC-001) ; dix commandes
simulées (DEC-016) ; essai effacé quand on quitte la page (DEC-011 et DEC-016), étapes de projet
comprises (DEC-025).

**Décidé ensuite (DEC-027).** La règle 8, sa place dans l'ordre, sept recherches de référence et les
résultats revus de `kernel`, `journaux`, `i2c` et `peripheriques` ont suivi avec le
[glossaire](EDU-003-glossaire.md) (DEC-028), puis `buildroot` et `gdb` avec les
[ressources](EDU-001-ressources.md) (DEC-029).

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Comparer titres, objectifs, résumés et notions abordées, pas le texte complet | Résultats plus justes et liste légère, utilisable hors connexion. | Chercher dans tout le texte des leçons. |
| Trouver exercices et chapitres par leur leçon, **alors que le §9.3 les cite à part**. **Modifié par DEC-061 :** pas de chapitre au lancement | Ils n'ont pas de page à eux. | Une ligne pour chacun. |
| Exiger tous les mots, accepter un début de mot dès trois caractères | Résultats précis, saisie courte. | Un seul mot suffit, ou mots entiers seulement. |
| Présenter seulement les dix commandes simulées | Chacune a une leçon et un exercice. | Ajouter celles que les cours citent. |
| Une commande ouvre le passage qui l'explique | L'élève n'a pas à parcourir la leçon. | Ouvrir la leçon à son début. |
| « Rechercher » dans l'en-tête de toutes les pages ; nouvel onglet depuis une leçon ou une étape | Chercher en plein exercice ne coûte rien. À essayer sur téléphone. | Le même onglet, avec l'avertissement actuel. |
| Une leçon ouverte depuis cette recherche ne change pas « Reprendre », **ce qui complète DEC-017** | Même règle que pour les projets (DEC-026). | La traiter comme les autres. |
| Une seule liste, sans filtre | Le catalogue du lancement est court. | Filtrer par type. |
| Lancer avec Entrée ou un bouton | Plus calme et plus clair avec un lecteur d'écran. | Des résultats pendant la saisie. |
| Proposer une correction, sans l'appliquer | L'élève garde la main. | Chercher aussi les mots proches d'office. |
| Mots équivalents déclarés dans le glossaire | Une seule liste à tenir à jour. | Une liste propre à la recherche. |
| Ordre identique pour tous, aucune recherche gardée par le site | Prévisible, sans suivi. | Tenir compte de la progression ou des dernières recherches. |
| Lien de recherche partageable | Un formateur peut l'envoyer. Les mots sont donc visibles dans l'adresse et l'historique. | Ne pas mettre les mots dans l'adresse. |
| Refuser la publication si une recherche de référence échoue | La recherche reste juste quand le catalogue change. | Un simple avertissement. |

**Revue spécialisée.** `ela-recherche` a relevé deux points bloquants, corrigés : « Device Tree » ne
trouvait pas le projet 2, et `/dev` donnait d'abord les contenus sur le Device Tree. `ela-exigences`,
`ela-accessibilite`, `ela-ux-navigation`, `ela-pwa` et `ela-securite-plateforme` n'ont rien relevé de
bloquant. Ils ont fait protéger l'exercice en cours, corriger la promesse sur les mots envoyés,
prévoir l'échec de lecture et le changement de version, et préciser focus et messages. La
contre-relecture a relevé une règle du pluriel mal écrite ; elle est corrigée et l'essai refait. Ces
avis ne valent pas validation humaine.

**Contre-revue transversale.** Le catalogue actif, et non la seule présence d'un fichier
en cache, décide si une leçon retirée s'ouvre. Le cas 12 couvre les résultats anciens
restés affichés après l'activation d'un retrait, réseau coupé.
Profils consultés : `ela-pwa` et `ela-exigences`.

**Passation.**

- **`EDU-003-F02` :** notions, autres noms et essai rédigés dans [le glossaire](EDU-003-glossaire.md).
- **`EDU-001` :** une phrase pour chaque parcours, module, leçon, projet et commande, à l'infinitif
  pour les commandes ; notions abordées ; résumé de chaque exercice, sans la réponse ; leçon
  principale et passage de chaque commande.
- **[`EDU-001-F03`](EDU-001-ressources.md) :** ressources, avec des liens externes en `https` qui n'envoient pas l'adresse de
  la page d'origine.
- **`CORE-001` :** catalogue et liste mis en cache et remplacés ensemble ; page de recherche ouvrable
  hors connexion, y compris par un lien partagé.
- **`UI-001` :** « Rechercher », puis « Affichage » (DEC-020) dans l'en-tête, sur deux lignes si
  nécessaire. Sur la page de recherche, le lien est signalé comme page actuelle.
- **Architecture (DEC-059) :** index écrit pour le projet, produit à la fabrication ; les mots cherchés ne
  figurent ni dans l'adresse envoyée à
  l'hébergeur, ni dans l'adresse d'origine transmise à un autre site, même si l'élève valide avant
  la fin du chargement.
- **Essai sur téléphone :** nouvel onglet dans le site installé, retour aux résultats.

**Suite :** [EDU-003-F02](EDU-003-glossaire.md), glossaire et renvois.
