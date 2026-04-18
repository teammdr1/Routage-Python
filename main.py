class Reseau:
  def __init__(self):
    self.routeurs = []

  def ajouter_router(self, routeur):
    self.routeurs.append(routeur)

  def initialiser_table(self):
    for rouuteur in self.routeurs:
      routeur.initialiser_table()

  def echanger_tables(self):
    for r1 in self.routeurs:
      for r2 in self.routeurs:
        if r1 != r2 and r1.reseau_commun(r2) is not None:
          r1.mettre_a_jour_table(r2)

  def nb_reseaux_total(self):
    reseaux = []
    for routeurs in self.routeurs:
      for reseau  in routeur.interfaces:
        if reseau not in reseaux:
          reseaux.append(reseau)
    return len(reseaux)

  def tables_completes(self):
        n = self.nb_reseaux_total()
        for routeur in self.routeurs:
            if routeur.nb_reseaux_connus() != n:
                return False
        return True

    def convergence(self):
        while not self.tables_completes():
            self.echanger_tables()

    def lancer_rip(self):
        self.initialiser_tables()
        self.convergence()

    def __str__(self):
        return "\n".join(str(r) for r in self.routeurs)

class Routeur:
  def __init__(self, nom, interfaces):
    self.nom = nom
    self.interfaces = interfaces
    self.table = {
      "Réseau cible": [],
      "IP Routeur": [],
      "IP Voisin": [],
      "Nb routeurs": []
    }

  def port_vers(self, sous_reseau):
    return self.interfaces(sous_reseau)

  def nb_reseaux_connus(self):
        return len(self.table["Réseau cible"])

    def initialiser_table(self):
        for reseau, port in self.interfaces.items():
            self.table["Réseau cible"].append(reseau)
            self.table["IP routeur"].append(port)
            self.table["IP voisin"].append(None)
            self.table["Nb routeurs"].append(1)

    def reseau_commun(self, routeur):
        for reseau in self.interfaces:
            if reseau in routeur.interfaces:
                return reseau
        return None

    def mettre_a_jour_table(self, routeur):
        sous_reseau = self.reseau_commun(routeur)
        if sous_reseau is None:
            return

        for i in range(len(routeur.table["Réseau cible"])):
            reseau = routeur.table["Réseau cible"][i]
            distance = routeur.table["Nb routeurs"][i] + 1

            if reseau not in self.table["Réseau cible"]:
                self.table["Réseau cible"].append(reseau)
                self.table["IP routeur"].append(self.port_vers(sous_reseau))
                self.table["IP voisin"].append(routeur.port_vers(sous_reseau))
                self.table["Nb routeurs"].append(distance)
            else:
                j = self.table["Réseau cible"].index(reseau)
                if distance < self.table["Nb routeurs"][j]:
                    self.table["IP routeur"][j] = self.port_vers(sous_reseau)
                    self.table["IP voisin"][j] = routeur.port_vers(sous_reseau)
                    self.table["Nb routeurs"][j] = distance

    def __str__(self):
        res = self.nom + "\n"
        for t, liste in self.table.items():
            res += "{:13}".format(t)
            for ad in liste:
                res += "{:^13}".format(str(ad))
            res += "\n"
        return res  
