# Du capteur à l'écran : qui fait quoi sous Linux ?

**Leçon témoin en relecture**, non publiée au catalogue. ID éditorial :
`intro-chemin-temperature` · Quiz `intro-chemin-temperature-quiz`, version 1 ·
Exercice de lecture `intro-chemin-temperature-exercice`, version 1 ·
Français · Parcours *Introduction à Linux* ·
Niveau 0, débutant · 10 minutes, à vérifier à l'essai · Aucun prérequis Linux, compte ou matériel.

À la fin, vous pourrez **attribuer son rôle à chaque acteur d'une lecture de
température** et **convertir en degrés Celsius la valeur lue dans cet exemple**.

## Pourquoi l'écran affiche-t-il 23,5 °C ?

Un boîtier surveille la température de son armoire électrique. Sur sa carte,
un composant numérique, le **LM75**, mesure la température. Une application
affiche cette mesure. Entre les deux, qui sait parler au composant ?

Le **pilote** est la partie du noyau Linux qui connaît ce capteur. Il communique
avec lui sur un bus, ici **I²C** : c'est la liaison entre les composants de la
carte. Linux présente la mesure aux programmes par une interface appelée
*hwmon*. Dans cet exemple, le programme lit cette interface comme un fichier
et convertit le nombre reçu pour l'affichage.

```text
LM75                 Pilote lm75 / hwmon            Application
[mesure physique] -> [valeur lisible sous /sys] -> [23,5 °C]
```

**Le schéma en mots :** le capteur mesure ; le pilote dans le noyau rend
la mesure accessible ; l'application la lit et l'affiche. Elle tourne en
**espace utilisateur**, c'est-à-dire en dehors du noyau.
Le schéma suit la valeur vers l'écran, pas l'ordre de tous les échanges du bus.

**À retenir :** le « fichier » sous `/sys` représente une interface du noyau.
Le lire n'est pas ouvrir un historique de températures enregistré sur disque.

## À vous : interpréter une lecture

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

Notez vos trois réponses, puis ouvrez le corrigé. Sur le site, il restera
masqué jusqu'à l'envoi, et les trois réponses devront être justes. Vous pourrez
relire la leçon et recommencer autant de fois que vous le voulez.

**1. Quelle température afficher ?** L'armoire a refroidi. Sur la même carte et
dans la même unité, le programme lit maintenant `8500`. Donnez la température en
degrés Celsius. *(Objectif : convertir la valeur lue.)*

**2. Qui fait quoi ?** Associez chaque description au **capteur**, au **pilote** ou
à l'**application**. *(Objectif : attribuer les rôles.)*

- Fait partie du noyau et dialogue avec le composant sur le bus I²C.
- Tourne en espace utilisateur et lit le fichier sous `/sys`.
- Réagit à la chaleur de l'armoire.

**3. Que faut-il modifier ?** On veut afficher « Température : 23,5 degrés » au lieu
de « 23,5 °C ». Pour ce seul changement, faut-il modifier **A. le capteur**,
**B. le pilote** ou **C. l'application** ? *(Objectif : attribuer les rôles.)*

<details>
<summary>Comparer mes trois réponses avec le corrigé</summary>

**1. 8,5 °C.** L'unité est le millième de degré : 8 500 ÷ 1 000 = 8,5. Répondre
**85** revient à diviser par 100 ; répondre **8 500**, à oublier l'unité.
*À relire : « À vous : interpréter une lecture », puis l'indice de l'exercice.*

**2. Le pilote, l'application, le capteur**, dans l'ordre des descriptions. Le
pilote rend la mesure accessible depuis le noyau, l'application la lit et l'affiche,
le capteur mesure. Si vous avez inversé pilote et application, repérez de quel côté
du noyau chacun se trouve : le pilote est dedans, l'application en dehors. Si vous
avez placé le capteur ailleurs, cherchez le seul élément physique du schéma.
*À relire : « Pourquoi l'écran affiche-t-il 23,5 °C ? ».*

**3. C, l'application** : seule la présentation change. Remplacer le capteur
(A) modifierait le dispositif qui mesure ; changer le pilote (B) toucherait
la couche qui fournit la valeur. Ni l'un ni l'autre n'est nécessaire ici.
Si vous avez choisi A, demandez-vous si la température physique a changé.
Si vous avez choisi B, revenez au schéma et repérez le premier endroit où
apparaît le texte destiné à l'utilisateur.
*À relire : « Pourquoi l'écran affiche-t-il 23,5 °C ? ».*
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
