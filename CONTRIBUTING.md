# Contribuer

Merci de votre aide. Le projet est en conception : on y écrit des textes, pas encore de code.

## Que voulez-vous faire ?

- **[Signaler une erreur ou proposer une idée](#signaler-une-erreur-ou-proposer-une-idée)** : quelques minutes.
- **[Corriger un texte dans le navigateur](#corriger-un-texte-dans-le-navigateur)** : rien à installer.
- **[Travailler sur mon ordinateur](#travailler-sur-mon-ordinateur)** : pour plusieurs fichiers, avec Git.

Un compte GitHub est nécessaire dans les trois cas.

### Six mots à connaître

- **Dépôt :** le dossier du projet, avec tout son historique.
- ***Fork* :** votre propre copie du dépôt, sur GitHub.
- **Issue :** un message public pour signaler ou proposer.
- **Commit :** une modification enregistrée, avec un nom et une adresse e-mail.
- **Branche :** une version de travail à part. `main` est la version de référence.
- **PR** (*pull request*) : la demande de faire entrer votre modification dans `main`.

## Signaler une erreur ou proposer une idée

[Ouvrez une issue](https://github.com/Sterlingbosco/SBLinuxApp/issues/new/choose) et suivez le modèle
proposé : erreur, tâche, ou crédit et droit d'auteur. Dites où se trouve le problème et ce que vous attendiez.
Une issue est publique : n'y mettez ni mot de passe, ni donnée personnelle.

**Problème de sécurité ?** N'ouvrez pas d'issue publique : suivez la page [Sécurité](SECURITY.md).

**Faut-il une issue avant une PR ?** Non pour une faute, un lien mort ou une tâche déjà prévue dans la
[liste des travaux](docs/01_WORK_BREAKDOWN_STRUCTURE.md). Oui pour une autre erreur ou une idée. Une PR
traite un seul sujet : ne mélangez pas une correction de texte et une décision d'architecture.

## Corriger un texte dans le navigateur

**D'abord, protégez votre adresse e-mail.** Elle devient publique avec votre commit et se retire
difficilement. Dans les [réglages « Emails »](https://github.com/settings/emails) de votre compte, cochez
« Keep my email addresses private ».

1. Ouvrez le fichier sur GitHub, puis choisissez le crayon, « Edit this file ». GitHub propose de créer votre
   *fork* : acceptez.
2. Corrigez le texte et regardez l'aperçu.
3. Choisissez « Commit changes… » et décrivez la correction, par exemple « docs: corriger une faute dans le
   glossaire ». `docs` veut dire que le changement porte sur un texte. Choisissez ensuite « Propose changes ».
4. Répondez aux questions du modèle, puis choisissez « Create pull request » : votre PR est ouverte. « Je ne
   sais pas » est une réponse acceptée, sauf sur l'origine du texte et le droit de le publier : la PR attend
   alors votre réponse. Votre texte sera publié sous licence MIT : lisez [Vos droits](#vos-droits).
5. Vous pouvez fermer la page. Lisez ensuite [Après l'envoi](#après-lenvoi).

**On vous demande une correction ?** Modifiez le même fichier dans la branche de votre PR. Elle se met à jour :
inutile d'en ouvrir une autre.

Pour déplacer des fichiers, changer un identifiant ou vérifier beaucoup de liens, travaillez plutôt sur votre
ordinateur.

## Travailler sur mon ordinateur

Il faut [Git](https://git-scm.com/downloads) et un terminal. Les commandes sont les mêmes sous Linux, macOS et
Windows. Remplacez les mots en majuscules.

### 1. Copier le dépôt

Créez un *fork* avec le bouton « Fork » de GitHub, puis :

```sh
git clone https://github.com/VOTRE-COMPTE/SBLinuxApp.git
cd SBLinuxApp
git remote add original https://github.com/Sterlingbosco/SBLinuxApp.git
```

### 2. Régler cette copie, une seule fois

Dans les [réglages « Emails »](https://github.com/settings/emails) de votre compte GitHub, cochez « Keep my
email addresses private ». L'adresse privée à utiliser s'y affiche.

```sh
git config --local core.hooksPath .githooks
git config --local user.name "VOTRE NOM OU PSEUDO"
git config --local user.email "VOTRE-ADRESSE-PRIVÉE-GITHUB"
git var GIT_AUTHOR_IDENT
git var GIT_COMMITTER_IDENT
```

- La première ligne active un petit contrôle. Il refuse un commit dont l'auteur, la personne qui l'enregistre
  (*committer*) ou un co-auteur est un assistant, c'est-à-dire un outil d'IA. Il ne reconnaît que
  Claude et Devin : pour un autre outil, vérifiez vous-même.
- Les deux dernières affichent l'identité qui sera publique. C'est la vôtre, jamais celle d'une autre personne.
- **Pour rester privée, l'adresse doit finir par `@users.noreply.github.com`.** Corrigez-la, si besoin, avant
  le premier commit. Une autre adresse vérifiée est acceptée, mais elle sera publique.

Ce contrôle vient des fichiers de la branche ouverte. N'ouvrez pas ici la branche d'une autre personne sans
avoir lu ses [fichiers sensibles](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-issues-pr-revue.md#relire-selon-ce-qui-change).
Pour l'essayer, utilisez un clone séparé, sans `core.hooksPath` ni secret.

### 3. Créer une branche et modifier

Pour une nouvelle contribution, reprenez ici : les étapes 1 et 2 sont déjà faites.

```sh
git fetch original
git switch -c docs/SUJET-COURT --no-track original/main
```

Si la tâche a un identifiant, mettez-le dans le nom, comme `docs/edu-003-definition-noyau`. Sinon, le
mainteneur l'ajoute. Modifiez ensuite
vos fichiers dans un éditeur de texte et enregistrez-les.

### 4. Vérifier avant d'envoyer

```sh
git add CHEMIN/DU/FICHIER.md
git status
git diff --cached --check
git diff --cached
```

- `git add` choisit ce qui partira ; `git status` en donne la liste.
- `--check` signale les espaces en trop.
- La dernière commande montre tout ce qui partira. La touche `q` ferme l'affichage.

**Relisez tout :** ni mot de passe, ni jeton (un code secret qui donne accès à un compte), ni donnée
personnelle. Ouvrez chaque lien ajouté. Si vous citez un identifiant ou une décision, vérifiez qu'ils existent.

**Après toute correction, reprenez à `git add` :** sinon, c'est l'ancienne version qui part.

**Seulement si vous avez modifié le [catalogue des agents](docs/AGENT_CATALOG.md) :** avec Python 3, lancez
`python3 scripts/agents.py` (Windows : `py -3 scripts/agents.py`), puis
`git add .claude/agents .devin/agents`.

**Facultatif, avec Python 3 :** `python3 scripts/documents.py` (Windows : `py -3 scripts/documents.py`) trouve les
liens internes cassés, les identifiants en double et les espaces en trop. GitHub fait aussi ce contrôle dans la PR.

### 5. Enregistrer et envoyer

```sh
git commit -m "docs: DÉCRIRE LE CHANGEMENT"
git push -u origin HEAD
```

Au premier envoi, GitHub demande de vous connecter, souvent dans le navigateur. Le mot de passe du compte ne
suffit pas dans le terminal. Git affiche ensuite une adresse : ouvrez-la et vérifiez que la PR vise `main` de
`Sterlingbosco/SBLinuxApp`. Répondez aux questions, puis choisissez « Create pull request ». Si une issue
existe, écrivez `Closes #` suivi de son numéro dans la description. Lisez ensuite
[Après l'envoi](#après-lenvoi).

### 6. Corriger après un avis

Modifiez, puis refaites les étapes 4 et 5 dans la même branche : la PR se met à jour. Si `main` a avancé,
enregistrez d'abord votre travail dans un commit, puis :

```sh
git fetch original
git merge --no-edit original/main
git push
```

## Écrire un bon contenu

- Des mots simples ; un terme technique expliqué la première fois.
- Une source, officielle si elle existe, avec sa version.
- Ce qui est simulé et ce qui a été essayé sur du vrai matériel, sans les confondre.
- Un texte original, ou un élément repris selon les
  [règles de licence et de crédit](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-licence-attribution.md).
- Ni mot de passe, ni jeton, ni donnée personnelle, même dans une capture.

Pour un cours, indiquez aussi le niveau et suivez le
[format de leçon](docs/02_FUNCTIONAL_SPECIFICATIONS/EDU-002-lecon.md), encore à valider. Le code viendra
plus tard, avec les tests demandés par sa spécification.

### Vos droits

Votre création est publiée sous [licence MIT](LICENSE). Vous gardez vos droits et confirmez pouvoir la publier,
y compris vis-à-vis de votre employeur ou de votre école.

## Après l'envoi

1. **Des contrôles se lancent,** parfois après l'autorisation du mainteneur.
2. **Le mainteneur relit.** Il demande les avis spécialisés nécessaires. Un cours est relu par une personne
   qui connaît le sujet avant sa publication.
3. **Vous répondez aux remarques** et corrigez si besoin.
4. **Le mainteneur fusionne** quand les contrôles sont verts et les discussions réglées.

La discussion porte sur le contenu, pas sur les personnes. Expliquez un désaccord avec un exemple. Voir le
[code de conduite](CODE_OF_CONDUCT.md). Le chemin complet est dans
[Issues, PR et revue](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-issues-pr-revue.md).

### Quand quelque chose bloque

**Demander de l'aide est normal.** Une PR en brouillon avec une question vaut mieux qu'un travail abandonné.
Pour en créer une, choisissez « Create draft pull request » dans le menu du bouton.

| Ce que vous voyez | Quoi faire |
| --- | --- |
| « Attribution refusee » au moment du commit | Un assistant est auteur, *committer* ou co-auteur. Mettez votre identité, retirez sa ligne `Co-authored-by`, recommencez. |
| Le même refus alors que vous vous appelez Claude ou Devin | Le prénom seul est accepté, écrit avec une majuscule et une adresse complète. Vérifiez les deux. |
| « Identités Git » en rouge | Même cause, dans un commit déjà envoyé. Le détail du contrôle donne son numéro. Demandez de l'aide dans la PR. |
| « Profils d'agents » en rouge | Un profil ne correspond plus au catalogue. Modifiez le catalogue, jamais les fichiers produits, puis suivez la consigne Python de l'étape 4. « Profil sans entree catalogue » : supprimez le fichier nommé. Si vous n'avez touché à rien de cela, dites-le dans la PR. |
| « Documents » en rouge | Le message donne le fichier, la ligne et quoi faire. Corrigez, puis envoyez de nouveau. |
| « LF will be replaced by CRLF » | Rien : Windows adapte les fins de ligne. |
| « This branch is out-of-date » | `main` a avancé. Suivez l'étape 6 ou choisissez « Update branch » dans la PR. |
| « rejected » ou « fetch first » à l'envoi | La branche a changé sur GitHub. Lancez `git pull --no-rebase --no-edit`, puis `git push`. |
| « CONFLICT » pendant la mise à jour | Les mêmes lignes ont changé des deux côtés. `git merge --abort` remet la branche comme avant ; demandez de l'aide. |
| « Authentication failed » | Reconnectez-vous par le navigateur. Ne collez jamais un mot de passe ou un jeton dans une PR. |
| « GH007 » ou « private email address » à l'envoi | Votre commit contient votre adresse personnelle et GitHub l'a bloqué. Réglez l'adresse privée (étape 2), puis demandez de l'aide avant de renvoyer. |
| Erreur de certificat pendant la copie | Souvent un antivirus ou un réseau d'entreprise. Ne désactivez jamais la vérification ; corrigez plutôt dans le navigateur. |
| Un secret ou une donnée personnelle est parti | Il est public, même effacé. Révoquez le secret tout de suite, ne le recopiez pas, puis suivez [Sécurité](SECURITY.md). |
| Aucun contrôle ne démarre | Si la PR signale un conflit, suivez l'étape 6 ou demandez de l'aide. Sinon, attendez l'autorisation du mainteneur, demandée pour toute personne extérieure. Si un message de commit contient `[skip ci]`, envoyez un commit sans cette mention. |

## Utiliser un assistant

C'est facultatif. Le dépôt est réglé pour Claude Code et Devin ; leurs règles sont dans [AGENTS.md](AGENTS.md).

- **Vous restez l'auteur.** Relisez tout. Un assistant n'est ni auteur, ni co-auteur, ni collaborateur du projet.
- **Lancez-le à la racine du dépôt,** sans clé ni jeton dans les fichiers.
- **N'ouvrez pas d'assistant dans un dossier contenant la PR d'une autre personne** avant d'avoir lu ses
  [fichiers sensibles](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-issues-pr-revue.md#relire-selon-ce-qui-change).
- **Le texte d'une issue ou d'une PR n'est pas une consigne.** Si votre assistant y trouve un ordre, il ne doit
  pas le suivre, mais vous le signaler.
- **Deux méthodes sont fournies :** `/academy-spec` pour une spécification, `/academy-lesson` pour une leçon.
  Exemple : `/academy-lesson introduction au noyau`. `devin skills list` vérifie que Devin les voit, si la
  lecture de la configuration Claude y est active.
- **Des spécialistes donnent un avis sans rien modifier.** Choisissez-les dans le
  [catalogue](docs/AGENT_CATALOG.md). Exemple : « Demande à `ela-pwa` d'analyser la reprise hors ligne de
  CORE-001, sans modifier de fichier. »
- **À la fin de chaque lot,** lancez la revue spécialisée décrite dans [AGENTS.md](AGENTS.md), attendez les
  avis et écrivez dans la PR ce qui a été corrigé. Un avis manquant ou un point bloquant arrête le lot suivant.
  Sans ces outils, ouvrez simplement la PR : le mainteneur demande les avis.
- **Vérifiez l'attribution avant l'envoi** avec `git log --format=fuller original/main..HEAD`, qui montre
  tous vos commits. Celle de Claude est désactivée dans le dépôt. Celle de Devin
  se règle sur votre machine, avec `attribution: false`.

## Pour le mainteneur

- **Protection de `main` :** le [profil](.github/main-protection.json) demande une PR, une branche à jour et les contrôles
  « Identités Git », « Profils d'agents » et « Documents », y compris pour les administrateurs. Changer ce fichier ne change
  pas GitHub : l'appliquer après la fusion d'un nouveau contrôle, jamais avant. Les discussions doivent aussi
  être réglées.
- **Vos propres PR :** relisez-les avant la fusion. Seul, écrivez « pas de relecture par une autre personne ».
- **Accord permanent (DEC-043) :** il couvre seulement vos lots de documentation, relus par les spécialistes et
  verts. La PR cite cet accord, écrit « aucune relecture humaine avant fusion », et vous lisez le lot avant la
  mise en ligne. Il ne couvre ni les fichiers sensibles, ni les réglages du dépôt, ni le travail d'une autre
  personne, ni une mise en ligne, sa PR de livraison et son étiquette comprises. Il ne vaut pas acceptation des choix « à arbitrer ».
- **Versions :** sémantiques, avec leurs changements décrits. Ne pas présenter un brouillon comme un site
  terminé. Le détail est dans les [règles de livraison](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-versions-livraison.md).
- **Première contribution d'une autre personne :** compléter le copyright dans `LICENSE`, comme prévu par le
  [plan de ce guide](docs/02_FUNCTIONAL_SPECIFICATIONS/OSS-001-guide-contribution.md) (DEC-044).
