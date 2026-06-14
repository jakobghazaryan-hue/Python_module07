from ex0.creatures import CreatureFactory
from ex1.creatures import Sproutling, Bloomelle, Shiftling, Morphagon


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Sproutling:
        return Sproutling(name="Sproutling", typ="Grass")

    def create_evolved(self) -> Bloomelle:
        return Bloomelle(name="Bloomelle", typ="Grass/Fairy")


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> Shiftling:
        return Shiftling(name="Shiftling", typ="Normal")

    def create_evolved(self) -> Morphagon:
        return Morphagon(name="Morphagon", typ="Normal/Dragon")
