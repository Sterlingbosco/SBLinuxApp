# USER-002-F01 — Garder ses notes et retrouver ses favoris

**Règles acceptées (DEC-051), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §9.4](../Cahier_de_charge.md) · [Sauvegarde](USER-001-sauvegarde-locale.md) · [Export et
import](USER-001-export-import.md) · [Adresses](CORE-001-adresses.md).

**USER-002-US01.** En tant qu'apprenant, je veux écrire une note près d'une leçon, garder des pages en favori et
marquer une notion « à revoir », pour les retrouver vite.

**Prérequis.** La sauvegarde sur l'appareil fonctionne (`USER-001-F02`).
**Déclencheur.** « Ajouter aux favoris », « Mes notes » ou « À revoir » dans une page.
**Données.** Identifiant de la page, texte de la note, date de modification, date d'ajout ou de retrait d'une
marque.

**Périmètre.** Des notes privées, en texte simple, sur cet appareil. Ni partage, ni image, ni mise en forme.
L'historique et les révisions sont dans `USER-002-F02`.

## Un exemple

Karim lit « Lire la ligne de commande du noyau ». Il ouvre « Mes notes » et écrit : « `root=` : partition du
système racine. Vérifier avec le journal. » Il marque « Ligne de commande du noyau » **À revoir**, puis ajoute la
leçon à ses favoris. Le lendemain, « Mon espace » lui montre les trois, chacun avec un lien.

## Trois outils, trois usages

| | Favori | Note | À revoir |
| --- | --- | --- | --- |
| Sur quoi ? | Leçon, projet, défi | Leçon, projet, défi | Notion du glossaire ou leçon |
| Combien ? | Un par page | Une par page | Un par notion ou leçon |
| Pour quoi faire ? | Revenir vite | Se souvenir avec ses mots | Le réviser plus tard (`USER-002-F02`) |

Aucun ne rapporte de points, ne termine une leçon ou ne change « Reprendre ». Ouvrir une leçon depuis cette page
suit la règle habituelle : elle devient la leçon à reprendre.

## Écrire une note

- **Enregistrée toute seule,** peu après la dernière frappe et en quittant le champ. L'état est écrit :
  « Enregistrement… », « Note enregistrée sur cet appareil » ou « Non enregistrée ».
- **Texte simple,** 5 000 caractères au plus. Le reste disponible s'affiche à partir de 4 500. Un texte collé trop
  long n'est pas coupé en silence : le site le dit et garde l'ancien.
- **Affichée comme du texte,** jamais comme du code, une mise en forme ou un lien actif.
- **Écriture refusée :** le texte reste à l'écran, avec « Réessayer » et « Copier ma note ».
- **Deux onglets :** si la note a changé ailleurs, le site n'écrase rien. Il montre les deux textes : « Garder
  celui-ci », « Garder l'autre » ou « Réunir les deux ».
- **Note effacée dans un autre onglet :** rien n'est réenregistré tout seul. Le texte encore à l'écran porte
  « Cette note a été effacée dans un autre onglet », avec « Copier ma note » et « Enregistrer comme nouvelle
  note ».
- **Réunion trop longue entre deux onglets :** rien n'est coupé. « Réunir les deux » est remplacé par « Copier
  l'autre texte ».
- **Supprimer** demande une confirmation. C'est définitif sur cet appareil.
- **Avant la première note :** « Vos notes restent dans ce navigateur. Toute personne qui utilise ce navigateur
  peut les lire. N'y écrivez ni mot de passe ni information confidentielle. »

## Retrouver

**« Mon espace »** réunit « Favoris », « Notes » et « À revoir », dans l'ordre du catalogue. Un champ filtre les
notes ; ce filtre reste dans la page. Les notes ne sont **pas** mêlées à la recherche du site : ses mots passent
dans l'adresse (DEC-027), une note ne doit pas s'y retrouver. Avant le premier usage, l'accueil n'affiche rien de
tout cela ; la page explique les trois outils en une phrase chacun.

## Garder, transporter, effacer

- **Rangés à part des réussites.** Une note illisible n'empêche pas de lire la progression, et l'inverse.
- **Export.** Une case « Ajouter mes notes, favoris et marques », **non cochée**, avec : « Vos notes seront
  lisibles par toute personne qui a ce fichier. »
- **Import.** Le résumé compte favoris, notes et marques. Les favoris s'ajoutent. Pour une marque, le choix le plus
  récent l'emporte, retrait compris : une notion déjà revue ne redevient pas « À revoir ». Si deux notes de la même
  page diffèrent, les deux textes sont gardés, du plus ancien au plus récent, séparés par la date. Si l'un contient
  déjà l'autre, seul le plus complet est gardé, et un passage déjà présent à l'identique n'est pas ajouté.
  Réimporter n'ajoute donc rien, sauf si ce texte a été modifié depuis ; le résumé le montre. Au-delà de la limite,
  tout l'import est refusé et la page est nommée. L'élève peut raccourcir sa note, ou décocher « Notes, favoris et
  marques » avant de confirmer. Ce qui est choisi est ajouté en une seule opération, ou pas du tout.
- **Une note supprimée peut revenir** si l'on importe une ancienne sauvegarde. Le résumé montre les notes qui
  seront ajoutées.
- **« Effacer ma progression » n'efface pas les notes.** Une seconde action, « Effacer mes notes, favoris et
  marques », a sa propre confirmation et propose « Exporter d'abord », qui inclut alors toujours notes, favoris et
  marques, après l'avertissement. Avant « Effacer ma progression », la case est affichée, non cochée. Sur un
  appareil partagé, la page conseille de faire les deux.

| Situation | Comportement attendu |
| --- | --- |
| Page ou notion retirée | Note, favori et marque restent visibles et supprimables, avec l'ancien titre et sans lien. |
| Leçon modifiée ou titre corrigé | La note ne change pas ; le nouveau titre s'affiche. |
| Adresse changée ou contenu remplacé | La note reste sous l'ancien titre, avec un lien vers la nouvelle page ; elle n'y est pas recopiée. |
| Page inconnue de ce catalogue | « Page absente de ce catalogue » ; la note reste lisible. |
| Notes illisibles | Rien n'est écrit à leur place. « Télécharger les données telles quelles », précédé de « Ce fichier contient vos notes. Ne le publiez pas. », ou « Repartir de zéro » ne concernent que les notes. Un import reste possible sans elles. |
| Progression absente ou illisible | Les notes restent exportables seules. Si la progression est illisible, aucun import (DEC-019). |
| Stockage inaccessible | « Mes notes » l'explique ; aucun champ ne laisse croire à un enregistrement. |
| Fermeture pendant la frappe | Au plus, les derniers mots sont perdus si l'enregistrement fonctionne. Avec « Non enregistrée » ou un choix en attente, le site prévient avant de quitter, quand le navigateur le permet. |
| Hors connexion | Tout fonctionne. |
| Page plus ancienne que les données | Elle n'écrit plus (`USER-001-F02`). La note porte « Non enregistrée » ; le site propose « Copier ma note » avant de recharger. |

**Clavier, lecteur d'écran et petit écran.** « Ajouter aux favoris » devient « Retirer des favoris » ; l'état est
lu, pas seulement coloré. L'enregistrement est annoncé une fois après une pause, pas à chaque lettre. À 360 px, le
champ s'ouvre sous le titre de la leçon, sans cacher le texte. Échap ferme sans perdre la note.

## Traçabilité et recette future

`USER-002` → `USER-002-F01` → `USER-002-US01` (T01 à T03). Cahier §9.4. **Aucun de ces essais n'est encore
exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| USER-002-T01 : écrire une note | TEST-USER-002-01 | Écrire, fermer, rouvrir → texte retrouvé. Écriture refusée → texte à l'écran, « Non enregistrée », copie possible ; « Réessayer » → enregistrée. |
| USER-002-T01 | TEST-USER-002-02 | Note avec `<script>`, `javascript:` et caractères rares → affichée comme du texte, rien d'exécuté. 5 001 caractères collés → refus clair, ancien texte gardé. |
| USER-002-T01 | TEST-USER-002-03 | Même note modifiée dans deux onglets → choix entre les deux, aucun texte perdu. Onglet plus ancien que le format → il n'écrit plus, texte encore à l'écran, copie possible avant de recharger. Effacer les notes dans un onglet, continuer dans l'autre → rien n'est réenregistré sans action. Deux textes de 3 000 caractères → aucun coupé, copie possible. |
| USER-002-T02 : favoris, marques et « Mon espace » | TEST-USER-002-04 | Aucun usage → explication simple, accueil inchangé. Ajouter une leçon, une notion et une note → retrouvées avec leur lien ; points, « Reprendre » et badges inchangés. Filtrer les notes → adresse inchangée. |
| USER-002-T02 | TEST-USER-002-05 | Clavier, lecteur d'écran, 360 px, « Très grande » → ajouter, retirer, écrire, fermer → états lus une fois, leçon encore lisible. Réseau coupé → même résultat. |
| USER-002-T03 : transporter et effacer | TEST-USER-002-06 | Exporter sans cocher → aucun texte de note dans le fichier. Cocher → avertissement lu, notes présentes. Importer une note différente → les deux textes gardés. Importer deux fois → note inchangée. Échanger les fichiers entre deux appareils, deux fois → même note, sans répétition. Fichier abîmé, ou réunion trop longue → tout refusé ; case décochée → le reste est ajouté, note inchangée. |
| USER-002-T03 | TEST-USER-002-07 | Effacer la progression → notes gardées. Effacer les notes → réussites gardées. Leçon retirée, titre corrigé, adresse changée, notion retirée → note, favori et marque encore lisibles. Notes illisibles → progression affichée, et l'inverse ; notes exportables seules. Effacer les notes, « Exporter d'abord », confirmer, importer → notes retrouvées. |

## Décisions et hypothèses

**Déjà fixé :** données sur l'appareil, contrôles et formats (DEC-018) ; import qui ajoute (DEC-019) ; adresses et
recherche (DEC-027, DEC-030).

**Hypothèse :** 5 000 caractères suffisent à une note de leçon.

**Accepté ensuite (DEC-051) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Une seule note par page, en texte simple | Facile à écrire, à exporter et à protéger. | Plusieurs notes, avec mise en forme. |
| Notes absentes de l'export, sauf case cochée, **ce qui complète DEC-019** | Un fichier de progression se partage plus facilement qu'une note. | Toujours les inclure. |
| Notes exportables seules si la progression est absente ou illisible ; choix de ce qui est importé, **ce qui complète DEC-019** | Ne pas perdre ses notes. | Tout ensemble, ou rien. |
| Deux notes différentes gardées à la suite | Aucune perte. | Garder la plus récente. |
| Effacer la progression n'efface pas les notes, **ce qui complète DEC-018** | Ce sont deux choses différentes. | Tout effacer ensemble. |
| Note non recopiée à une nouvelle adresse | Le contenu a pu changer. | La déplacer toute seule. |
| Notes hors de la recherche du site | Les mots cherchés passent dans l'adresse. | Les y ajouter. |
| Page « Mon espace » séparée de l'accueil, avec son lien, **ce qui complète DEC-030, DEC-032 et DEC-034** | L'accueil reste court ; les notes se retrouvent de partout. | Une section de l'accueil. |

## Passation

- **Phase documentaire 5 (données) :** rangement séparé, limites et format d'export.
- **`USER-001-F02` et `F03`, `CORE-001-F01` et `F03`, `UI-001-F01` :** effacement séparé, cases d'export et
  d'import, adresse `mon-espace/`, cache et lien, au moment de développer ce lot.
- **`USER-003-F02` :** les notes sont personnelles ; leur envoi demande un accord séparé.

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-espace-personnel` | **Bloquants :** un onglet ouvert pouvait recréer une note effacée ; réimporter recopiait la note ; dépassement de taille sans issue. | Trois règles et leurs tests ajoutés. |
| `ela-exigences` | **Bloquant :** import partiel contraire à DEC-019. Choix non signalés. | Tout est importé, ou rien ; choix ajoutés. |
| `ela-progression-locale` | **Bloquant :** « Exporter d'abord » pouvait laisser les notes de côté avant de les effacer. | Notes toujours incluses dans ce cas ; réunion et import précisés. |

Contre-relecture favorable des profils cités.

**Suite :** `USER-002-F02`, historique et révisions.

## Sources

Cahier §9.4 et règles internes citées plus haut. Aucune source externe n'est utilisée.
