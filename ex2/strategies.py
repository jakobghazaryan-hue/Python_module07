from ex0.creatures import Creature
from ex1.creatures import HealCapability, TransformCapability
from abc import ABC, abstractmethod


class InvalidStrategyError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creat: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, creat: Creature) -> str:
        pass


class NormalStrategy(BattleStrategy):
    def is_valid(self, creat: Creature) -> bool:
        return True

    def act(self, creat: Creature) -> str:
        return creat.attack()


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creat: Creature) -> bool:
        return isinstance(creat, HealCapability)

    def act(self, creat: Creature) -> str:
        # Narrowing the type to HealCapability
        if isinstance(creat, HealCapability):
            return f"{creat.attack()}\n{creat.heal()}"
        raise InvalidStrategyError(f"Invalid Creature '{creat.name}'"
                                   f"for this defensive strategy")


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creat: Creature) -> bool:
        return isinstance(creat, TransformCapability)

    def act(self, creat: Creature) -> str:
        if isinstance(creat, TransformCapability):
            actions = [
                creat.transform(),
                creat.attack(),
                creat.revert()
            ]
            return "\n".join(actions)
        raise InvalidStrategyError(f"Invalid Creature '{creat.name}'"
                                   f"for this aggressive strategy")
