# Du capteur à l'écran : qui fait quoi sous Linux ?

**Leçon témoin en relecture**, non publiée au catalogue. ID éditorial :
`intro-chemin-temperature` · Quiz `intro-chemin-temperature-quiz`, version 1 ·
Exercice de lecture `intro-chemin-temperature-exercice`, version 1 ·
Français · Parcours *Introduction à Linux* ·
Niveau 0, débutant · 10 minutes, à vérifier à l'essai · Aucun prérequis Linux, compte ou matériel.

À la fin, vous pourrez :

- **Attribuer au capteur, au pilote dans le noyau et à l'application leurs rôles dans une lecture de température.**
- **Convertir en degrés Celsius une valeur donnée en millièmes de degré Celsius.**

<a id="chemin-mesure"></a>

## Pourquoi l'écran affiche-t-il 23,5 °C ?

*En révision : revenir au corrigé de la [question 2](#correction-2) ou de la [question 3](#correction-3).*

Un boîtier surveille la température de son armoire électrique. Sur sa carte,
un composant numérique, le **LM75**, mesure la température. Une application
affiche cette mesure. Entre les deux, qui sait parler au composant ?

Le **noyau Linux** est la partie du système qui gère le matériel pour les
programmes. Ici, il contient un **pilote**, du code qui sait dialoguer avec le
LM75. Le pilote lit le capteur via **I²C**, le bus qui relie le contrôleur
de la carte au capteur.
Le noyau rend ensuite la mesure lisible grâce à une interface appelée *hwmon*.
L'application lit un nombre comme si elle lisait un fichier ; c'est elle qui
le convertit pour l'affichage.

```text
Matériel : capteur LM75
    ↓ mesure
Noyau Linux : pilote lm75 et hwmon
    ↓ valeur lisible : 23500
Espace utilisateur : application
    → affichage : 23,5 °C
```

**Le schéma en mots :** le capteur mesure ; le pilote dans le noyau rend
la mesure accessible (on dit qu'il l'**expose**) ; l'application la lit et
l'affiche. Elle tourne en
**espace utilisateur**, c'est-à-dire en dehors du noyau.
Le schéma suit la valeur vers l'écran, pas l'ordre de tous les échanges du bus.

**À retenir :** le « fichier » sous `/sys` représente une interface du noyau.
Le lire n'est pas ouvrir un historique de températures enregistré sur disque.

<a id="lecture-valeur"></a>

## À vous : interpréter une lecture

*En révision : revenir au corrigé de la [question 1](#correction-1).*

**État de départ.** Sur notre carte fictive, le capteur LM75 est associé à
`hwmon0`. La fiche ci-dessous illustre une lecture, pas une commande à lancer.
Le suffixe `0` n'identifie pas toujours ce capteur sur une vraie machine.

| Élément de la fiche | Valeur illustrative |
| --- | --- |
| Fichier lu par le programme | `/sys/class/hwmon/hwmon0/temp1_input` |
| Texte lu | `23500` |
| Unité pour ce capteur dans cette interface | millièmes de degré Celsius |

Sur papier ou mentalement : **quelle température afficheriez-vous ?**
Puis associez *mesurer*, *exposer la valeur* et *afficher* aux trois acteurs
du schéma. Vous pouvez répondre sans connaître de commande Linux.

<details>
<summary>Un indice</summary>

1 °C correspond à 1 000 millièmes de degré. Pour retrouver les rôles, partez
de la grandeur physique : quel composant est en contact avec son environnement ?
</details>

<details>
<summary>Comparer avec le corrigé</summary>

23 500 ÷ 1 000 = **23,5 °C**. Répondre **23 500 °C** revient à oublier
l'unité de la fiche. Le **LM75** mesure, le **pilote avec hwmon** expose la
valeur, et l'**application** affiche le résultat. Pour obtenir ce nombre,
l'application lit le fichier sous `/sys` au lieu de dialoguer elle-même avec le capteur.

**À retrouver dans votre réponse :** une division par 1 000 ; le capteur mesure, le
pilote expose la valeur, l'application l'affiche.
</details>

## Quiz : vérifier ce que vous avez compris

Pour ce témoin sur papier, notez vos trois réponses avant de lire le corrigé.
Sur le futur site, il faudra trois réponses justes pour réussir. Vous pourrez
aussi demander le corrigé avant d'envoyer : la tentative se terminera **sans
score ni pénalité**. Il sera toujours possible de relire et de recommencer.

**1. Quelle température afficher ?** L'armoire a refroidi. Sur la même carte et
dans la même unité, le programme lit maintenant `8500`. Donnez la température en
degrés Celsius. *(Objectif : convertir la valeur lue.)*

**2. Qui fait quoi ?** Associez chaque description au **capteur**, au **pilote** ou
à l'**application**. *(Objectif : attribuer les rôles.)*

Cette association compte pour une seule question : les trois paires doivent être justes.

- Fait partie du noyau et dialogue avec le composant sur le bus I²C.
- Tourne en espace utilisateur et lit le fichier sous `/sys`.
- Réagit à la chaleur de l'armoire.

**3. Que faut-il modifier ?** Revenons à la première mesure. On veut afficher « Température : 23,5 degrés » au lieu
de « 23,5 °C ». Pour ce seul changement, faut-il modifier **A. le capteur**,
**B. le pilote** ou **C. l'application** ? *(Objectif : attribuer les rôles.)*

<details>
<summary>Comparer mes trois réponses avec le corrigé</summary>

<a id="correction-1"></a>

**1. 8,5 °C.** L'unité est le millième de degré : 8 500 ÷ 1 000 = 8,5. Répondre
**85** revient à diviser par 100 ; **8 500** est la valeur lue, pas encore convertie en degrés.
*À relire : [l'unité de la valeur lue](#lecture-valeur), puis l'indice de l'exercice.*

<a id="correction-2"></a>

**2. Le pilote, l'application, le capteur**, dans l'ordre des descriptions. Le
pilote rend la mesure accessible depuis le noyau, l'application la lit et l'affiche,
le capteur mesure. Si vous avez inversé pilote et application, repérez de quel côté
du noyau chacun se trouve : le pilote est dedans, l'application en dehors. Si vous
avez placé le capteur ailleurs, cherchez le seul élément physique du schéma.
*À relire : [les trois acteurs dans le schéma](#chemin-mesure).*

<a id="correction-3"></a>

**3. C, l'application** : seule la présentation change. Remplacer le capteur
(A) modifierait le dispositif qui mesure ; changer le pilote (B) toucherait
la couche qui fournit la valeur. Ni l'un ni l'autre n'est nécessaire ici.
Si vous avez choisi A, demandez-vous si la température physique a changé.
Si vous avez choisi B, revenez au schéma et repérez le premier endroit où
apparaît le texte destiné à l'utilisateur.
*À relire : [le rôle de l'application dans l'affichage](#chemin-mesure).*
</details>

**En résumé :** distinguez la grandeur physique, la valeur exposée par le
noyau et le texte affiché. Une unité fait partie du sens d'une valeur.

**Pour aller à la source :** documentation officielle Linux **6.12**,
[interface sysfs de hwmon](https://docs.kernel.org/6.12/hwmon/sysfs-interface.html)
et [pilote lm75](https://docs.kernel.org/6.12/hwmon/lm75.html). Cette version
fixe la référence de relecture ; la carte, le schéma et la lecture chiffrée
sont des illustrations originales, pas un relevé sur du matériel.

**Suite dans ce témoin isolé :** aucune leçon suivante publiée ; l'action
attendue est « Retour au plan ». Pour la relecture du projet :
[contrat de la leçon](../EDU-002-lecon.md).
