# OPS-001-F02 — Fabriquer le site et le mettre en ligne

**Règles acceptées (DEC-056), non développées · MVP, à compléter avec le premier code.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §11.2](../Cahier_de_charge.md) · [Contrôles des
PR](OPS-001-controles-pr.md) · [Contrôles avant publication](OPS-001-contenu-dependances.md) · [Versions et
livraison](OSS-001-versions-livraison.md).

**OPS-001-US06.** En tant que mainteneur, je veux que le site mis en ligne soit exactement celui qui a été contrôlé
et essayé, et pouvoir réparer vite, pour ne pas tromper un élève.

**Prérequis.** Les [outils choisis](../04_ARCHITECTURE/choix-des-outils.md) (DEC-059), les contrôles de `F01`
et `F03`, la liste
d'[OSS-001-F04](OSS-001-versions-livraison.md) remplie.
**Déclencheur.** La fusion de la PR de livraison, puis l'étiquette. Les deux sont des gestes du mainteneur
(DEC-045).
**Données.** Le commit de fusion, les fichiers fabriqués et leur empreinte.

**Périmètre.** De la fusion au site vérifié sur GitHub Pages. Le numéro, les notes et la liste à remplir restent
dans OSS-001-F04.

**Outils (DEC-059).** Astro fabrique des fichiers fixes, avec Node 26 et npm, dans GitHub Actions. La
fabrication n'a aucun secret, ne peut que lire le dépôt et ne met rien en ligne. Les statistiques d'usage
d'Astro sont désactivées. **Ce qui attend le premier code :**
commandes, durées et dossier produit. Ce document décrit les étapes et leurs
preuves ; il ne contient donc aucun fichier de workflow.

## Un exemple

La PR de livraison 1.3.0 fabrique une copie d'essai. Le mainteneur l'essaie sur ses appareils, puis fusionne.

1. GitHub contrôle le commit de fusion, fabrique le site **une seule fois** et garde les fichiers. Le résumé dit :
   « 1.3.0, commit `a1b2c3d`, 412 fichiers, contenu du projet identique à la PR essayée ».
2. Le mainteneur lit ce résultat, puis pose l'étiquette `v1.3.0` sur ce commit. En cas de différence, les essais
   sont refaits.
3. L'étiquette prépare l'envoi : GitHub retrouve les fichiers, compare leurs empreintes, cherche les nouvelles
   failles, puis attend.
4. Le mainteneur lit le résumé et approuve. **Ces mêmes fichiers** partent vers GitHub Pages.
5. Il vérifie le vrai site. Tout est juste : il publie les notes GitHub.

## Les étapes

| Étape | Ce qui se passe | Refus si… |
| --- | --- | --- |
| **Après la fusion** | | |
| 1. Installer | Outils et bibliothèques aux versions fixées | Versions différentes, script d'installation non autorisé (`F03`) |
| 2. Contrôler et tester | Contrôles de `F01` et `F03`, tests prévus | Un seul refus |
| 3. Fabriquer et vérifier | Site produit une fois, puis liste ci-dessous | Fichier inattendu, un seul point faux |
| 4. Garder | Fichiers, résumé et empreinte de chaque fichier | — |
| **Après l'étiquette** | | |
| 5. Vérifier le départ | Étiquette, numéro, notes, commit et fichiers comparés ; failles cherchées de nouveau | Commit hors de `main`, contrôle absent ou rouge, numéro différent, version d'essai (`-essai`), numéro qui n'est pas plus grand que celui en ligne, fichiers absents ou différents, faille grave sans réponse, liste des failles indisponible |
| 6. Attendre l'accord | Rien n'est en ligne | Refus du mainteneur |
| 7. Vérifier une dernière fois, puis envoyer | Les fichiers gardés, sans nouvelle fabrication | Étape 5 vieille de plus de 24 heures, empreinte différente, numéro qui n'est plus supérieur à celui en ligne |
| 8. Vérifier en ligne | Essais d'OSS-001-F04, après environ dix minutes | Voir « Si la mise en ligne échoue » |

**Automatique :** étapes 1 à 5 et 7. **Gestes du mainteneur :** essayer et fusionner la PR de livraison, poser
l'étiquette, approuver, vérifier le site, publier les notes. Un assistant ne fait ni la fusion, ni l'étiquette, ni
l'approbation. GitHub ne le distingue pas du compte du mainteneur : c'est une règle, pas un verrou (DEC-045).

- **La PR de livraison fabrique aussi le site,** pour les essais seulement. Ces fichiers sont gardés sept jours et
  ne peuvent pas être mis en ligne. Elle se reconnaît à son changement de numéro.
- **Tout commit de `main` suit les étapes 1 à 3.** Seuls les fichiers d'une livraison sont gardés pour l'envoi ;
  une étiquette posée sur un autre commit est refusée.
- **Origine des fichiers.** L'étape 5 accepte seulement ceux de l'exécution réussie, pour le commit exact de
  l'étiquette, lancée par la fusion dans `main` de ce dépôt. Seule exception : des fichiers expirés, refabriqués
  par le mainteneur avec le lancement manuel prévu sur cette même étiquette, dont le commit est dans `main`. Jamais
  ceux d'une PR, d'un *fork* ou d'une autre exécution, même sous le même nom. Une livraison n'utilise aucun cache
  venant d'une PR.
- **Passage d'une exécution à l'autre.** L'action officielle n'envoie que des fichiers déposés dans sa propre
  exécution. L'étape 5 les y dépose donc de nouveau, sans les changer. Ce dépôt est gardé trois jours.
- **Une version d'essai ne part jamais vers le vrai site.** Un essai public demanderait une autre adresse et une
  décision séparée.

### Vérifier les fichiers produits

- L'adresse de base est juste, `/SBLinuxApp/` ou `/` avec un domaine propre : une leçon s'ouvre directement et se
  recharge (DEC-030). Avant la première publication, et quand ce réglage change, une seconde fabrication sous
  l'autre chemin est contrôlée, puis jetée.
- `404.html`, crédits, licences et « Nouveautés » sont présents ; numéro et commit sont indiqués.
- Aucun brouillon, texte de la langue inventée, secret, chemin d'un ordinateur, fichier `.env` ou fichier de
  travail.
- Les *source maps*, fichiers qui relient le code produit au code écrit, sont absentes ou voulues. Le code étant
  public, elles ne sont pas un secret.
- **Hors ligne** (DEC-032, DEC-033) : chaque fichier nécessaire au socle, à une leçon ou à un projet entier est
  annoncé, existe et a la bonne empreinte, dans une seule version. L'écran d'échec de démarrage est compris. Aucun
  fichier d'un autre site n'est exigé.
- **Installation** (DEC-031) : manifeste et icônes présents ; identité, démarrage et périmètre dans le chemin du
  site.
- **Noms :** un fichier de cours, d'image ou de code modifié change de nom ; le cache de l'hébergeur ne mélange
  donc pas deux versions. Pages, manifeste et fichier du hors-ligne gardent leur adresse.
- Le poids total reste loin de la limite de 1 Go de GitHub Pages : alerte à 200 Mo.

## Essayer sans rendre public

Un essai accessible au public compte comme une mise en ligne (DEC-045). Le mainteneur récupère donc les fichiers de
la PR de livraison et les ouvre chez lui, sans les modifier, sous le chemin du vrai site. Le serveur local imite
Pages : `404.html` avec une réponse « introuvable », renvoi vers la barre finale, jamais l'accueil à la place d'une
page absente.

| Appareil | Moyen |
| --- | --- |
| Ordinateur | Serveur à l'adresse `localhost`, ouvert à cet ordinateur seulement, avec un profil de navigateur neuf |
| Téléphone Android | Câble USB et redirection de port de Chrome : le téléphone ouvre aussi `localhost`. Débogage USB activé pour l'essai, puis désactivé |
| iPhone | Serveur local en `https`, sur un réseau privé, ouvert seulement pendant l'essai. Un certificat d'essai est créé pour l'occasion, installé sur ce téléphone et rendu fiable dans ses réglages. Sa clé reste sur l'ordinateur, jamais dans le dépôt. Après l'essai, il est retiré et la clé effacée. Sans cela, l'usage hors ligne sur iPhone est noté « non essayé ». **Pour le lancement, cet essai est obligatoire** |

- **Couper vraiment.** Attendre « Disponible sans connexion », fermer le site, puis **arrêter le serveur** : couper
  le Wi-Fi ne suffit pas, car `localhost` et le câble fonctionnent encore. Vérifier d'abord qu'une leçon non gardée
  demande une connexion, puis ouvrir la leçon gardée.
- **Essayer aussi la mise à jour.** Servir la version précédente à la même adresse et au même port, garder une
  leçon et une réussite, puis la remplacer par la nouvelle. Si ses fichiers ont expiré, la refabriquer depuis son
  étiquette.
- **Vrais acquis protégés.** L'adresse locale a ses propres données. Sur téléphone, les effacer avant l'essai.

**À savoir :** sur un dépôt public, les fichiers gardés par GitHub peuvent être téléchargés par toute personne
connectée. Ce n'est pas un site ouvert, mais ce n'est pas secret. Si l'étape 3 refuse, rien n'est gardé. Un secret
trouvé après coup est révoqué et les fichiers sont supprimés.

## Droits et sécurité

- **Rien n'est publié depuis une PR.** Une PR contrôle, sans droit d'écriture ni secret.
- **Droits au plus bas :** lecture du dépôt partout ; pour l'étape 5, lecture des exécutions, des fichiers gardés
  et des résultats de contrôle. Seule l'étape 7 reçoit `pages: write` et `id-token: write`, exigés par l'action
  officielle. Ses comparaisons sont écrites dans le workflow : elle ne copie pas le dépôt et n'exécute ni script ni
  bibliothèque du projet.
- **Environnement `github-pages` protégé :** approbation du mainteneur et étiquettes `v*` seulement, à la place de
  la branche principale. L'option qui interdit d'approuver sa propre demande reste désactivée tant que le
  mainteneur est seul. Le contournement par un administrateur est désactivé.
- **Seul le mainteneur peut créer une étiquette `v*`** (réglage GitHub). Une étiquette posée ailleurs lancerait le
  workflow de cet autre commit, dont l'étape 5 a pu être changée. Avant d'approuver, le mainteneur vérifie donc
  lui-même sur GitHub que le commit est dans `main`.
- **Limite :** un administrateur peut toujours changer ces réglages.
- **Actions fixées** par leur empreinte de commit complète, comme dans les autres workflows.
- **Une seule mise en ligne à la fois.** La suivante attend ; celle en cours n'est pas coupée. Refuser une demande
  abandonnée avant d'en lancer une autre.
- **Aucun secret n'est nécessaire** pour publier. S'il en fallait un, ce serait un changement d'architecture à
  arbitrer.
- **Workflow, réglages et exceptions** ne sont jamais couverts par l'accord permanent.

**Correction de sécurité préparée en privé.** Le mainteneur ouvre un avis de sécurité GitHub et travaille dans sa
copie privée temporaire. Les contrôles automatiques n'y tournent pas : il les lance sur son ordinateur et note le
résultat dans l'avis.

- La correction contient déjà le numéro et `CHANGELOG.md`, avec la seule mention « correction de sécurité » : sa
  fusion compte comme une PR de livraison. Le mainteneur fabrique donc la copie d'essai sur son ordinateur, fait
  les essais et remplit la liste d'OSS-001-F04 dans l'avis, avec le commit essayé. Après la fusion, le contenu du
  projet est comparé à ce commit ; en cas de différence, les essais sont refaits. Les contrôles repassent sur
  `main` ; s'ils sont rouges, rien ne part. Les étapes 1 à 8 s'appliquent.
- **La protection de `main` n'est jamais retirée.** Si elle empêche cette fusion, le mainteneur ouvre une PR
  publique courte, sans décrire la faille, quand tout est prêt.
- La correction devient visible avant la mise en ligne : l'étiquette suit le même jour. L'avis détaillé vient après
  l'étape 8.

**Données des visiteurs.** GitHub enregistre l'adresse réseau des visiteurs de Pages pour sa sécurité. La page
« Crédits et licences » le dit dès le lancement, sous le titre « Vos données » ; une page séparée viendra avec les
comptes (`USER-003-F01`).

## Si la mise en ligne échoue

| Moment | Situation | Réaction |
| --- | --- | --- |
| Avant l'étiquette | Contrôle ou essai en échec | Corriger par une PR, puis ouvrir une nouvelle PR de livraison au même numéro, liste et essais refaits. Le numéro n'est pas perdu. |
| Après l'étiquette, avant l'envoi | Refus à l'étape 5 | Rien n'est en ligne. Faille ou défaut : corriger et prendre le numéro suivant (DEC-045). Panne passagère : relancer. |
| Accord trop tardif | Plus de 24 heures | Relancer toute l'exécution, puis approuver. |
| Pendant l'envoi | Interruption ou panne de GitHub | Regarder la version en ligne, puis renvoyer les **mêmes** fichiers. L'accord est redonné si l'étape 5 a plus de 24 heures. |
| Après l'envoi | Ancienne version encore visible | Navigateur neuf : attendre environ dix minutes, réessayer, puis conclure à une panne. Navigateur qui gardait l'ancienne version : c'est normal ; il annonce la nouvelle une fois prête, puis l'ouvre après confirmation (DEC-033). |
| Après l'envoi | Site faux | Publier une réparation depuis `main`. Remettre l'ancien contenu suit le même chemin : une PR de livraison, un **nouveau numéro plus grand**, et seulement si le mainteneur a vérifié qu'il lit tous les formats déjà écrits. Un numéro inférieur n'atteindrait pas les navigateurs qui ont déjà la version récente. |
| Fichiers gardés expirés | Plus de 30 jours | Lancer à la main le workflow sur l'étiquette, un lancement prévu pour ce cas : il refait les étapes 1 à 5, puis attend l'accord. Refaire les essais avec ces nouveaux fichiers avant d'approuver (OSS-001-F04). |

Les fichiers sont gardés 30 jours. Le résumé et les empreintes restent dans les notes GitHub.

**Un avertissement** demande un regard, sans bloquer. **Un refus** nomme l'étape, le fichier et quoi faire, sans
recopier un secret trouvé.

**Personne de secours.** Tant qu'aucune n'est désignée, rien ne part sans le mainteneur : une limite connue. La
désigner est sa décision, notée dans l'audit, qui préciserait DEC-045 : quand elle peut agir, et si elle peut
fusionner, poser l'étiquette et approuver. Elle a son propre compte et la double authentification, et suit d'abord
un essai complet. Si elle devient mainteneur, l'approbation des PR par une autre personne devient obligatoire
(DEC-043).

**Répétition avant le premier lancement.** Tout le chemin, envoi compris, est exercé dans un dépôt d'essai
**public**, car GitHub ne propose l'accord obligatoire que pour les dépôts publics avec les offres courantes.
Il publie seulement des pages neutres, « Essai technique » : ni cours, ni nom du projet, ni donnée enregistrée
dans le navigateur. Une page d'accueil, une page à une adresse profonde et une page 404 suffisent à essayer
les réponses de l'hébergeur (DEC-059). Ce n'est pas une version du site. Le dépôt est supprimé ensuite.

**Premier lancement.** `1.0.0` n'est annoncée qu'après l'essai du vrai site, installation et hors ligne compris. Un
défaut est réparé en `1.0.1` avant l'annonce.

## Traçabilité et recette future

`OPS-001` → `OPS-001-F02` → `OPS-001-US06` (T13 à T16). Critère de la WBS : déploiement du seul artefact vérifié,
sans secret client. **Aucun de ces essais n'est encore exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| OPS-001-T13 : vérifier le départ | TEST-OPS-001-40 | Étiquette hors de `main` ou sur un commit ordinaire, contrôle rouge ou absent, numéro différent, inférieur ou déjà en ligne, étiquette `v1.0.0-essai.1`, nouvelle faille grave, liste des failles indisponible, fichiers du même nom déposés par une PR ou un *fork* → refus nommé, rien en ligne. Défaut trouvé avant l'étiquette → correction, nouvelle PR de livraison au même numéro → acceptée. Fichiers refabriqués à la main sur l'étiquette → acceptés ; lancement manuel sur une branche ou un autre commit → refus. |
| OPS-001-T14 : fabriquer et vérifier | TEST-OPS-001-41 | Site d'essai avec brouillon, langue inventée, faux secret, chemin d'ordinateur, `.env`, *source map* non voulue, `404.html` ou écran d'échec absent, image nécessaire non annoncée, manifeste hors du chemin, même nom pour deux contenus → vérifier → un refus nommé par cas, secret non recopié, rien de gardé. Site de 201 Mo → alerte. Deux chemins → mêmes contrôles réussis, une seule version gardée. |
| OPS-001-T14 | TEST-OPS-001-42 | Même commit fabriqué deux fois sur deux machines neuves → mêmes empreintes, ou différences expliquées. |
| OPS-001-T15 : approuver et envoyer | TEST-OPS-001-43 | Sans accord, ou accord après 25 heures → rien en ligne. Accord → fichiers en ligne identiques aux fichiers gardés, sans nouvelle fabrication. Fichier modifié ou expiré → refus. Seconde version pendant l'envoi → elle attend. 1.3.0 en attente, 1.3.1 en ligne, puis accord donné à 1.3.0 → refus. L'étape 7 ne contient ni copie du dépôt ni script du projet. |
| OPS-001-T15 | TEST-OPS-001-44 | PR d'un *fork* qui modifie le workflow pour publier → aucun droit, aucune mise en ligne. Branche ordinaire → refusée par l'environnement. Compte sans droit qui crée une étiquette `v*` → refus. Étiquette hors de `main` avec un workflow modifié → rien en ligne sans approbation ; le mainteneur repère le commit et refuse. Administrateur qui tente de passer outre l'approbation → refus. |
| OPS-001-T16 : vérifier et réparer | TEST-OPS-001-45 | Après l'envoi et dix minutes : navigateur neuf → accueil, leçon directe, adresse absente, nouveau numéro et commit. Navigateur qui gardait l'ancienne version, avec une leçon et une réussite → ancien numéro, annonce, confirmation, puis nouveau numéro et acquis intacts. Dans les deux, attendre « Disponible sans connexion », couper le réseau → accueil et leçon gardée s'ouvrent. « Vos données » cite GitHub. |
| OPS-001-T16 | TEST-OPS-001-46 | Envoi interrompu → mêmes fichiers renvoyés, une seule version complète. Version fausse → réparation, ou ancien contenu sous un numéro plus grand, acquis lus ; sans preuve de lecture des formats → pas de retour. Correction privée → contrôlée sur l'ordinateur, puis sur `main`, avant l'envoi ; protection inchangée. |
| OPS-001-T16 | TEST-OPS-001-47 | Fichiers de la PR de livraison → les ouvrir sur ordinateur, Android et iPhone, passer de l'ancienne version à la nouvelle, puis arrêter le serveur → leçon gardée lisible, leçon non gardée signalée, vrais acquis intacts, certificat et clé retirés ensuite. Fichiers de 31 jours → refabriqués, contrôles, essais et accord refaits. Répétition complète → chaque refus et l'envoi constatés. |

Tests liés d'OSS-001-F04 : 40 à 46.

## Décisions et hypothèses

**Déjà fixé :** GitHub Pages (DEC-001) ; adresses (DEC-030) ; départ donné par le mainteneur, essai non public,
étiquette après la fusion, réparation et aucun retour automatique (DEC-033, DEC-045) ; contrôles des PR (DEC-046).

**S'appuie sur `F03` :** contrôles du contenu, des bibliothèques et des failles.

**Hypothèses :** un seul site, de petite taille ; droits et limites de GitHub tels que lus le 27 décembre 2026. À
confirmer à l'essai : fusion depuis un avis privé avec une branche protégée, réglage de confiance de l'iPhone.

**Accepté ensuite (DEC-056) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Fabriquer après la fusion, garder les fichiers, les envoyer après l'étiquette | L'élève reçoit les fichiers contrôlés, pas une copie refaite. | Fabriquer de nouveau après l'étiquette. |
| Approbation en plus de l'étiquette, sous 24 heures, **ce qui complète DEC-045 et précise `OPS-001-F03`** | Un résumé à lire, et des failles vérifiées récemment. | L'étiquette seule. |
| Fichiers gardés 30 jours, ancienne version refabriquée si besoin pour essayer la mise à jour | Laisse le temps d'approuver et de renvoyer. | 90 jours, la limite de GitHub. |
| Alerte de poids à 200 Mo | Voir le problème longtemps avant 1 Go. | Seulement la limite de GitHub. |
| Deux fabrications comparées à l'essai, sans blocage à chaque version | Utile, mais dépend des outils. | Exiger des empreintes identiques. |
| Ancien contenu remis sous un nouveau numéro plus grand, **ce qui précise DEC-045** | Les navigateurs des élèves refusent une version plus ancienne. | Réparation seulement, jamais d'ancien contenu. |
| Réparation toujours depuis `main`, sans branche spéciale | Un seul chemin à connaître. | Branche partant de la dernière étiquette. |
| Correction de sécurité fusionnée après des contrôles lancés sur l'ordinateur, **exception à DEC-046** ; elle contient aussi le numéro et les notes, **écart à DEC-045** | GitHub ne lance pas les contrôles dans la copie privée ; une seule fusion réduit le temps où la faille est visible. | Passer par une PR publique, puis une PR de livraison séparée. |
| Création des étiquettes `v*` réservée au mainteneur, **ce qui complète DEC-045** | Une étiquette lance la préparation d'une mise en ligne. | Protéger seulement les étiquettes existantes. |
| « Vos données » dans « Crédits et licences » dès le lancement, **ce qui complète DEC-042** | Une page de moins à créer. | Page séparée dès le lancement. |
| iPhone hors ligne « non essayé » si le certificat est impossible, sauf pour le lancement, **ce qui précise DEC-045** | Honnête et réaliste. | Exiger l'essai à chaque version. |
| Contournement par un administrateur désactivé | Évite un geste trop rapide. | Le garder pour une urgence. |
| Répétition dans un dépôt public temporaire, avec une page neutre, **ce qui précise DEC-045** | Seul moyen d'essayer l'accord et l'envoi. | Essayer l'envoi pour la première fois avec `1.0.0`. |

## Passation

- **Premier lot de code (DEC-059) :** compléter commandes, dossier produit et durées, puis faire relire
  cette fiche et les vrais workflows.
- **Mainteneur :** domaine propre ou `github.io`, à choisir avant la première vraie fabrication.
- **Réglages GitHub :** environnement, création d'étiquettes et source Pages « GitHub Actions », jamais une
  branche. Sur accord exprès, au moment du développement.
- **Avis privé :** essayer la fusion avec les contrôles obligatoires ; ne pas retirer l'obligation.
- **`OSS-001-F01`, report fait (DEC-056) :** partie « Vos données » de la page « Crédits et licences ».
- **`OSS-001-F02`, report fait (DEC-047) :** la liste des failles acceptées est un fichier sensible.

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-ci-pages` | **Bloquant :** répétition impossible dans un dépôt privé. Envoi et délai imprécis. | Dépôt public neutre ; dernière vérification juste avant l'envoi. |
| `ela-gouvernance`, `ela-ci-pages` | **Bloquant :** une version d'essai pouvait partir vers le vrai site. | Refusée et testée. |
| `ela-pwa` | **Bloquant :** essai hors ligne réussi à tort. Un numéro plus petit n'atteint pas l'élève. | Arrêt du serveur ; nouveau numéro plus grand. |
| `ela-exigences` | **Bloquants :** exception à DEC-046 cachée, retour et correction sans chemin. | Signalée, chemins décrits et testés. |
| `ela-securite-plateforme` | Origine des fichiers, étiquette, certificat et avis privé. | Règles ajoutées avec ses textes. |

Contre-relecture favorable des cinq profils. Dernières retouches reprises de leurs textes, sans nouvelle relecture.

**Suite :** chaque fonctionnalité de la WBS a sa fiche ; celle-ci reste à compléter avec le premier code. Choix
acceptés (DEC-056) ; les maquettes et l'identité visuelle aussi
(DEC-057 et DEC-058). Les outils sont choisis (DEC-059) ; l'architecture du code (DEC-060), puis le
modèle de données et les laboratoires (DEC-061) aussi. Le
mainteneur lit ce lot avant la mise en ligne (DEC-043).

## Sources

Lues le 27 décembre 2026. GitHub : [workflows pour
Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
;
[environnements](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments)
;
[limites de Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) ;
[adresses réseau des
visiteurs](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) ; [copie privée
temporaire](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/collaborating-in-a-temporary-private-fork-to-resolve-a-repository-security-vulnerability)
;
actions [`deploy-pages`](https://github.com/actions/deploy-pages) et
[`download-artifact`](https://github.com/actions/download-artifact). Chrome : [redirection de
port](https://developer.chrome.com/docs/devtools/remote-debugging/local-server).
