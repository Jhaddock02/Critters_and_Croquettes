from datetime import date


class Goldfish:
    def __init__(self, name, species, area):
        self.name = name
        self.species = species
        self.area = area
        self.swimming = True
        self.date_added = date.today()


goldfish = Goldfish("Goldie", "goldfish", "Fish Tank")
goldfish = Goldfish("Goldie", "goldfish", "Fish Tank")
goldfish = Goldfish("Goldie", "goldfish", "Fish Tank")
