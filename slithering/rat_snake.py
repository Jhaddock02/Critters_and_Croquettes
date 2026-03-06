from datetime import date


class Rat_snake:
    def __init__(self, name, species, area):
        self.name = name
        self.species = species
        self.area = area
        self.slithering = True
        self.date_added = date.today()


rat_snake = Rat_snake("Ronalson", "rat snake", "Glass Tank")
rat_snake = Rat_snake("Ronalson", "rat snake", "Glass Tank")
