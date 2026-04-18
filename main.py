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
