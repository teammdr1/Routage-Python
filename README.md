## Simulation de routage en Python

Ce code met en place une simulation simple d’un protocole de routage de type RIP en Python.

**Structure générale :**

* **Classe `Reseau`**

  * Gère l’ensemble des routeurs.
  * Permet :

    * d’ajouter des routeurs (`ajouter_routeur`)
    * d’initialiser leurs tables (`initialiser_tables`)
    * de simuler les échanges d’informations (`echanger_tables`)
    * de vérifier si toutes les tables sont complètes (`tables_completes`)
    * de lancer la convergence du réseau (`convergence`, `lancer_rip`)
  * La convergence correspond au moment où chaque routeur connaît tous les réseaux.

* **Classe `Routeur`**

  * Représente un routeur avec :

    * un nom
    * des interfaces (réseau → adresse IP)
    * une table de routage
  * Fonctionnalités principales :

    * `initialiser_table` : ajoute les réseaux directement connectés
    * `reseau_commun` : détecte un réseau partagé avec un autre routeur
    * `mettre_a_jour_table` : met à jour la table en fonction des informations d’un voisin (logique RIP)
    * `nb_reseaux_connus` : nombre de réseaux connus

**Fonctionnement global :**

1. Création de plusieurs routeurs avec leurs réseaux.
2. Ajout dans un objet `Reseau`.
3. Lancement de `lancer_rip()` :

   * initialisation des tables
   * échanges successifs entre routeurs
   * arrêt lorsque toutes les tables sont complètes
4. Affichage final des tables de routage.

**Idée clé :**
Chaque routeur apprend progressivement les réseaux des autres via ses voisins, en mettant à jour les distances (nombre de routeurs traversés), jusqu’à ce que tout le réseau soit connu.

### Licence :
Ce projet est libre de droits et pour but éducatif.
