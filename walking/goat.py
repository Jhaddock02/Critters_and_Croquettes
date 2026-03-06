from datetime import date


class Goat:
    def __init__(self, name, species, area):
        self.name = name
        self.species = species
        self.area = area
        self.walking = True
        self.date_added = date.today()


billy_the_kid = Goat("Billy the Kid", "domestic goat", "Petting Area")
jenny = Goat("Jenny", "domestic goat", "Petting Area")
