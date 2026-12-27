# LAB-003-F03 — Suivre un message sur un réseau simulé

**Règles acceptées (DEC-052), non développées · après le lancement.** [WBS](../01_WORK_BREAKDOWN_STRUCTURE.md) ·
[Cahier §7.6](../Cahier_de_charge.md) · [Règles des exercices](EDU-002-exercice.md) · [Exercices sur le
noyau](LAB-003-noyau.md).

**LAB-003-US03.** En tant qu'apprenant, je veux régler les adresses d'une carte fictive et suivre un message
jusqu'au serveur, pour trouver où une communication s'arrête.

**Prérequis.** Notions d'adresse et de port, au début du niveau 7.
**Déclencheur.** Un exercice d'une leçon du niveau 7.
**Données.** Machines, liens, adresses, routes et services de la fiche.

**Périmètre.** **Simulation.** Aucun paquet ne quitte le navigateur et l'appareil de l'élève n'est jamais analysé.
Ethernet, ARP, IPv4, TCP et UDP, plus les messages d'erreur ICMP utiles. Ni VLAN, Wi-Fi, CAN ou protocoles
industriels pour commencer.

## Un exemple : le serveur ne répond pas

| Machine | Adresse | Route par défaut |
| --- | --- | --- |
| Carte | `192.0.2.10/24` | absente |
| Routeur | `192.0.2.1/24` et `198.51.100.1/24` | — |
| Serveur | `198.51.100.20/24` | `198.51.100.1` |

Nora ouvre une connexion TCP vers le port 8080 du serveur. « **Network is unreachable** (réseau inaccessible). La
carte n'a aucune route vers `198.51.100.20`. Rien n'est parti. »

Elle ajoute la route par défaut `192.0.2.1`. Le message part. La page montre la trame qui quitte la carte :

| Champ | Valeur | À remarquer |
| --- | --- | --- |
| Destination Ethernet | `00:00:5e:00:53:01` | C'est l'adresse du **routeur** |
| Destination IP | `198.51.100.20` | C'est l'adresse du **serveur** |

Ces adresses sont réservées aux exemples : elles ne désignent aucun vrai équipement.

## Ce que l'élève peut faire

| Action | Ce qui est simulé |
| --- | --- |
| Régler une adresse, sa longueur de préfixe et la route par défaut | L'appartenance au même réseau, la route choisie |
| Envoyer un message | Le chemin aller **et** retour, machine par machine |
| Ouvrir une connexion TCP | SYN, SYN-ACK, ACK, puis données et numéros de séquence |
| Envoyer un message UDP | Un envoi sans connexion ; l'absence de réponse n'explique pas la cause |
| Ouvrir une trame | Ethernet, puis ARP, ou IPv4 suivi de TCP, UDP ou ICMP, puis les données, couche par couche |

**Saisie.** Des champs, pas un terminal : la commande `ip` reste absente des dix commandes du lancement (DEC-016).
La page montre à côté la commande Linux équivalente, à lire seulement, par exemple `ip route add default via 192.0.2.1`.
Sur une vraie machine, elle demande les droits d'administration et son effet disparaît au redémarrage.

## Règles du réseau simulé

- **La route la plus précise gagne.** Sans route : « Network is unreachable », rien ne part.
- **Même réseau :** la carte cherche l'adresse Ethernet du destinataire. **Autre réseau :** celle du routeur. Si
  personne ne répond à cette recherche ARP, une connexion TCP échoue avec « No route to host » (hôte injoignable),
  message différent du précédent. En UDP, l'envoi peut sembler réussi. Si c'est le routeur qui ne trouve pas le
  serveur, il peut prévenir la carte par un message ICMP.
- **La réponse a besoin de sa propre route.** Un exercice montre une demande arrivée et une réponse perdue. Un vrai
  serveur Linux peut, selon ses réglages, jeter la demande dès l'arrivée ; la page le signale.
- **TCP :** un SYN compte pour un dans la numérotation. Port sans service → le serveur répond RST : « Connection
  refused ». Paquet filtré sans réponse → attente, puis « Connection timed out ».
- **UDP :** pas de poignée de main. Port sans service → un message ICMP « port inaccessible » peut revenir. On le
  voit dans la trame, mais le programme n'est pas toujours prévenu. S'il se perd, rien ne distingue ce cas d'un
  paquet perdu.
- **Le temps est représenté par des étapes,** sans durée réelle. La page le dit.
- **Limites affichées :** ni perte aléatoire, ni congestion, ni fragmentation, ni sécurité.

Chaque retour nomme la **première** cause rencontrée. Les autres critères restent « Pas encore atteint » (DEC-011).
L'élève corrige, puis renvoie.

| Situation | Comportement attendu |
| --- | --- |
| `192.0.2.300`, préfixe `/40` | Champ nommé, règle rappelée, rien envoyé, saisie gardée. |
| Adresse du réseau ou de diffusion donnée à la carte | Refusée avec l'explication, pour les préfixes de l'exercice (`/24` à `/30`). |
| Routeur hors du réseau de la carte, par exemple `192.0.2.10/30` et `192.0.2.1` | Route refusée : « Ce routeur n'est pas sur le même réseau que la carte. » Saisie gardée. |
| Deux machines avec la même adresse | « Conflit d'adresses », avec les deux noms. La page précise que c'est une aide du site : Linux ne prévient pas toujours. |
| Adresse réelle saisie | Traitée dans la simulation seulement ; aucune requête. |
| Rechargement, hors connexion, fiche illisible | Comme `LAB-003-F01`. |

**Clavier, lecteur d'écran et petit écran.** Le schéma a une liste équivalente : « Carte → routeur → serveur ».
Chaque étape se lit dans l'ordre avec « Étape suivante » et « Étape précédente ». Rien ne bouge tout seul
(DEC-037). À 360 px, les machines sont l'une sous l'autre et la trame devient une liste de champs.

**Réussite et points.** L'état final du réseau est vérifié, puis la communication simulée : 20 points, une fois.
Suivre les étapes ne rapporte rien.

## Traçabilité et recette future

`LAB-003` → `LAB-003-F03` → `LAB-003-US03` (T07 à T09). Cahier §7.6. **Aucun de ces essais n'est encore exécuté.**

| Tâche | Test futur | État initial → action → résultat attendu |
| --- | --- | --- |
| LAB-003-T07 : simuler adresses et routes | TEST-LAB-003-12 | Exemple → envoyer → « Network is unreachable ». Ajouter la route → trame vers le routeur, message reçu, réponse revenue. |
| LAB-003-T07 | TEST-LAB-003-13 | Route de retour absente → demande arrivée, réponse perdue, cause nommée. Destinataire voisin éteint → « No route to host ». Deux routes possibles → la plus précise. |
| LAB-003-T07 | TEST-LAB-003-14 | `192.0.2.300`, `/40`, adresse de diffusion, doublon, `192.0.2.10/30` avec routeur `192.0.2.1` → refus expliqués, saisie gardée. |
| LAB-003-T08 : simuler TCP et UDP | TEST-LAB-003-15 | Séquences de départ 100 et 300 → connecter → SYN 100 ; SYN-ACK 300, accusé 101 ; ACK 101, accusé 301. Puis 5 octets envoyés → séquence 101, accusé 106. Port fermé → RST, « Connection refused ». Paquet filtré → « Connection timed out ». |
| LAB-003-T08 | TEST-LAB-003-16 | UDP reçu, port fermé, paquet perdu → trois parcours distincts sur le schéma ; jamais « connecté ». Port fermé et message ICMP perdu → le programme voit la même chose que pour un paquet perdu, et la page le dit. |
| LAB-003-T09 : montrer les échanges | TEST-LAB-003-17 | Outils réseau du navigateur ouverts → faire tout l'exercice, avec une adresse réelle → aucune requête vers cette adresse. |
| LAB-003-T09 | TEST-LAB-003-18 | Clavier, lecteur d'écran, 360 px, animations réduites → régler, avancer, ouvrir une trame → mêmes informations que le schéma, page non élargie. Limites et étapes sans durée affichées. Deux pannes → la première nommée. Réussir deux fois → 20 points, une fois. Rechargement, hors connexion, fiche illisible → comportements du tableau. |

## Décisions et hypothèses

**Déjà fixé :** règles des exercices (DEC-011) ; dix commandes au terminal (DEC-016) ; mouvement volontaire
(DEC-037).

**Accepté ensuite (DEC-052) :**

| Choix retenu | Pourquoi | Alternative écartée |
| --- | --- | --- |
| Des champs, avec la commande `ip` montrée | Le réseau d'abord, la syntaxe ensuite. | Ajouter `ip` au terminal. |
| IPv4 seulement au début | Moins de notions à la fois. | IPv4 et IPv6 ensemble. |
| Étapes sans durée ni perte aléatoire | Même exercice, même résultat pour tous. | Un réseau plus réaliste. |
| L'état d'un réseau devient un critère, **ce qui complète DEC-011** | Vérifier le résultat, pas les clics. | Des questions seulement. |
| Adresses réservées aux exemples | Aucun vrai équipement visé. | `192.168.0.0/16`, plus familier. |

## Passation

- **Leçons du niveau 7 :** dire où placer IPv6, VLAN, CAN et Modbus.
- **`EDU-002-F03` et `OPS-001-F03` :** ajouter un réseau comme état à vérifier ; contrôler les fiches.
- **Avant publication :** relever chaque message d'erreur sur un Linux 6.12 isolé, version notée.

## Revue spécialisée

| Profil | Constat | Traitement |
| --- | --- | --- |
| `ela-reseaux-embarques` | ARP et ICMP oubliés ; erreurs UDP trop simples ; routeur hors du réseau non traité. | Règles, cas et tests corrigés ; le cas UDP est vérifié dans le code de Linux 6.12. |
| `ela-exigences` | L'état d'un réseau complète DEC-011 sans le dire. | Soumis à accord. |

Contre-relecture favorable des profils cités. Dernières retouches reprises de leurs textes, sans nouvelle
relecture.

**Suite :** `LAB-003-F04`, comparaison des environnements.

## Sources

Lues le 27 décembre 2026 : [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737) (adresses IPv4 d'exemple) ; [RFC
9542](https://www.rfc-editor.org/rfc/rfc9542) (adresses Ethernet d'exemple) ; [RFC
9293](https://www.rfc-editor.org/rfc/rfc9293) (TCP) ; [RFC 768](https://www.rfc-editor.org/rfc/rfc768) (UDP) ; [RFC
826](https://www.rfc-editor.org/rfc/rfc826) (ARP) ; [RFC 792](https://www.rfc-editor.org/rfc/rfc792) (ICMP) ;
[connect(2)](https://man7.org/linux/man-pages/man2/connect.2.html) et
[ip(7)](https://man7.org/linux/man-pages/man7/ip.7.html) (erreurs) ; [traitement des erreurs UDP, Linux 6.12](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/udp.c).
La page [udp(7)](https://man7.org/linux/man-pages/man7/udp.7.html) annonce une erreur même sans connexion ; ce code
ne la transmet par défaut qu'à une socket connectée.
