# Contexte du projet

Phase documentaire 11 · **Proposé le 31 décembre 2026** · À lire en premier, avec les [règles pour coder](AGENT_RULES.md).

Ce document résume. En cas d'écart, la source citée et le [registre des décisions](00_PROJECT_AUDIT.md) l'emportent.

## Vision et objectifs

**Embedded Linux Academy** est un site en français pour apprendre le Linux embarqué par la pratique : comprendre,
essayer, vérifier. Source : [cahier des charges](Cahier_de_charge.md).

- Un débutant suit une leçon, répond à un quiz, fait un exercice et retrouve sa progression.
- Il peut relire sans réseau une leçon déjà ouverte sur cet appareil, sur ordinateur et sur téléphone.
- Le site dit toujours ce qui est simulé, inventé ou obtenu avec un outil réel.

## Utilisateurs

| Profil (cahier §2) | Besoin | Au lancement |
| --- | --- | --- |
| Débutant : programme déjà, ne connaît pas le Linux embarqué | Bases, terminal, premiers systèmes | **Oui, priorité** |
| Intermédiaire | Démarrage, noyau, Device Tree | Bases seulement |
| Avancé | Pilotes, Buildroot, Yocto, temps réel | Plus tard ([feuille de route](10_ROADMAP/feuille-de-route.md)) |
| Formateur et contributeur | Ajouter et corriger des cours | [Guide](../CONTRIBUTING.md) |

## Périmètre du lancement `1.0.0`

**Dedans :** quatre parcours, 32 leçons, quiz, exercices, terminal simulé, deux projets, recherche, glossaire, ressources,
progression sur l'appareil avec export et import, points et badges, installation et lecture hors ligne.

**Dehors :** compte et synchronisation, service en ligne, exécution de vraies commandes, compilation, laboratoires
avancés, niveaux et défis, notes et favoris, anglais. Leur ordre est dans la
[feuille de route](10_ROADMAP/feuille-de-route.md).

## Architecture

Un site **statique** : les pages sont fabriquées à l'avance et envoyées comme des fichiers. Dans le navigateur, les
pages montrent, les activités font vivre, les règles décident, les données gardent ; le hors connexion garde les
fichiers. Détail : [architecture du code](04_ARCHITECTURE/architecture-du-code.md) ; raisons :
[décisions d'architecture](ARCHITECTURE_DECISIONS.md).

## Conventions

- Documents et noms du code en français ; noms sans accent. Les mots imposés par un outil restent en anglais.
- Chaque exigence a un identifiant (`LAB-001`), puis `-F02` (fonctionnalité), `-US01` (histoire), `-T09` (tâche) et
  `TEST-LAB-001-09` (cas de recette). Un identifiant n'est jamais réutilisé.
- Les numéros du [plan](08_PLAN_DEVELOPPEMENT/plan-de-developpement.md) (`1.13`) ne remplacent aucun identifiant.

## Contraintes

- **Site statique sur GitHub Pages** (DEC-001).
- Aucun shell de la machine hôte, secret, jeton ou progression personnelle dans le dépôt.
- Aucun compte, aucun service distant, aucune mesure d'audience au lancement.
- Utilisable au clavier et à 360 px ; objectif WCAG 2.2 AA.
- Licence MIT ; chaque élément repris a sa fiche et son crédit.
- **Pas de React** (DEC-059).

## Où en est le projet

Conception : les phases documentaires 0 à 11 sont rédigées (la 11 attend l'accord du mainteneur), **aucun code applicatif n'existe**. Avant le premier code :
tâches 0.1, 0.2 et 0.4 du [premier lot](08_PLAN_DEVELOPPEMENT/premier-lot.md). L'état à jour est dans le
[README](../README.md).
