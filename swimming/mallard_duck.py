from datetime import date


class Mallard:
    def __init__(self, name, species, area):
        self.name = name
        self.species = species
        self.area = area
        self.swimming = True
        self.date_added = date.today()


mallard = Mallard("Drake", "mallard duck", "Pond")
mallard = Mallard("Drake", "mallard duck", "Pond")
