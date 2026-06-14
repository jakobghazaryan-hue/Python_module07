from ex0.factory import AquaFactory, FlameFactory
from ex1.factory import HealingCreatureFactory, TransformCreatureFactory
from ex2.strategies import NormalStrategy, DefensiveStrategy
from ex2.strategies import AggressiveStrategy, InvalidStrategyError
from ex2.strategies import BattleStrategy
from typing import Any


def battle(opponents: list[tuple[Any, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory1, strategy1 = opponents[i]
            factory2, strategy2 = opponents[j]
            c1 = factory1.create_base()
            c2 = factory2.create_base()

            print("* Battle *")
            print(f"{c1.describe()}\nvs.\n{c2.describe()}\nnow fight!")
            try:
                print(strategy1.act(c1))
                print(strategy2.act(c2))

            except InvalidStrategyError as e:
                print(f"Battle error, aborting tournament: {e}")
                return


if __name__ == "__main__":
    fl: FlameFactory = FlameFactory()
    sp: HealingCreatureFactory = HealingCreatureFactory()
    sh: TransformCreatureFactory = TransformCreatureFactory()
    aq: AquaFactory = AquaFactory()
    normal: NormalStrategy = NormalStrategy()
    defensive: DefensiveStrategy = DefensiveStrategy()
    aggressive: AggressiveStrategy = AggressiveStrategy()
    opponents = [
        (fl, normal),
        (sp, defensive),
        (sh, aggressive),
        (aq, normal)
    ]
    battle(opponents)
