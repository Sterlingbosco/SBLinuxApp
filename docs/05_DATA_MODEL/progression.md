# La progression et les données du site sur l'appareil

Phase documentaire 5 · **Accepté le 31 décembre 2026 (DEC-061), rien n'est développé** · Complète le
[modèle de données](modele-de-donnees.md). Règles : `USER-001-F02`, `USER-001-F03`, `USER-001-F04`, `EDU-002-F05` et
[Hors connexion et onglets](../04_ARCHITECTURE/hors-connexion-et-onglets.md).

**À qui sert ce document ?** À la personne qui écrira la sauvegarde et le hors connexion. Il fixe la forme exacte de
ce qui est gardé. Rien de tout cela ne quitte l'appareil, sauf l'export demandé par l'élève.

## Le document de progression

**Exemple.** Karim rate une fois le quiz témoin, puis le réussit. L'exercice est de lecture : la leçon est terminée.

```json
{
  "format": 1,
  "reussites": [
    { "nature": "quiz", "id": "intro-chemin-temperature-quiz", "version": 1,
      "date": "2027-02-01T18:42:05.120Z", "jour": "2027-02-01" },
    { "nature": "lecon", "id": "intro-chemin-temperature",
      "date": "2027-02-01T18:42:05.120Z", "jour": "2027-02-01" }
  ],
  "essais": [
    { "essai": "0b5f1c52-6f0e-4b7a-9f0e-2d1c7a3e5b10", "quiz": "intro-chemin-temperature-quiz",
      "version": 1, "justes": 2, "questions": 3, "seuil": 80, "reussi": false,
      "fausses": ["conversion"], "date": "2027-02-01T18:35:40.002Z", "jour": "2027-02-01" },
    { "essai": "7c1d2e3f-1a2b-4c3d-8e4f-5a6b7c8d9e0f", "quiz": "intro-chemin-temperature-quiz",
      "version": 1, "justes": 3, "questions": 3, "seuil": 80, "reussi": true,
      "fausses": [], "date": "2027-02-01T18:42:05.120Z", "jour": "2027-02-01" }
  ],
  "badges": []
}
```

| Champ | Règle |
| --- | --- |
| `format` | Nombre entier, 1 au lancement. **Lu en premier** |
| `nature` | `quiz`, `exercice`, `lecon`, `etape` ou `projet` |
| `id`, `quiz`, chaque élément de `fausses` | Écriture d'un identifiant, 60 caractères au plus. Un identifiant inconnu du catalogue est gardé |
| `version` | Entier positif représentable exactement en JavaScript, comme dans les contenus. Obligatoire pour `quiz`, `exercice` et `etape` ; absent pour `lecon` et `projet` |
| `date` | L'instant, en temps universel, au format `AAAA-MM-JJTHH:mm:ss.sssZ`, avec une date et une heure valides. Une date future est acceptée |
| `jour` | Date civile valide `AAAA-MM-JJ`, gardée telle qu'affichée par l'appareil. Au plus un jour calendaire d'écart avec le jour UTC de `date`, sans recalcul selon le fuseau actuel |
| `essai` | Un identifiant au hasard (UUID), créé par le navigateur |
| `questions` | Entier de 1 à 100. Plus large que la règle des quiz publiés ; tout format publié reste relu selon ses propres règles |
| `justes` | Entier de 0 à `questions` |
| `seuil` | Entier de 1 à 100 |
| `reussi` | Booléen, égal au résultat de `100 × justes >= seuil × questions`, sans arrondir le pourcentage affiché |
| `fausses` | Autant d'identifiants, tous différents, que de réponses fausses |
| `badges` | `id`, `date` et `jour` |

**Aucun autre champ.** Un champ inconnu, un champ absent ou une valeur du mauvais type rend le document
« illisible ». Le site ne le modifie pas (`USER-001-F02`).

**Deux fois la même chose.** Une réussite est repérée par sa nature et son identifiant, un essai par `essai`, un badge
par `id`. Des doublons sont réunis selon `EDU-002-F05`. Deux essais différents sous le même identifiant sont une
contradiction : le document ou le fichier est refusé.

**Rien de plus n'est gardé :** ni points, ni pourcentage, ni titre, ni réponse, ni durée.

## Où sont rangées les données

| Rangement | Nom | Contenu |
| --- | --- | --- |
| IndexedDB `embedded-linux-academy`, documents `progression`, `derniere-lecon` et `repere` | Fixe | La progression ; `{ lecon, parcours }` ; une valeur au hasard |
| localStorage | `embedded-linux-academy:taille-texte` | `normale`, `grande` ou `tres-grande` |
| localStorage | `embedded-linux-academy:animations` | `appareil` ou `reduites` |
| localStorage | `embedded-linux-academy:garder-demande` | `oui`, ou rien |
| localStorage ou sessionStorage | `embedded-linux-academy:passage:<au hasard>` | Note de passage : `vers`, `protegee`, `heure`, `repere` (voir ci-dessous) |
| IndexedDB `embedded-linux-academy-fichiers:<chemin>` | Un par adresse du site | Le hors connexion, plus bas |

Une valeur inconnue dans un réglage donne la valeur de départ, sans message.

Dans une note de passage, `vers` est le chemin visé, `protegee` un booléen et `heure` l'instant de création,
en millisecondes UTC depuis le 1er janvier 1970. Ces noms précisent les notions décrites par DEC-060, pas un
second format concurrent.

**Le repère d'effacement** manque avant le premier effacement ; ensuite c'est un UUID, changé dans la même
transaction que la progression et la dernière leçon. Il n'est jamais exporté, importé ni changé par une réussite
(DEC-060). Un repère qui n'a pas pu être lu reste « inconnu », différent de « absent » ; les règles de reprise de
DEC-060 s'appliquent, notamment TEST-USER-001-56.

**Notes de passage (DEC-061) :** elles portent aussi le `repere` connu à leur création (`null`
s'il était absent). Sans repère connu, aucune note n'est créée. À l'arrivée, le site contrôle ce repère avant
d'appliquer la note. S'il a changé, la note
est périmée, même si sa suppression après l'effacement a échoué. Si le repère ne peut pas être lu, aucune note
n'est appliquée : l'ouverture suit le repli prévu en cas de stockage refusé (DEC-060).
Cela ne résout pas la collision de deux ouvertures de la même adresse, limite déjà déclarée dans l'architecture.

## Le fichier d'export

```json
{
  "sauvegarde": "embedded-linux-academy",
  "format": 1,
  "exportee": "2027-02-01T19:00:00.000Z",
  "progression": { "reussites": [], "essais": [], "badges": [] },
  "derniere-lecon": { "lecon": "intro-chemin-temperature", "parcours": "introduction-linux" }
}
```

- **Même numéro et mêmes règles que sur l'appareil.** Le numéro est dans l'enveloppe ; `progression` ne contient
  que `reussites`, `essais` et `badges`. Les champs de l'enveloppe sont contrôlés eux aussi, avant de réunir les
  données ; un champ inconnu n'est pas supprimé par une copie intermédiaire.
- **Nom du fichier :** `embedded-linux-academy-2027-02-01.json`.
- **`derniere-lecon`** peut manquer. `lecon` et `parcours` suivent l'écriture d'un identifiant. Si elle est invalide, elle
  est ignorée et le reste est importé.
- **Des données illisibles téléchargées « telles quelles »** ne sont pas transformées en sauvegarde. Leur nom de
  fichier contient `donnees-illisibles`, mais le nom n'est pas un contrôle. À l'import, leur contenu passe par les
  mêmes vérifications que tout fichier : on ne suppose ni sa forme, ni l'absence de la marque `sauvegarde`.

### Les limites

| Limite | Valeur | Pour comparer |
| --- | --- | --- |
| Taille du fichier | 10 000 000 octets, sur le fichier UTF-8 effectivement exporté ou importé | Tout le lancement réussi, avec 300 essais : 86 ko |
| Essais de quiz | 20 000 | 10 par jour pendant plus de cinq ans |
| Réussites | 5 000 | Environ 100 au lancement |
| Badges | 500 | 4 au lancement |

- **À l'import,** la taille est vérifiée avant de lire, puis le nombre d'éléments avant de les contrôler.
- **La réunion** de l'appareil et du fichier respecte aussi ces limites, sinon l'import est refusé en entier.
- **Au-dessus d'une limite,** l'export est refusé avec son message. Le site continue d'enregistrer et de lire : ces
  limites ne bloquent jamais une réussite.

## Changer de format

- **Quand passer à 2 ?** Dès qu'un champ est ajouté, retiré ou change de sens, **et dès qu'une valeur ou une limite
  nouvelle est permise**, par exemple une nature « défi ». Une ancienne page ne comprendrait pas la nouveauté : elle la
  perdrait en récrivant, ou dirait les données illisibles au lieu de « format plus récent ».
- **Une conversion par numéro :** de 1 à 2, puis de 2 à 3. Un très ancien document passe par toutes, l'une après
  l'autre. Chaque conversion est une règle : elle reçoit un document et en rend un autre.
- **Aucune conversion n'est retirée.**
- **Un exemple de chaque format publié** reste dans les essais. Chaque livraison doit le relire sans rien perdre
  (`OPS-001-F03`).
- **Une donnée absente de l'ancien format** n'est jamais inventée. La conversion la note comme inconnue.

## Les données du hors connexion

**Produites avec le site :**

| Fichier | Champs |
| --- | --- |
| `version.json` | `version` (par exemple `1.2.0`) et `liste`, le nom de la liste |
| Liste hors connexion | `version` ; `fichiers` : adresse, empreinte et taille ; `socle` ; `lecons` et `projets` : leurs fichiers ; `retraits` et `renvois`, tirés de la liste des identifiants |

L'empreinte est un calcul SHA-256 que le navigateur sait faire seul. Les adresses sont écrites après la racine du
site. Une adresse qui sort de cette racine est refusée.

**Gardées sur l'appareil :** `active`, `precedente`, `a-eviter` et `preparation` (une version chacune), et `complets` :
pour chaque version, le socle, les leçons et les projets vérifiés au moment de l'écriture ; les fichiers sont revérifiés
avant d'annoncer « Disponible » ou d'activer. Ces données se reconstruisent : si leur forme change, elles sont refaites,
pas converties ; le nouveau service worker lit d'abord l'ancienne forme (DEC-060) et ne devine pas la version. La
progression n'est jamais concernée.

**Comparer deux versions :** nombre par nombre. `1.10.0` est donc plus récente que `1.9.0`.

**À arbitrer, signalé à la relecture de ce modèle, pas décidé :**

- Un champ `format`, 1 au lancement, dans `version.json` et dans la liste hors connexion, un format inconnu n'étant ni
  préparé ni activé. Il faudrait aussi dire ce que voit alors l'élève, et comment la préparation reprend.
- La reprise, sans nouvelle demande, d'une leçon ou d'un projet demandé mais pas encore complet, quand la préparation a
  échoué ou est dépassée. Cela modifierait DEC-033, qui ne prépare que les unités déjà disponibles. Le réessai par
  l'élève (DEC-032) et l'ajout à la version en préparation (DEC-060) sont déjà acquis.

## Choix acceptés (DEC-061)

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Champs en français, comme les fiches ; **suit DEC-060** | Une personne peut lire son propre fichier. | Noms anglais. |
| Champ inconnu refusé dans un format connu | Le perdre sans le dire serait pire. | L'ignorer. |
| Tout nouveau champ augmente le format ; **précise DEC-018** | Une ancienne page ne peut rien effacer sans le savoir. | Ajouter des champs facultatifs sans changer de numéro. |
| Même numéro de format sur l'appareil et dans l'export | Une seule série de conversions. | Deux numéros. |
| Repère d'effacement dans les notes de passage ; **complète DEC-060** | Une note survivant au nettoyage ne peut plus servir après l'effacement. | Compter seulement sur sa suppression immédiate. |
| Limites : 10 Mo, 20 000 essais, 5 000 réussites, 500 badges ; **complète DEC-019** | Très au-dessus d'un usage normal, et essayé sous Chrome. | Des limites plus basses. |
| Fichier d'export lisible, sans chiffrement | L'élève voit ce qu'il contient ; un mot de passe perdu perdrait tout. | Le chiffrer. |

## Tests

Les cas de recette sont déjà décrits, **pas exécutés** : TEST-USER-001-17 à 43, TEST-USER-001-56 et
TEST-EDU-002-59 à 63. DEC-061 y ajoute TEST-USER-001-57 à 61, écrits dans `USER-001-F02` et `F03`. Les règles à couvrir :

| Contrôle | État initial → action → résultat attendu |
| --- | --- |
| Champs et nombres | Format connu, champ inconnu, score fractionnaire, date impossible ou `version` sur une leçon → lire ou importer → refus, données en place intactes. Un format plus récent est reconnu avant ces contrôles |
| Résultat de quiz | 2 réponses justes sur 3, seuil 80, `reussi: true` → importer → refus. Une version de contenu entière supérieure à 9 999 n'est pas refusée pour cette seule raison |
| Export et import | Export valide → importer deux fois → mêmes essais et acquis. Au maximum exact de chaque limite : accepté ; un élément ou un octet de plus : refus entier, avant modification |
| Au-dessus des limites | Progression locale au-dessus d'une limite → réussir un quiz puis rouvrir → essai et acquis conservés ; export refusé avec le message existant, sans retrait de données |
| Téléchargement brut | Données illisibles → télécharger → contenu inchangé. À l'import, un simple renommage ne suffit pas : contenu incomplet ou marque seule refusés ; un contenu réellement conforme suit les règles ordinaires |
| Note survivante | A écrit une note ; B efface ; la suppression de la note échoue → ouvrir sa destination → note périmée, jamais appliquée ; stockage illisible → repli ordinaire |
