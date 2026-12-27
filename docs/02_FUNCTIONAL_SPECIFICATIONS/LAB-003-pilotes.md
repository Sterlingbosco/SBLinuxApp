# LAB-003-F02 — Comprendre un pilote, étape par étape

**Règles acceptées (DEC-052), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §7.5](../Cahier_de_charge.md) · [Exercices sur le noyau](LAB-003-noyau.md) · [Règles des
exercices](EDU-002-exercice.md).

**LAB-003-US02.** En tant qu'apprenant, je veux compléter un petit pilote et voir ce que reçoit le programme qui le
lit, pour comprendre `read` et `write` avant d'écrire un vrai module.

**Prérequis.** Notions de C ; appels système et modules (`LAB-003-F01`).
**Déclencheur.** Un exercice d'une leçon du niveau 6.
**Données.** Code fourni, choix permis, résultat prévu pour chaque choix.

**Périmètre.** **Simulation.** Le code C se lit et se complète ; il n'est jamais compilé ni exécuté. Un vrai module
se compile dans `LAB-003-F05`.

## Un exemple : `cat` ne s'arrête plus

Le pilote d'exemple fournit une température : `24.5`, suivi d'un retour à la ligne, soit 5 octets.

```c
static ssize_t capteur_read(struct file *file, char __user *buf,
			    size_t count, loff_t *ppos)
{
	static const char texte[] = "24.5\n";
	size_t taille = sizeof(texte) - 1;

	if (*ppos >= taille)
		return 0;
	if (count > taille - *ppos)
		count = taille - *ppos;
	if (copy_to_user(buf, texte + *ppos, count))
		return -EFAULT;
	/* ligne à choisir */
	return count;
}
```

Tom choisit « aucune ligne », puis appuie sur « Lire avec `cat` ».

| Appel | Position avant | Renvoyé | Position après | À l'écran |
| --- | --- | --- | --- | --- |
| `read` 1 | 0 | 5 | 0 | `24.5` |
| `read` 2 | 0 | 5 | 0 | `24.5` |
| `read` 3 | 0 | 5 | 0 | `24.5` |

« Arrêt après trois lectures : le programme continuerait sans fin. Le pilote dit toujours qu'il a donné 5 octets,
jamais que c'est fini. » Tom choisit `*ppos += count;`. Le deuxième appel renvoie 0 : `cat` s'arrête.

## Les exercices

| Forme | Ce que fait l'élève | Exemple de retour | Ce qui est vérifié |
| --- | --- | --- | --- |
| Lire une structure | Relier `open`, `read`, `write` et `release` à la fonction du pilote | « Quand le programme lit, le noyau appelle celle-ci. » | Chaque association |
| Compléter | Choisir une ligne parmi trois à cinq, à une ou deux places | Tableau des appels, comme ci-dessus | Les lignes choisies donnent le résultat demandé |
| Lire et écrire | Choisir la taille demandée par le programme | « Il demandait 3 octets : il en reste 2. » | La taille répond à la consigne |
| Charger et décharger | Choisir l'action suivante : charger, ouvrir, fermer, décharger | « Module encore utilisé : retrait refusé. » | L'état final du module |
| Trouver l'erreur | Saisir le nom ou la valeur en cause, d'après un journal | Extrait de code et journal comparés | Le nom ou la valeur |

**Éditeur de C : écart au cahier §7.5.** Le site ne sait pas juger un programme quelconque sans le compiler. Un
éditeur libre donnerait de fausses réponses. Les lignes à choisir sont donc fournies, avec le résultat de chacune.
Écrire librement viendra avec un vrai compilateur (`F05`).

## Ce que la simulation doit respecter

- **`read` renvoie** le nombre d'octets donnés, 0 à la fin, ou une erreur négative. Moins d'octets que demandé
  n'est pas une erreur.
- **`write` renvoie** le nombre d'octets acceptés. Renvoyer moins fait souvent réessayer le programme pour le
  reste ; renvoyer toujours 0 peut le faire tourner sans fin.
- **La mémoire du programme** se copie avec `copy_to_user` et `copy_from_user`, jamais directement. Ces fonctions
  renvoient le nombre d'octets **non copiés**, pas un code d'erreur : le pilote le traduit en `-EFAULT`. Un choix
  direct est signalé comme une faute, même si l'exemple « marcherait » parfois.
- **Dans l'interface en C,** le noyau renvoie `-EFAULT` ; le programme reçoit `-1` et trouve `EFAULT` dans `errno`.
  Les deux côtés sont montrés.
- **Charger** appelle la fonction d'entrée ; si elle échoue, le module n'est pas chargé. **Décharger** est refusé
  tant qu'un fichier du pilote est ouvert ou qu'un autre module en dépend. Le refus pour fichier ouvert suppose
  `.owner = THIS_MODULE` dans la structure `file_operations` ; le code fourni contient cette ligne.
- **Le pilote d'exemple** est un périphérique caractère. La page rappelle qu'un vrai capteur I²C utilise souvent
  une interface du noyau déjà prévue, comme hwmon ou IIO, et non son propre fichier.
- **Trois lectures au plus** quand un choix boucle.
- **Un mauvais choix peut tromper `cat`.** Avec `*ppos = count;`, `cat` affiche aussi 5, puis 0. La fiche montre
  alors une lecture par 3 octets : 3, 2, 3, sans fin.

| Situation | Comportement attendu |
| --- | --- |
| Choix manquant | « Choisissez une ligne à l'endroit 1. », sans vérification. |
| Combinaison non prévue par la fiche | Impossible en publication : le contrôle du contenu exige un résultat par combinaison. |
| « Lire avec `cat` » avant « Vérifier » | Montre l'effet ; ne compte ni réussite ni échec. |
| Rechargement, hors connexion, fiche illisible | Comme `LAB-003-F01`. |

**Clavier, lecteur d'écran et petit écran.** Chaque choix est une liste ordinaire placée sous le code, qui répète
la ligne en cause. Le tableau des appels a de vrais en-têtes. Une seule annonce résume le résultat : « Trois
lectures, le programme ne s'arrête pas. » À 360 px, le code et le tableau défilent dans leur cadre.

**Réussite et points.** Comme tout exercice vérifié : 20 points, une fois.

## Traçabilité et recette future

`LAB-003` → `LAB-003-F02` → `LAB-003-US02` (T04 à T06). Cahier §7.5. **Aucun de ces essais n'est encore exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| LAB-003-T04 : simuler lecture et écriture | TEST-LAB-003-06 | Exemple sans la ligne → trois lectures, message de boucle. Avec la ligne → 5, puis 0. Demande de 3 octets → 3, 2, puis 0. `*ppos = count;` → 5, puis 0 avec `cat` ; par 3 octets → 3, 2, 3, arrêt après trois lectures. |
| LAB-003-T04 | TEST-LAB-003-07 | Écriture acceptée en partie → reste réessayé. Copie directe choisie → faute signalée. Adresse du programme non accessible, lecture au début du texte → `-EFAULT` côté noyau, `-1` et `EFAULT` côté programme. |
| LAB-003-T05 : simuler le chargement | TEST-LAB-003-08 | Fichier ouvert → décharger → refus. Fermer, décharger → accepté. Autre module dépendant → refus. Entrée en échec → module absent. |
| LAB-003-T06 : présenter et contrôler | TEST-LAB-003-09 | Fiche où une combinaison manque → contrôle du contenu refusé. Choix vide → demandé. « Lire avec `cat` » → effet montré, aucune réussite enregistrée. Aucun champ de code libre, aucune compilation. |
| LAB-003-T06 | TEST-LAB-003-10 | Clavier, lecteur d'écran, 360 px → compléter, lire, vérifier → code, choix et tableau compris sans la vue ; page non élargie ; « Simulation » visible. |
| LAB-003-T06 | TEST-LAB-003-11 | Avant publication, dans une machine virtuelle Linux 6.12 jetable, compiler et charger la bonne version et chaque mauvais choix sans danger pour le noyau → mêmes valeurs que la fiche, limitées à trois lectures ; retrait refusé fichier ouvert, accepté après fermeture ; version notée. Choix dangereux, comme la copie directe → relecture humaine, indiquée dans la fiche. |

## Décisions et hypothèses

**Déjà fixé :** simulation distincte de l'exécution (cahier §3.3) ; règles des exercices (DEC-011) ; barème
(DEC-021).

**Accepté ensuite (DEC-052) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Lignes à choisir, sans éditeur libre, **écart au cahier §7.5** | Retours toujours justes. | Éditeur avec compilateur, dans `F05`. |
| Résultats préparés dans la fiche | Aucun code reçu n'est exécuté. | Un interpréteur C dans le navigateur. |
| Périphérique caractère comme premier exemple | Montre `read` et `write` directement. | Commencer par un pilote de plateforme. |
| « Lire avec `cat` » montre l'effet avant « Vérifier », **ce qui complète DEC-011** | Essayer sans être jugé. | Seulement après la vérification. |
| Code de départ dans chaque exercice, sans bibliothèque de modèles, **écart au cahier §7.5** | Un modèle isolé serait copié sans être compris. | Une page de modèles. |
| Essai réel des bonnes versions et des mauvais choix sans danger | Une simulation peut enseigner une erreur. | Relecture seule. |

## Passation

- **`OPS-001-F03` :** contrôler que chaque combinaison a un résultat.
- **Projet 5, driver Linux :** il exige une vraie compilation, donc `F05`.
- **Personne qui écrit des pilotes :** relire le code des fiches.

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-pilotes` | Refus de retrait sans sa condition ; mauvais choix invisible avec `cat` ; mauvais choix non essayés. | Règle, exemple et essai ajoutés. |
| `ela-exigences` | Critère de réussite absent ; modèles du cahier oubliés. | Colonne et choix ajoutés. |

Contre-relecture favorable des profils cités. Dernières retouches reprises de leurs textes, sans nouvelle
relecture.

**Suite :** `LAB-003-F03`, réseau simulé.

## Sources

Lues le 27 décembre 2026 : [read(2)](https://man7.org/linux/man-pages/man2/read.2.html) ; [interface des fichiers,
Linux 6.12](https://www.kernel.org/doc/html/v6.12/filesystems/vfs.html) ; [retrait d'un
module](https://github.com/torvalds/linux/blob/v6.12/kernel/module/main.c) et [lien entre fichier ouvert et
module](https://github.com/torvalds/linux/blob/v6.12/fs/char_dev.c) ; [copie vers la mémoire du
programme](https://github.com/torvalds/linux/blob/v6.12/include/linux/uaccess.h) ; code de Linux 6.12.
