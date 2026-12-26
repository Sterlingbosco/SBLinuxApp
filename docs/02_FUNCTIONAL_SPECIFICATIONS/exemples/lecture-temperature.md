# Du capteur à l'écran : qui fait quoi sous Linux ?

**Leçon témoin en relecture**, non publiée au catalogue. ID éditorial :
`intro-chemin-temperature` · Français · Parcours *Introduction à Linux* ·
Niveau 0, débutant · 8 minutes · Aucun prérequis Linux, compte ou matériel.

À la fin, vous pourrez **nommer les trois acteurs d'une lecture de température**
et **interpréter la valeur fournie dans cet exemple**.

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
</details>

## Quiz de transfert

Sur la même carte, la valeur lue reste `23500`, mais on veut maintenant
afficher « Température : 23,5 degrés » au lieu de « 23,5 °C ». Quel élément
doit-on modifier pour ce seul changement : **A. le capteur**, **B. le pilote**
ou **C. l'application** ? Justifiez en une phrase.

<details>
<summary>Vérifier le raisonnement</summary>

**C, l'application** : seule la présentation change. Remplacer le capteur
(A) modifierait le dispositif qui mesure ; changer le pilote (B) toucherait
la couche qui fournit la valeur. Ni l'un ni l'autre n'est nécessaire ici.
Si vous avez choisi A, demandez-vous si la température physique a changé.
Si vous avez choisi B, revenez au schéma et repérez le premier endroit où
apparaît le texte destiné à l'utilisateur.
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
