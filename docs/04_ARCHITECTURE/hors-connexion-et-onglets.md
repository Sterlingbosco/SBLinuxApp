# Hors connexion et onglets

Phase documentaire 4 · **Accepté le 28 décembre 2026 (DEC-060), rien n'est développé** · Complète l'[architecture
du code](architecture-du-code.md), qui explique les mots employés ici. Fiches : `UI-001-F01`, `CORE-001-F02`,
`CORE-001-F03`, `CORE-001-F04`.

**À qui sert ce document ?** À la personne qui écrira ces deux parties, les plus délicates du site. Il répond à
deux questions : comment une page sait d'où vient l'élève, et comment le site change de version sans rien casser.

## 1. Savoir d'où vient l'élève

**Exemple.** Karim étudie la leçon 10. Il cherche un mot et ouvre la leçon 9 pour relire une explication.
« Reprendre » doit toujours proposer la leçon 10. La leçon 9 est alors une page **protégée** : l'ouvrir ne change
pas « Reprendre ». Une page qui le change est **ordinaire**.

### C'est le lien choisi qui décide

Chaque lien entre deux pages du site a une sorte. Elle est fixée dans les gabarits, jamais par l'auteur d'une
leçon.

| Sorte de lien | Liens concernés | Page d'arrivée |
| --- | --- | --- |
| **Protège** | Rechercher, depuis une leçon ou une étape ; Glossaire, depuis une leçon, une étape ou une page de projet ; leçon ouverte depuis une définition ; leçon conseillée par une étape ou une page de projet | Protégée |
| **Transmet** | Depuis la recherche, le glossaire ou les ressources : contenus, Rechercher, Glossaire et Ressources. Depuis une page de projet : Ressources | Comme la page de départ |
| **Remet à ordinaire** | **Tous les autres liens.** Par exemple : Accueil, Parcours, Sauvegarde, barème, Retour au plan ; leçon précédente, suivante ou ouverte depuis un plan ; Rechercher, depuis une page de projet ; Ressources, depuis une leçon ou une étape | Ordinaire |

### Comment l'information passe

1. **La page de départ laisse une note :** le chemin visé, « protégée » oui ou non, l'heure et le repère
   d'effacement (DEC-061). Rien d'autre,
   jamais les mots cherchés.
2. **Où ?** Pour un clic simple, dans l'onglet (sessionStorage). Pour un nouvel onglet, dans localStorage, avec
   **une note par ouverture** : trois Ctrl + clic rapprochés ne se mélangent pas.
3. **La page d'arrivée lit la note** qui porte son chemin, puis l'efface. Une note de plus de dix secondes, ou
   dont l'heure est dans le futur, ne sert jamais. Une note dont le repère a changé non plus. Cette durée sera mesurée sur un téléphone lent. **Chaque page
   du site efface à son ouverture toutes les notes périmées,** même celles d'une autre page. Si l'élève ne revient
   pas, une note peut donc rester sur l'appareil.
4. **Elle garde la réponse dans son entrée d'historique.** Le rechargement et Retour la retrouvent. Une entrée qui
   a déjà une réponse la garde. Un lien `#`, une nouvelle recherche ou un `#` modifié à la main crée ou remplace
   une entrée : elle reçoit aussitôt la même réponse, **même si le `#` est identique**. L'entrée garde aussi
   l'identifiant du lien quitté, jamais les mots cherchés, pour y replacer le focus au Retour.
5. **Ensuite seulement,** une leçon ordinaire devient la dernière leçon ouverte. C'est vrai quand on l'ouvre ou la
   recharge. Y revenir par Retour ou Suivant du navigateur ne change rien, que la page ait été gardée ou non.

Les pages « adresse changée » et « connexion nécessaire » gardent la réponse et la transmettent.

**S'il n'y a pas de note,** la page regarde l'adresse de la page précédente, donnée par le navigateur. Elle suffit
quand le type de page décide seul : d'une leçon ou d'une étape vers la recherche ; d'une leçon, d'une étape ou
d'un projet vers le glossaire ; d'une étape ou d'un projet vers une leçon. Le gabarit règle le navigateur pour
donner cette adresse à nos pages seulement (`same-origin`), jamais à un autre site (DEC-029).

### Ce qui n'est pas résolu

- **Menu du navigateur, « Ouvrir dans un nouvel onglet ».** Le site ne voit pas ce choix : aucune note n'est
  laissée. De la recherche, du glossaire, des ressources ou d'une leçon vers une leçon, la page est donc
  ordinaire.
- **Stockage refusé.** Même résultat, sauf quand l'adresse de la page précédente suffit.
- **Même adresse ouverte deux fois en dix secondes.** Une autre ouverture peut prendre la note à la place de la
  bonne page.

Une erreur ne touche que « Reprendre ». Elle ne change jamais une réussite.

### Ce que l'essai a montré

Essai jetable du 28 décembre 2026, sous Windows, dans Chrome sans fenêtre, avec des clics simulés, de petites
pages et un serveur local. Il suit la partie « Reprendre » de TEST-UI-001-11, sans nouveau terme tapé après
Retour.

| Action | Résultat |
| --- | --- |
| Leçon 10 → recherche en nouvel onglet, deux recherches, rechargement → leçon 9 | Protégée ; « Reprendre » reste à 10 |
| Leçon 9 → lien `#` de la page, rechargement | Protégée |
| Leçon 9 → « précédente » → leçon 8 | Ordinaire ; « Reprendre » passe à 8 |
| Retour jusqu'à chaque recherche, puis leçon 7 | Protégées ; « Reprendre » reste à 8 |
| Trois Ctrl + clic rapprochés depuis la recherche | Trois leçons protégées ; aucune note restante |
| Parcours → recherche → leçon 9 | Ordinaires ; « Reprendre » passe à 9 |

Un essai plus simple a aussi montré que la note passe avec le clic du milieu et Ctrl + Entrée. Il employait une
première forme de la note, une seule pour tout le navigateur.

**Pas essayés :** l'absence de note, le vrai menu du navigateur et un stockage refusé ; Safari, Firefox, un
téléphone et le site installé ; glossaire, ressources, étapes et pages de projet ; nouveau terme après Retour ;
même `#` cliqué deux fois ; page gardée par le navigateur au Retour ; focus sur le lien quitté ; pages « adresse
changée » et « connexion nécessaire ».

## 2. Le hors connexion et les versions

**Deux choses différentes.** Le **service worker** est le programme qui répond sans réseau. La **version active**
est celle des pages à ouvrir. Un nouveau service worker ne change donc pas les pages.

### Ce que la fabrication produit

- **Des fichiers dont le nom contient l'empreinte :** scripts, styles, images, polices, données des activités,
  catalogue et index. Deux versions ne se mélangent pas.
- **Des fichiers à adresse fixe :** pages, `version.json`, manifeste, icônes, service worker.
- **`version.json` :** son numéro de format, le numéro de la version publiée et le nom de sa liste. La liste porte le même
  champ ; un format inconnu n'est ni préparé ni activé (DEC-064).
- **Une liste hors connexion par version :** les fichiers du **socle** (le minimum commun à toutes les pages), de
  chaque leçon et de chaque projet, avec leur empreinte ; les retraits et les renvois.

L'hébergeur permet au navigateur de garder un fichier dix minutes. `version.json`, la liste et les pages sont donc
demandés sans cette copie.

### Garder une leçon

1. La page demande au service worker de préparer le socle et la leçon.
2. Il télécharge chaque fichier et vérifie son empreinte. Une page d'erreur est donc refusée.
3. Il relit tout, puis écrit « complet » **en dernier**.
4. Il répond à la page, qui affiche « Disponible ». Avant toute nouvelle annonce, il vérifie que les fichiers sont
   toujours là.

**Si la page vient d'une version plus récente que la version active,** la leçon est ajoutée à la version en
préparation. Le site n'annonce ni échec, ni « Disponible ».

L'empreinte détecte un fichier abîmé ou mélangé. Elle ne protège pas d'un site déjà piégé : le pirate changerait
aussi la liste.

### Changer de version

1. À une ouverture en ligne, le site lit `version.json`.
2. La nouvelle version est préparée **à côté**, avec les leçons déjà gardées et toujours publiées. Si une version
   encore plus récente paraît, la préparation dépassée est retirée.
3. Quand tout est complet, la page propose « Ouvrir la nouvelle version ».
4. Après l'accord, le service worker vérifie de nouveau les fichiers, y compris ceux des leçons gardées
   entre-temps. S'il en manque, rien ne change et la préparation reprend. Sinon, la version active change en une
   seule opération et la page se recharge. Un numéro égal ou plus ancien n'est jamais activé. Si un autre onglet a
   déjà activé cette version ou une plus récente, la page se recharge simplement avec elle.
5. Si aucune page du site n'est ouverte, le démarrage suivant peut ouvrir la version prête sans demander.

**Aucune page ouverte ne change sans accord.**

### Répondre à une demande de page

| Cas | Réponse du service worker |
| --- | --- |
| Page gardée, avec réseau | La page gardée. Si la version publiée l'a retirée : l'explication du retrait. Si le site ne répond pas après une courte attente : la page gardée |
| Page gardée, sans réseau | La page gardée |
| Retrait déjà connu de la version active | L'explication, même si la page est encore gardée |
| Adresse changée, connue de la version active | La nouvelle page |
| Page non gardée, avec réseau | La page publiée, sans la déclarer « Disponible » |
| Page connue mais non gardée, sans réseau | « Une connexion est nécessaire pour ouvrir cette page. », avec « Réessayer » |
| Adresse inconnue, sans réseau | Le même message, puis « Elle n'est pas enregistrée sur cet appareil. Vérifiez aussi l'adresse. », avec « Réessayer » |
| Fichier demandé par une page ancienne ou plus récente | Le même nom exact, dans n'importe quel cache du projet ; sinon le réseau ; sinon un échec. Jamais un autre fichier |
| Adresse hors du chemin du site | Rien : le navigateur fait comme d'habitude |
| Cache ou base trop lents, illisibles ou en erreur | Le réseau, après une courte attente |

Si la base du hors connexion est illisible, le site ne devine pas la version. Il utilise le réseau, puis
reconstruit la base.

### Sortir d'une version défectueuse

- **Un fichier de secours**, petit et séparé du reste, fait partie du socle. Il vérifie que la page a démarré.
  Sinon, il affiche le message de `CORE-001-F04` et « Réessayer l'ouverture ».
- **« Réessayer l'ouverture »**, comme « Recharger la page » après un format plus récent, note la version active
  **à éviter**. Dans tous les onglets, chaque ouverture va alors d'abord sur le réseau, jusqu'à ce qu'une version
  plus récente soit active.
- **Rien n'est effacé.** Sans réseau, les pages gardées restent utilisables.

### Remplacer le service worker lui-même

- **Le nouveau prend la place sans attendre.** Sinon, un service worker défectueux pourrait rester. Les pages ne
  changent pas : la version active est notée à part.
- **Il reste simple :** une adresse fixe, un seul fichier, court, sans bibliothèque.
- **Il lit les caches et les notes des versions précédentes.**
- **Il comprend aussi leurs messages.** Remplacer le service worker ne retire pas un contrat employé par une page
  encore ouverte ou qu'il peut encore servir depuis ses caches. Le numéro de contrat permet de distinguer les
  demandes, pas d'abandonner celles de ces pages. Une demande réellement inconnue reste ignorée.
- **La réparation est essayée avant le lancement,** avec un second onglet ouvert : d'abord un programme en erreur,
  puis un programme qui ne répond pas.

### Les messages

La page peut demander seulement : préparer ou vérifier une leçon ou un projet ; préparer une version ; l'activer ;
noter la version active « à éviter » ; dire quelle version elle utilise. Le fichier de secours peut envoyer la
demande « à éviter » sans le reste du site.

- **Un message contient des identifiants, jamais une adresse.** Le service worker cherche lui-même les fichiers
  dans sa liste.
- **Il porte un numéro de contrat.** Une demande inconnue, ou venue d'une page hors du chemin du site, est
  ignorée.
- **Le service worker ne croit pas la page.** Avant d'activer une version, il vérifie la liste, les fichiers et le
  numéro.
- **Il accepte seulement des fichiers du chemin du site,** sans renvoi vers une autre adresse.

### Nettoyer

- **Toujours gardée :** la version active.
- **Gardée tant que la place suffit :** la précédente, c'est-à-dire la dernière qui a été active. Elle est retirée
  seulement si la place manque et qu'aucune page ne l'utilise.
- **Plus ancienne :** retirée quand on sait qu'aucune page ne l'utilise.

Le site demande à chaque page ouverte quelle version elle utilise. **Si une page ne répond pas, on garde.** Le
nettoyage ne touche que les caches portant le nom du projet et son chemin.

**Coût connu.** Le numéro de version est écrit en bas de chaque page (DEC-045). Chaque livraison change donc
toutes les pages : celles déjà gardées sont téléchargées de nouveau. Les fichiers inchangés sont repris.

## Ce que le premier lot doit essayer

1. Origine de la page : d'abord ce que donne le vrai menu du navigateur, puis tous les cas « pas essayés » de la
   partie 1 (TEST-UI-001-09, 10, 11 et 14). Aucune note ne reste après « Effacer » ni après un nouvel onglet
   bloqué, une fois le site rouvert.
2. Nouveau service worker installé alors que la version active reste l'ancienne (TEST-CORE-001-34, 38). Accord
   donné dans deux onglets, leçon gardée entre-temps (TEST-CORE-001-45). Une ancienne page peut encore préparer
   une leçon, interroger sa disponibilité et demander une activation avec son contrat, sans rechargement imposé.
3. Cache ou base en erreur ou trop lents : le site s'ouvre avec le réseau. Service worker qui ne répond plus : sa
   réparation prend la place (TEST-CORE-001-53).
4. Version défectueuse : trois liens suivis, second onglet, place refusée (TEST-CORE-001-47, TEST-OSS-001-43).
   Même chose après un format plus récent (TEST-CORE-001-43).
5. Version 1.2.0 active et 1.3.0 publiée : ouvrir une leçon et la garder (TEST-CORE-001-52).
6. Base du hors connexion effacée, cache encore présent (TEST-CORE-001-54).
7. Fichier manquant juste après une mise en ligne : la préparation échoue proprement et se reprend
   (TEST-CORE-001-24).
8. Leçon 10, puis leçon 8, puis Retour : « Reprendre » reste à 8, que la page ait été gardée ou non. Recharger :
   « Reprendre » passe à 10 (TEST-USER-001-55).

## Choix acceptés (DEC-060)

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Une  note courte par ouverture, au lieu de liens reliés à l'onglet de départ (`rel="opener"`) ; **modifie DEC-059** | Marche aussi avec Ctrl + clic et le clic du milieu. Limite : la note sert dix secondes au plus, mais peut rester dans le navigateur jusqu'à la prochaine visite. Elle montre une page ouverte et l'heure, jamais les mots cherchés. | Garder les liens reliés, sans Ctrl + clic. |
| Menu du navigateur ou stockage refusé : ouverture ordinaire quand la page précédente ne suffit pas ; **limite à DEC-026, DEC-027 et DEC-028, modifie TEST-UI-001-14** | Le site ne peut pas connaître ce choix. | Changer la règle de « Reprendre ». |
| Retour ou Suivant du navigateur ne change pas « Reprendre » ; **précise `USER-001-F01`** | Même résultat dans tous les navigateurs. | La leçon retrouvée devient la dernière ouverte. |
| Version active séparée du service worker, qui se remplace sans attendre | Une réparation arrive vite et aucune page ouverte ne change. Limite : plus de tests. | Laisser le navigateur remplacer la version. |
| Version précédente gardée tant que la place suffit ; **précise DEC-033, modifie TEST-CORE-001-46** | Protège une page ancienne que le site ne voit plus. Limite : plus de place prise. | La retirer dès qu'aucune page connue ne l'utilise. |
| Version défectueuse évitée, pas effacée ; **précise DEC-033** | L'élève garde ses leçons sans réseau. Limite : avec réseau, les ouvertures ne suivent plus la version active jusqu'à la correction. | L'effacer. |
| Fichier de secours séparé | Le message s'affiche même si le reste ne démarre pas. | Aucun message. |

## Relectures

Les avis et leurs traitements sont dans l'[architecture du code](architecture-du-code.md), qui couvre les deux
documents.

## Passation

- **Phase documentaire 5 (données), faite (DEC-061) :** forme de `version.json`, de la liste et de la base du hors connexion.
- **Report de DEC-060 :** fait dans les fiches et dans [les outils](choix-des-outils.md) ; liste dans
  l'[audit](../00_PROJECT_AUDIT.md).

## Sources

Consultées le 28 décembre 2026.

- [MDN, `sessionStorage`](https://developer.mozilla.org/en-US/docs/Web/API/Window/sessionStorage) : un stockage
  propre à chaque onglet.
- [MDN, `history.state`](https://developer.mozilla.org/en-US/docs/Web/API/History/state) : état propre à une
  entrée de l'historique.
- [MDN, service
  workers](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers) :
  installation, attente et prise en charge des pages.
