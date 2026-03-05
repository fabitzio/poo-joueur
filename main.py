class Joueur():
    def __init__(self, nom, temps_de_jeu=0, quetes_reussies=0, armes=None): 
        self.nom=nom
        self.temps_de_jeu=temps_de_jeu
        self.quetes_reussies=quetes_reussies
        self.armes=armes if armes is not None else []
    def ajouter_arme(self,arme):
        self.armes.append(arme)
        print(f"{arme} ajoutée à l'inventaire de {self.nom}")
    def completer_quete(self,nom_quete):
        self.quetes_reussies+=1
        print(f"La quête {nom_quete} a été ajoutée aux quêtes réussies, Bien joué!")
    def ajouter_temps(self,minutes):
        self.temps_de_jeu+=minutes
        print(f"Temps de jeu total: {self.temps_de_jeu}")
    def afficher_stats(self):
        print(f"""
              joueur: {self.nom}
              temps de jeu: {self.temps_de_jeu} minutes
              nombre de quêtes achevées: {self.quetes_reussies}
              liste des armes: {self.armes}
              """)


class Guerrier(Joueur):
    def __init__(self, nom, temps_de_jeu, quetes_reussies, armes, armure):
        super().__init__(nom, temps_de_jeu, quetes_reussies, armes)
        self.armure=armure
    def afficher_stats(self):
        super().afficher_stats()
        print(f"Armure: {self.armure}")

class Mage(Joueur):
    def __init__(self, nom, temps_de_jeu, quetes_reussies, armes,sorts=None):
        super().__init__(nom, temps_de_jeu, quetes_reussies, armes)
        self.sorts=sorts if sorts is not None else []
    def apprendre_sort(self,sort):
        self.sorts.append(sort)
        print(f"Le sort {sort} a bien été ajouté")
    def afficher_stats(self):
        super().afficher_stats()
        print(f"Voici la liste des sorts: {self.sorts}")

joueur1 = Joueur("Fabrice")
joueur1.ajouter_arme("épée")
joueur1.ajouter_temps(22)
joueur1.completer_quete("Récupeérer la carte au trèsor")
joueur1.ajouter_arme("arc")
joueur1.ajouter_temps(45)
joueur1.afficher_stats()
joueur2 = Joueur("Jean-Guy")
joueur1.ajouter_arme("épée")
print(joueur2.armes)

guerrier1 = Guerrier("Arthur", 0, 0, None, "acier")
guerrier1.ajouter_arme("hache")
guerrier1.completer_quete("Tuer le dragon")
guerrier1.ajouter_temps(17)
guerrier1.afficher_stats()
joueur1.afficher_stats()

mage1 = Mage("Merlin", 0, 0, None)
mage1.apprendre_sort("boule de feu")
mage1.ajouter_arme("bâton")
mage1.afficher_stats()