from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, typ: str) -> None:
        self.name: str = name
        self.typ: str = typ

    def describe(self) -> str:
        return f"{self.name} is a {self.typ} type Creature"

    @abstractmethod
    def attack(self) -> str:
        pass


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature:
        pass

    @abstractmethod
    def create_evolved(self) -> Creature:
        pass


class Flameling(Creature):
    def attack(self) -> str:
        return f"{self.name} uses Ember!"


class Pyrodon(Creature):
    def attack(self) -> str:
        return f"{self.name} uses Flamethrower!"


class Torragon(Creature):
    def attack(self) -> str:
        return f"{self.name} uses Hydro Pump!"


class Aquabub(Creature):
    def attack(self) -> str:
        return f"{self.name} uses Water Gun!"
