# USER-003-F01 — Un compte, seulement si on le veut

**Règles acceptées (DEC-053), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §§10.4 et 10.5](../Cahier_de_charge.md) · [Synchronisation](USER-003-synchronisation.md) ·
[Sauvegarde](USER-001-sauvegarde-locale.md) · [Exploitation](OPS-001-exploitation.md).

**USER-003-US01.** En tant qu'apprenant, je veux créer un compte si j'utilise plusieurs appareils, pour y retrouver
ma progression, et pouvoir le supprimer facilement.

**Prérequis.** Un service distant décidé, financé et exploité (`OPS-001-F04`). **Il n'existe pas.** Un domaine
propre au projet : sur `github.io`, les autres sites du même compte partagent le stockage du navigateur
(`CORE-001-F01`).
**Déclencheur.** « Créer un compte » ou « J'ai déjà un compte », dans la partie « Sauvegarde » de l'accueil. À la
première visite, seul le second s'affiche, près de l'import.
**Données.** Adresse e-mail, dates de création et de dernière connexion, appareils connectés, accords datés.
L'adresse réseau sert seulement à limiter les abus, pour une durée fixée par `OPS-001-F04`.

**Périmètre.** Créer, ouvrir, fermer et supprimer un compte. Ce qui est envoyé et la réunion des appareils sont
dans `USER-003-F02`. Ni page publique, ni classement, ni messagerie.

## Un exemple

Yann suit les cours sur son téléphone, sans compte. Il achète un ordinateur. Sur son **téléphone**, il ouvre
d'abord « Sauvegarde ». Une fois le compte ouvert, il choisira « J'ai déjà un compte » sur l'ordinateur.

1. La page propose deux moyens : **un fichier**, sans compte, ou **un compte**.
2. Il choisit le compte et lit : « Nous gardons votre adresse e-mail, les dates de connexion, la liste de vos
   appareils, vos accords et, pour peu de temps, des données techniques contre les abus. Votre progression
   seulement si vous l'acceptez. »
3. Il saisit son adresse. Un message lui arrive avec un code à six chiffres, valable dix minutes : « Vous avez
   demandé à ouvrir un compte. Ne donnez ce code à personne, même à un formateur. Saisissez-le seulement sur
   [adresse du site]. Demande inconnue : ignorez ce message. » Il ne contient aucun lien de connexion.
4. Il saisit le code, puis déclare avoir l'âge requis. « Compte ouvert. Votre progression est encore seulement sur
   cet appareil. »
5. Une question séparée lui demande alors s'il veut l'envoyer (`F02`).

## Le mode sans compte reste complet

- **Tous les cours, exercices, projets, points et badges** restent accessibles sans compte. Rien n'est réservé aux
  comptes, sauf la synchronisation.
- **Aucune relance.** Ni fenêtre à l'ouverture, ni message après chaque réussite. La proposition n'est que dans
  « Sauvegarde », sur l'accueil.
- **L'export par fichier reste,** avec ou sans compte.
- **Service en panne ou arrêté :** le site marche comme avant sur l'appareil.

## Se connecter

| Point | Règle |
| --- | --- |
| Moyen | Un code envoyé par e-mail. Pas de mot de passe à retenir, ni à protéger. |
| Code | Six chiffres, une seule utilisation, dix minutes, cinq essais. Il est lié au navigateur qui l'a demandé ; un nouveau code n'annule que le précédent de ce navigateur. Essais et envois sont aussi plafonnés par adresse, sur une heure et une journée, tous codes confondus. Les sessions ouvertes restent valables. |
| Adresse déjà connue ou non | Même écran et même message : le site ne dit pas si un compte existe. La question de l'âge vient après le code, pour la même raison. |
| Appareil partagé | « Rester connecté » **non coché**. Sans lui, la session finit à la fermeture du navigateur ou après deux heures sans activité. La progression et les notes restent sur l'appareil : la page le dit et propose « Se déconnecter et retirer mes données ». |
| Durée | Avec « Rester connecté », 30 jours sans visite au plus. |
| Appareils | Une liste avec la date de dernière visite et « Déconnecter ». « Tout déconnecter » est aussi proposé. |
| Session | Son jeton n'est jamais lisible par les scripts de la page. |
| Action sensible | Supprimer le compte ou changer d'adresse redemande un code. Le message nomme l'action demandée ; un code reçu pour une action ne sert pas à une autre. |

**Limite connue :** en épuisant exprès le plafond d'une adresse, une autre personne peut retarder une nouvelle
connexion, jamais fermer une session ni toucher à la progression.

**Limite dite à l'élève :** qui lit ses e-mails peut ouvrir son compte. Le compte ne contient donc ni paiement, ni
document, ni note scolaire.

- **Changer d'adresse :** un code sur l'adresse actuelle, puis un sur la nouvelle. L'actuelle reste valable
  jusqu'au second code et reçoit un message. Les autres appareils sont déconnectés. Si la nouvelle a déjà un
  compte, le changement est refusé après ce second code ; les comptes ne sont pas réunis.
- **Adresse perdue :** pas de récupération par des questions personnelles. La progression reste sur l'appareil ;
  l'élève l'exporte et crée un autre compte.
- **Se déconnecter** demande : « Garder ma progression sur cet appareil » ou « La retirer de cet appareil », ce qui
  n'efface rien du compte. Si une partie n'est pas encore envoyée, la page le dit avant.

## Supprimer son compte

Un bouton visible dans la page du compte, sans écrire à personne. La page dit ce qui sera effacé, propose d'abord
un export, puis demande un code. Le compte est fermé et ses données actives sont effacées tout de suite. Les copies
de secours s'effacent dans le délai annoncé, 30 jours au plus ; une copie rétablie réapplique les suppressions.
**La progression présente sur les appareils n'est pas touchée,** et la page le dit. Un nouveau compte à la même
adresse ne reprend aucun appareil tout seul.

Un compte sans visite pendant deux ans est supprimé, après deux messages, à 60 puis à 15 jours.

## Âge et données personnelles

Le droit européen, en France comprise, demande une base légale, des informations claires et des droits simples à
exercer. Le consentement des plus jeunes a des règles propres : 16 ans par défaut dans le règlement européen, un
âge plus bas étant possible selon le pays. **Ce document n'est pas un avis juridique.** Avant l'ouverture, une
personne compétente doit valider :

1. l'âge à partir duquel un compte est possible, et comment le demander sans collecter plus ;
2. la page « Vos données » : responsable, raison, durée, droits, contact ;
3. les contrats et le lieu des serveurs, y compris pour l'envoi des e-mails ;
4. la conduite à tenir en cas de fuite.

**Règle (DEC-053) :** compte réservé aux personnes qui déclarent l'âge requis ; les autres gardent tout le site
sans compte. Aucune date de naissance n'est enregistrée.

| Situation | Comportement attendu |
| --- | --- |
| Hors connexion | « Connexion nécessaire pour ouvrir un compte. » Les cours continuent. |
| Adresse mal écrite | Format vérifié, saisie gardée ; l'adresse est relue à l'écran avec « Corriger ». |
| Message non reçu | Conseils et « Envoyer un autre code » après une minute. Nombre d'envois limité. |
| Code faux ou expiré | Dit clairement ; après cinq essais, un nouveau code est demandé. |
| Trop de demandes | « Réessayez plus tard. », sans dire si l'adresse a un compte. |
| Session terminée pendant un quiz | Rien n'est perdu : tout s'enregistre d'abord sur l'appareil. |
| Compte supprimé sur un autre appareil | « Ce compte n'existe plus. Votre progression est toujours ici. » |

**Clavier, lecteur d'écran et petit écran.** Un seul champ pour le code, qui accepte le collage et le remplissage
automatique. Erreurs liées au champ. Aucun test par image. Pas de compte à rebours annoncé chaque seconde ; la
durée est écrite. À 360 px, tout tient dans une colonne.

## Traçabilité et recette future

`USER-003` → `USER-003-F01` → `USER-003-US01` (T01 à T03). Cahier §§10.4 et 10.5. **Aucun de ces essais n'est
encore exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| USER-003-T01 : ouvrir une session | TEST-USER-003-01 | Adresse neuve, puis connue → même écran. Bon code → session. Adresse neuve, bon code, âge non déclaré → aucun compte créé, adresse effacée, cours accessibles. Code faux cinq fois, expiré, déjà utilisé, remplacé, saisi dans un autre navigateur → refus et suite claire. |
| USER-003-T01 | TEST-USER-003-02 | Demandes et essais répétés pour une adresse, avec de nouveaux codes, et depuis un réseau → plafonnés ; session de l'élève toujours ouverte. Réponse et durée → ne révèlent pas si un compte existe. |
| USER-003-T01 | TEST-USER-003-03 | « Rester connecté » non coché → fermer, ou attendre deux heures → session finie. 30 jours sans visite → session finie. « Tout déconnecter » → l'autre appareil n'a plus accès à sa prochaine demande. |
| USER-003-T02 : gérer et supprimer | TEST-USER-003-04 | Supprimer → export proposé, code demandé, compte inaccessible aussitôt, données absentes des copies au délai annoncé, progression de l'appareil intacte. Deux ans sans visite → messages à 60 et 15 jours, puis suppression ; visite entre-temps → annulée. |
| USER-003-T02 | TEST-USER-003-05 | Changer d'adresse, puis abandonner → ancienne toujours valable. Terminer → message sur l'ancienne, autres appareils déconnectés. Session ouverte sans accès à l'adresse actuelle → impossible. Nouvelle adresse déjà utilisée → refus après le second code, deux comptes intacts. |
| USER-003-T03 : garder le mode sans compte | TEST-USER-003-06 | Sans compte, puis service arrêté → parcours complet identique, aucune relance hors de « Sauvegarde ». |
| USER-003-T03 | TEST-USER-003-07 | Clavier, lecteur d'écran, 360 px, code collé → créer, se déconnecter, supprimer → possible sans aide, erreurs lues. Se déconnecter en gardant, puis en retirant → effet exact, partie non envoyée signalée avant. |

## Décisions et hypothèses

**Déjà fixé :** compte non obligatoire (cahier §10.4) ; aucun service distant au lancement (DEC-001) ; données
d'abord sur l'appareil (DEC-018).

**Accepté ensuite (DEC-053) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Code par e-mail, sans mot de passe | Rien à retenir ; pas de mots de passe à garder. | Mot de passe, clé d'accès, ou compte GitHub ou Google. |
| Adresse e-mail seule, sans nom ni photo, **écart au « profil utilisateur » du cahier §10.4** | Moins de données à protéger. | Un pseudonyme. |
| Proposition seulement dans « Sauvegarde » ; « J'ai déjà un compte » dès la première visite, **ce qui complète DEC-017** | Le site ne pousse pas à s'inscrire. | Un bouton dans l'en-tête. |
| Domaine propre exigé avant tout compte, **ce qui complète DEC-030** | Aucun autre site ne partage la session. | Accepter le risque de `github.io`. |
| Code de dix minutes et cinq essais, plafonds ; session de deux heures ou de 30 jours, case non cochée | Protège un appareil partagé. | Durées plus longues. |
| Retrait de la progression proposé à la déconnexion, **ce qui complète DEC-018** | Ne rien laisser sur l'ordinateur d'une salle. | L'effacer à part. |
| Copies effacées sous 30 jours | Délai simple à annoncer. | Un autre délai. |
| Page du compte, **ce qui complète DEC-030, DEC-032 et DEC-034** | Gérer et supprimer au même endroit. | Une section de l'accueil. |
| Compte inactif supprimé après deux ans | On ne garde pas sans fin. | Un an, ou jamais. |
| Pas de compte avant l'âge requis | Évite de gérer l'accord d'un parent. | Prévoir cet accord. |
| Avis juridique avant l'ouverture | Des données personnelles sont gardées. | Aucune autre possibilité sérieuse. |

## Passation

- **`OPS-001-F04` :** service, coût, sauvegarde et surveillance.
- **`OPS-001-F03` et `SECURITY.md` :** nouveaux risques à ajouter avant tout développement.
- **`CORE-001-F01` et `F03`, `UI-001-F01`, `USER-001-F01` et `F02` :** adresse, cache et lien de la page du
  compte ; partie « Sauvegarde » ; phrase « Rien n'est envoyé » à adapter.

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-exigences`, `ela-securite-plateforme` | **Bloquant :** une session laissée ouverte suffisait à prendre le compte. | Code sur l'adresse actuelle, puis sur la nouvelle. |
| `ela-securite-plateforme` | Essais de code sans plafond ; hameçonnage ; appareil partagé ; `github.io`. | Règles et tests ajoutés. |
| `ela-comptes-sync` | Données laissées sur un appareil partagé. | Retrait proposé et expliqué. |

Contre-relecture favorable des trois profils. Dernières retouches reprises de leurs textes, sans nouvelle
relecture.

**Suite :** `USER-003-F02`, consentement et synchronisation.

## Sources

Lues le 27 décembre 2026 : [règlement (UE)
2016/679](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32016R0679), articles 5 à 8 et 17 ; [CNIL,
consentement](https://www.cnil.fr/fr/les-bases-legales/consentement).
