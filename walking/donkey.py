from datetime import date


class Donkey:
    def __init__(self, name, species, area):
        self.name = name
        self.species = species
        self.area = area
        self.walking = True
        self.date_added = date.today()


donkey_kong = Donkey("Donkey Kong", "domestic donkey", "Petting Area")
eeyore = Donkey("Eeyore", "domestic donkey", "Petting Area")
