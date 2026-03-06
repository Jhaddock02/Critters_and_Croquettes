from datetime import date


class Copperhead:
    def __init__(self, name, species, area):
        self.name = name
        self.species = species
        self.area = area
        self.slithering = True
        self.date_added = date.today()


copperhead = Copperhead("Copper", "copperhead snake", "Glass Tank")
copperhead = Copperhead("Copper", "copperhead snake", "Glass Tank")
copperhead = Copperhead("Copper", "copperhead snake", "Glass Tank")
