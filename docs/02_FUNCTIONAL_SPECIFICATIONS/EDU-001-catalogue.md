# EDU-001 — Choisir un parcours et ouvrir sa première leçon

Première spécification fonctionnelle · **proposition à relire** · Priorité Must ·
Cible MVP · [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) · Cahier §§2.1, 3.2, 5.3, 14–16.

**EDU-001-US01.** En tant qu'étudiant qui connaît le C mais découvre Linux,
je veux identifier le parcours d'introduction et ouvrir sa première leçon
sans m'inscrire, pour savoir ce que je vais apprendre et par quelle
manipulation commencer. Un formateur peut utiliser le même lien pour diriger
sa classe vers la leçon.

**Périmètre.** Catalogue, fiche parcours, ordre des modules et des leçons,
prérequis et accès direct. L'évaluation relève d'EDU-002, l'enregistrement
d'une réussite de USER-001. Une consultation ne vaut pas une réussite.

## Scénario nominal

| Étape | Action | Résultat observable |
| --- | --- | --- |
| 1 | Ouvrir le catalogue sans compte ni données locales. | Les quatre parcours publiés apparaissent avec titre, objectif, niveau et point de départ. Aucun formulaire de connexion. |
| 2 | Choisir « Introduction à Linux ». | La fiche affiche objectifs, prérequis, durée indicative et plan ordonné. L'action « Commencer » désigne la première leçon publiée. |
| 3 | Activer « Commencer ». | La page affiche le titre de la leçon, ses objectifs, son contenu et l'accès au parcours. L'URL désigne cette leçon ; la recharger ne redirige pas vers l'accueil. |
| 4 | Revenir au plan avec le navigateur. | Le même parcours est accessible, sans XP ni validation accordés pour la seule consultation. |

## Règles, données et cas alternatifs

- Le catalogue utilise des identifiants stables de parcours, module et leçon, uniques dans tout le site (DEC-061), une langue, un ordre explicite et un état de publication. Un titre peut être corrigé sans casser les liens ou la progression. Deux IDs identiques ou une référence inexistante doivent faire échouer la validation de contenu avant publication.
- **Pas de chapitre au lancement (DEC-061) :** un module contient directement ses leçons. C'est un écart au cahier §3.2 : cinq modules de 5 à 8 leçons sont assez courts. Chaque lien entre contenus est écrit à un seul endroit ; le format est dans [Les contenus](../05_DATA_MODEL/contenus.md).
- La durée est indicative et les prérequis sont des liens ou des notions lisibles. **Règle acceptée ([DEC-007](../00_PROJECT_AUDIT.md)) :** un prérequis non acquis conseille une leçon précédente sans bloquer un lecteur qui a déjà la compétence.
- Pour un nouvel invité, absence d'historique ne signifie pas échec. Selon la règle ci-dessus, afficher « Prérequis conseillé » avec un lien de révision et conserver « Commencer ». Ce conseil n'inscrit aucune réussite dans le suivi.
- Catalogue vide : annoncer « Aucun parcours publié » plutôt qu'un écran en chargement permanent. Un parcours sans leçon publiée ne propose pas d'action « Commencer ».
- Lien inconnu ou leçon non publiée : expliquer l'indisponibilité et proposer le catalogue ; ne pas afficher un autre cours sous le titre demandé.
- Stockage indisponible : la lecture reste possible, mais l'interface ne promet pas la reprise. Une leçon déjà mise en cache reste lisible hors connexion ; pour une leçon non disponible, indiquer qu'une connexion est nécessaire.
- Sur ordinateur, la navigation et le plan peuvent rester visibles ensemble. À 360 px, les présenter dans l'ordre de lecture, sans action réservée au survol. Le lien principal a un libellé explicite ; le titre de la leçon est annoncé à la navigation au clavier/lecteur d'écran.

## Traçabilité et recette prévue

Les cas suivants ne sont **pas encore implémentés ni exécutés**. Ils dépendent
de UI-001 pour la navigation, d'EDU-002-F01 pour le contenu d'une leçon et,
pour l'accès hors ligne, de CORE-001.

| Fonction / histoire | Tâche | Test | État initial → action → critère |
| --- | --- | --- | --- |
| EDU-001-F01 / EDU-001-US01 | EDU-001-T01 : valider le catalogue | TEST-EDU-001-01 | Une leçon inexistante est référencée → valider → refuser la publication et nommer l'ID fautif. |
| EDU-001-F02 / EDU-001-US01 | EDU-001-T02 : résoudre la première leçon | TEST-EDU-001-02 | Première leçon en brouillon, deuxième publiée → commencer → ouvrir la deuxième, sans exposer le brouillon. |
| EDU-001-F04 / EDU-001-US01 | EDU-001-T03 : relier catalogue, plan et leçon | TEST-EDU-001-03 | Invité sur écran de 360 px → parcourir le catalogue au clavier → ouvrir la bonne leçon, recharger son URL, retrouver son titre sans XP. |
| EDU-001-F04 / EDU-001-US01 | EDU-001-T04 : traiter un lien indisponible | TEST-EDU-001-04 | Lien vers une leçon absente → ouvrir → explication et retour catalogue, sans modification des acquis. |
| EDU-001-F02 / EDU-001-US01 | EDU-001-T05 : présenter les prérequis | TEST-EDU-001-05 | Aucun historique, parcours avec prérequis → ouvrir sa fiche → conseil de révision et action « Commencer » disponibles, sans attribuer ni retirer d'acquis. |

Les tâches `EDU-001-T06` et `T07`, qui contrôlent les volumes et la couverture
du lancement, sont décrites dans la [liste des leçons prévues](EDU-001-couverture-mvp.md).

**Conclusion de relecture :** recommander plutôt que bloquer permet au
formateur de partager une leçon avec un lecteur déjà compétent. Le mainteneur
a retenu ce choix (DEC-007). La suite du parcours est spécifiée dans
[EDU-002-F01 : format de leçon et témoin](EDU-002-lecon.md). Les documents cités par les leçons
sont décrits dans [EDU-001-F03 : ressources et versions](EDU-001-ressources.md).
