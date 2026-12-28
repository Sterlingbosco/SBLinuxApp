# OSS-001-F03 — Un guide pour faire sa première contribution

**Règles acceptées. [Guide](../../CONTRIBUTING.md) réécrit ; aucune personne débutante ne l'a encore essayé.**
[WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · [Cahier §§11 et 18](../Cahier_de_charge.md) ·
[Issues, PR et revue](OSS-001-issues-pr-revue.md) ·
[Licence et crédits](OSS-001-licence-attribution.md).

**OSS-001-US05.** En tant que débutant, je veux corriger une phrase sans rien installer, pour aider le
projet même si je ne connais pas Git.

**OSS-001-US06.** En tant que contributeur, je veux préparer une copie du dépôt et vérifier mon travail,
pour envoyer une PR propre dès le premier essai.

**Prérequis.** Un compte GitHub. Pour travailler sur son ordinateur : Git. Python 3 seulement pour
modifier le catalogue des agents.
**Déclencheur.** Lire « Contribuer » depuis le README, une issue ou une PR.
**Données.** `CONTRIBUTING.md` et les fichiers vers lesquels il mène.

**Périmètre.** Le plan du guide, ses étapes et ses commandes. Les règles elles-mêmes sont dans
`OSS-001-F01` et `F02` : le guide les résume et y renvoie, il ne les réécrit pas.

## Pourquoi changer le premier guide

Le premier guide était juste, mais il commençait par la configuration de Git et des identités. Une personne qui
voulait corriger une faute lisait d'abord des consignes pour assistants et pour le mainteneur.

**Le principe :** commencer par ce que la personne veut faire, puis montrer le chemin le plus court.

## Le plan du nouveau guide

| Partie | Ce qu'elle dit |
| --- | --- |
| 1. « Que voulez-vous faire ? » | Trois choix, avec un lien direct : « Signaler une erreur ou proposer une idée », « Corriger un texte dans le navigateur », « Travailler sur mon ordinateur ». Puis six mots à connaître. |
| 2. Signaler | Ouvrir une issue ; le formulaire privé pour la sécurité. |
| 3. Corriger une phrase sans rien installer | Le parcours dans le navigateur, étape par étape. |
| 4. Travailler sur son ordinateur | Copier le dépôt, le régler, modifier, vérifier, envoyer. |
| 5. Écrire un bon contenu | Simple, juste, original, avec sa source ; ce qui peut être repris. |
| 6. Après l'envoi | Contrôles, avis, corrections, fusion ; que faire si un contrôle est rouge. |
| 7. Utiliser un assistant | Facultatif. Les règles utiles et les spécialistes disponibles. |
| 8. Pour le mainteneur | Protection de `main`, réglages, accord permanent : quelques liens. |

Les trois premiers choix tiennent dans le premier écran d'un ordinateur. La personne pressée ne lit que sa
partie. Un mot technique est expliqué à sa première apparition.

**Un sujet, un endroit.** Le README présente le projet et mène au guide. `CONTRIBUTING.md` s'adresse aux
personnes. `AGENTS.md` s'adresse aux assistants. Les spécifications gardent le détail des règles.

### Les mots à connaître

| Mot | Sens |
| --- | --- |
| Dépôt | Le dossier du projet, avec tout son historique. |
| *Fork* | Votre propre copie du dépôt, sur GitHub. |
| Issue | Un message public pour signaler ou proposer. |
| Commit | Une modification enregistrée, avec un nom et une adresse e-mail. |
| Branche | Une version de travail à part. `main` est la version de référence. |
| PR | La demande de faire entrer votre modification dans `main`. |

## Parcours 1 : corriger une phrase dans le navigateur

Exemple : Lina voit « le noyau gére la mémoire » dans un document.

**D'abord, une précaution.** L'adresse e-mail enregistrée dans un commit est publique et difficile à retirer
ensuite. Dans les réglages de son compte, page « Emails », Lina coche « Keep my email addresses private ».

1. Elle ouvre le fichier sur GitHub et choisit le crayon, « Edit this file ». GitHub lui propose de créer sa
   propre copie du dépôt, un *fork* ; elle accepte.
2. Elle corrige « gére » en « gère », puis regarde l'aperçu.
3. Elle choisit « Commit changes… », écrit « docs: corriger une faute dans… », puis « Propose
   changes ». `docs` veut dire que le changement porte sur un texte.
4. Elle ouvre la PR et répond aux questions du modèle. « Je ne sais pas » est une réponse acceptée,
   sauf sur l'origine du texte et le droit de le publier : la PR attend alors une réponse avant la fusion.
5. Les contrôles se lancent, parfois après l'autorisation du mainteneur. Elle peut fermer la page.
6. Si on lui demande une correction, elle modifie le même fichier dans la branche de sa PR. La PR se met à
   jour : inutile d'en ouvrir une autre.

Ce parcours sert pour un ou deux fichiers de texte. Pour déplacer des fichiers, changer un identifiant ou
vérifier beaucoup de liens, le parcours 2 est plus sûr.

## Parcours 2 : travailler sur son ordinateur

Les commandes sont les mêmes sous Linux, macOS et Windows, dans un terminal où
[Git est installé](https://git-scm.com/downloads). Les mots en majuscules sont à remplacer.

**1. Copier le dépôt.** Créer d'abord un *fork* sur GitHub, avec le bouton « Fork », puis :

```sh
git clone https://github.com/VOTRE-COMPTE/SBLinuxApp.git
cd SBLinuxApp
git remote add original https://github.com/Sterlingbosco/SBLinuxApp.git
```

**2. Régler cette copie, une seule fois.** L'identité est la vôtre. Dans la page « Emails » de votre compte
GitHub, cochez « Keep my email addresses private » : l'adresse privée à utiliser s'y affiche.

```sh
git config --local core.hooksPath .githooks
git config --local user.name "VOTRE NOM OU PSEUDO"
git config --local user.email "VOTRE-ADRESSE-PRIVÉE-GITHUB"
git var GIT_AUTHOR_IDENT
git var GIT_COMMITTER_IDENT
```

La première ligne active un petit contrôle : il refuse un commit dont l'auteur, le *committer* (la personne
qui l'enregistre) ou un co-auteur est un assistant. Les deux dernières affichent l'identité qui sera publique.
**Pour rester privée, l'adresse doit finir par `@users.noreply.github.com`.** Une autre adresse vérifiée est
acceptée, mais elle sera publique. La corriger, si besoin, avant le premier commit.

Ce contrôle vient des fichiers de la branche ouverte : ne pas ouvrir ici la branche d'une autre personne sans
avoir lu ses [fichiers sensibles](OSS-001-issues-pr-revue.md).

**3. Créer une branche et modifier.**

```sh
git fetch original
git switch -c docs/SUJET-COURT --no-track original/main
```

Ouvrir ensuite le fichier dans un éditeur de texte, le modifier et l'enregistrer. Si un identifiant existe, le
mettre dans le nom, comme `docs/edu-003-definition-noyau`.

**4. Vérifier avant d'envoyer.**

```sh
git add CHEMIN/DU/FICHIER.md
git status
git diff --cached --check
git diff --cached
```

`git add` choisit ce qui partira. `git status` en donne la liste, `--check` signale les espaces en trop et la
dernière commande montre tout le contenu, fichiers nouveaux compris. La touche `q` ferme l'affichage. **Tout
relire :** ni mot de passe, ni jeton, ni donnée personnelle. Ouvrir aussi chaque lien ajouté.
Si le catalogue des agents a changé, suivre en plus la consigne Python écrite dans le guide.

**Après toute correction, refaire l'étape 4 depuis `git add` :** sinon, c'est l'ancienne version qui part.

**5. Enregistrer et envoyer.**

```sh
git commit -m "docs: DÉCRIRE LE CHANGEMENT"
git push -u origin HEAD
```

Au premier envoi, GitHub demande de se connecter, souvent dans le navigateur. Le mot de passe du compte ne
suffit pas dans le terminal. Git affiche ensuite une adresse : l'ouvrir pour créer la PR vers `main`. Si une
issue existe, écrire `Closes #` et son numéro dans la description.

**6. Corriger après un avis.** Modifier, puis refaire les étapes 4 et 5 dans la même branche. La PR se met à
jour toute seule. Si `main` a avancé, enregistrer d'abord son travail dans un commit, puis :

```sh
git fetch original
git merge --no-edit original/main
git push
```

## Quand quelque chose bloque

| Ce que l'on voit | Ce que cela veut dire | Quoi faire |
| --- | --- | --- |
| « Attribution refusee » au moment du commit | L'auteur, le *committer* ou un co-auteur est un assistant. | Mettre sa propre identité, retirer la ligne `Co-authored-by` de l'assistant, recommencer. |
| Le même refus alors que l'on s'appelle vraiment Claude ou Devin | Le contrôle reconnaît le prénom seul. | Mettre prénom et nom, ou un pseudo. Ce refus disparaîtra avec le contrôle prévu par [DEC-046](OPS-001-controles-pr.md). |
| « Identités Git » en rouge dans la PR | Même cause, dans un commit déjà envoyé. | Demander de l'aide dans la PR : corriger un ancien commit est délicat. |
| « Profils d'agents » en rouge | Le catalogue et les profils ne correspondent plus. | Lancer la consigne Python du guide. Si vous n'avez pas touché au catalogue, le dire dans la PR. |
| « LF will be replaced by CRLF » sous Windows | Git adapte les fins de ligne. | Rien : ce n'est pas une erreur. |
| « This branch is out-of-date » | `main` a avancé. | Étape 6, ou bouton « Update branch » de la PR. |
| « rejected » ou « fetch first » à l'envoi | La branche a changé sur GitHub, par exemple après « Update branch ». | `git pull --no-rebase --no-edit`, puis `git push`. |
| « Authentication failed » | La connexion à GitHub a échoué. | Se reconnecter par le navigateur ; ne jamais coller un mot de passe ou un jeton dans une PR. |
| Un secret ou une donnée personnelle est parti | Il est public, même effacé ensuite. | Révoquer le secret tout de suite, ne pas le recopier, puis suivre [Sécurité](../../SECURITY.md). |
| « CONFLICT » pendant la mise à jour | Deux personnes ont changé les mêmes lignes. | `git merge --abort` remet la branche comme avant ; demander de l'aide dans la PR. |
| Erreur de certificat pendant la copie | Souvent un antivirus ou un réseau d'entreprise. | Ne jamais désactiver la vérification. Demander à la personne qui gère le poste, ou prendre le parcours 1. |
| Aucun contrôle ne démarre | Le mainteneur doit l'autoriser pour une première contribution. | Attendre. |

**Demander de l'aide est normal.** Une PR en brouillon avec une question vaut mieux qu'un travail abandonné.

## Écrire un bon contenu

Le guide résume en cinq lignes :

- des mots simples ; un terme technique expliqué la première fois ;
- une source, officielle si elle existe, avec sa version ;
- ce qui est simulé et ce qui a été essayé sur du vrai matériel, sans les confondre ;
- un texte original, ou un élément repris selon les [règles de licence](OSS-001-licence-attribution.md) ;
- ni mot de passe, ni jeton, ni donnée personnelle, même dans une capture.

Il dit aussi ce que la personne accepte : sa création est publiée sous licence MIT, elle garde ses droits et
confirme pouvoir la publier.

Les cours suivent aussi le [format de leçon](EDU-002-lecon.md), encore à valider.

## Le copyright du projet

La licence cite aujourd'hui « Copyright (c) 2026 Sterlingbosco ». Chaque contributeur garde ses droits sur
ce qu'il écrit. **Règle (DEC-044) :** à la première contribution d'une autre personne, écrire « Copyright (c) 2026
Sterlingbosco et les contributeurs de SBLinuxApp ». Les noms restent visibles dans l'historique Git : pas de
liste à tenir à la main. Le texte de la licence MIT ne change pas.

## Situations particulières

| Situation | Comportement attendu |
| --- | --- |
| Lecture sur téléphone | Le guide se lit sans tableau large ni image indispensable. Le parcours 1 est conseillé sur ordinateur, mais signaler une erreur marche partout. |
| Lecteur d'écran | Titres dans l'ordre, liens compréhensibles seuls, boutons de GitHub cités par leur texte et non par leur couleur ou leur place. |
| Bouton de GitHub renommé ou interface traduite | Le guide donne aussi le but de chaque étape. Une issue suffit pour signaler le changement. |
| Personne sans compte GitHub | Limite connue de [F02](OSS-001-issues-pr-revue.md) : contact du projet à créer avant la mise en ligne. |
| Changement important déjà commencé | Ouvrir une PR en brouillon pour discuter avant de continuer. |
| Code du site, plus tard | Une partie « Lancer le site » est ajoutée avec le premier code (outils choisis par DEC-059). Rien n'est promis avant. |

## Traçabilité et recette future

`OSS-001` → `OSS-001-F03` → `OSS-001-US05` (T11, T12) et `OSS-001-US06` (T13). Critère de la WBS : dépôt
utilisable depuis un clone neuf.

**Déjà essayé le 27 décembre 2026,** par un outil, sous Windows 11 avec Git 2.54 et un clone neuf du dépôt
public : réglages du clone, branche, contrôle des espaces, commit accepté, commit avec un co-auteur assistant
refusé, contrôle des profils, mise à jour depuis `main`, puis conflit et `git merge --abort`. Envoi,
envoi refusé puis repris et prénom « Claude » : essayés avec une copie locale du dépôt, sans GitHub.
**Non essayés :** *fork* et connexion sur GitHub, PR venue d'un
*fork*, parcours dans le navigateur, Linux et macOS. Aucune personne débutante n'a encore suivi le guide.

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| OSS-001-T11 : orienter la personne | TEST-OSS-001-25 | Page du dépôt → ouvrir « Contribuer » → les trois choix visibles sans défiler à 1366 × 768 pixels, zoom 100 % ; chaque lien mène à sa partie. |
| OSS-001-T11 | TEST-OSS-001-26 | 360 px, puis clavier et lecteur d'écran → trouver comment signaler une erreur → ordre des titres logique, liens compris hors contexte, rien d'indispensable dans une image. |
| OSS-001-T12 : corriger sans installer | TEST-OSS-001-27 | Personne qui n'a jamais contribué, compte neuf, fichier avec une faute → suivre le parcours 1 sans aide orale, puis répondre à une demande de correction → une seule PR, mise à jour, adresse e-mail privée. Noter chaque hésitation et corriger le guide. |
| OSS-001-T13 : travailler sur son ordinateur | TEST-OSS-001-28 | Linux, macOS et Windows, dossier vide, *fork* neuf, première connexion → modifier un fichier et en créer un autre en suivant le parcours 2 → les deux visibles avant l'envoi, PR ouverte, contrôles verts, rien d'autre changé. |
| OSS-001-T13 | TEST-OSS-001-29 | Clone réglé → commit avec un co-auteur assistant → refus ; suivre le tableau → commit accepté. Nom « Claude » seul avec l'adresse d'une personne → accepté une fois DEC-046 appliquée (TEST-OPS-001-12), refusé avant ; prénom et nom → accepté. |
| OSS-001-T13 | TEST-OSS-001-30 | PR ouverte, `main` a avancé sur les mêmes lignes → mise à jour → conflit ; `git merge --abort` → branche comme avant, travail intact. « Update branch » sur GitHub, puis envoi local → refus ; suivre le tableau → envoi réussi. |
| OSS-001-T13 | TEST-OSS-001-32 | PR avec « Identités Git », puis « Profils d'agents » en rouge → suivre le tableau → cause comprise, aide demandée ou contrôle vert. |
| OSS-001-T13 | TEST-OSS-001-33 | Première contribution d'une autre personne → PR sur la ligne de copyright, lue par le mainteneur → seule cette ligne change dans `LICENSE`. |
| OSS-001-T11 | TEST-OSS-001-31 | Guide, README, `AGENTS.md` et modèles GitHub → comparer → aucune règle contradictoire, chaque renvoi ouvre la bonne partie. |

## Décisions

**Déjà fixé :** outils jamais auteurs (DEC-005) ; licence et crédits (DEC-042) ; chemin d'une modification et
fichiers sensibles (DEC-043).

**Hypothèse :** beaucoup de premières contributions seront des corrections de texte.

**Accepté ensuite (DEC-044) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Commencer par « Que voulez-vous faire ? » | Chacun ne lit que ce qui lui sert. | Garder l'ordre actuel, par outil. |
| Parcours sans installation présenté en premier | Une faute se corrige en quelques minutes. | Exiger Git pour toute contribution. |
| Parcours sur ordinateur par *fork*, commandes complètes | Marche sans droit sur le dépôt. | Renvoyer à la documentation de GitHub. |
| Tableau « Quand quelque chose bloque » | Les échecs fréquents ont une réponse. | Répondre au cas par cas dans les PR. |
| Partie « assistants » facultative, placée vers la fin | On peut contribuer sans eux. | La laisser au début. |
| Copyright « Sterlingbosco et les contributeurs » dès la première contribution extérieure | Reconnaître que chacun garde ses droits. | Garder le seul nom actuel. |

## Revue spécialisée

Profils consultés en lecture seule sur le texte complet : `ela-pedagogie`, `ela-gouvernance`,
`ela-exigences`, `ela-securite-plateforme`. Aucun point bloquant. Corrections reprises :

- adresse e-mail protégée avant la première étape, relecture complète avant l'envoi ;
- mots expliqués, première connexion, correction après un avis dans le navigateur ;
- blocages ajoutés : envoi refusé, connexion, secret publié, personne prénommée comme un assistant ;
- droits du contributeur rappelés ; tests rendus précis et complétés.

Contre-relecture par `ela-pedagogie`, `ela-gouvernance` et `ela-securite-plateforme` : conforme, dernières
précisions reprises. Ces avis ne valent pas validation humaine.

## Passation

- **Suite de DEC-044 :** `CONTRIBUTING.md` suit ce plan. Tout changement du guide passe par une PR lue par le
  mainteneur, car c'est un fichier sensible. `LICENSE`, sensible aussi, ne change qu'à la première contribution extérieure.
- **`OSS-001-F04` :** versions et notes de livraison ; la dernière étape du premier guide y est reprise.
- **`OPS-001-F01` :** contrôle automatique des liens et des identifiants, pour que chacun puisse le lancer ;
  contrôle d'attribution qui ne refuse pas une personne prénommée Claude ou Devin.
- **Mainteneur :** trouver une personne débutante pour suivre le parcours 1.
- **Premier lot de code (DEC-059) :** partie « Lancer le site », avec Node 26 et npm.

**Suite :** `OSS-001-F04`, versions et notes de livraison.

## Sources

Consultées le 27 décembre 2026.

- GitHub, [modifier un fichier](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files) :
  copie du dépôt et PR créées depuis le navigateur.
- GitHub, [adresse e-mail des commits](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address) :
  garder son adresse privée.
- GitHub, [copier un dépôt](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/fork-a-repo) et
  [le mettre à jour](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/syncing-a-fork).
- GitHub, [guide de contribution](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors) :
  où il est affiché.
- Git, [`git switch`](https://git-scm.com/docs/git-switch), [`git diff`](https://git-scm.com/docs/git-diff) et
  [`git merge`](https://git-scm.com/docs/git-merge).
