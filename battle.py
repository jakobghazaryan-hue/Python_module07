from ex0.creatures import CreatureFactory
from ex0.factory import FlameFactory, AquaFactory


def factory_verify(factory: CreatureFactory) -> None:
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack())


def battle(fact1: CreatureFactory, fact2: CreatureFactory) -> None:
    c1 = fact1.create_base()
    c2 = fact2.create_base()
    print(c1.describe())
    print("vs.")
    print(c2.describe())
    print("fight!")
    print(c1.attack())
    print(c2.attack())


def main() -> None:
    f_factor = FlameFactory()
    a_factor = AquaFactory()

    print("Testing factory")
    factory_verify(f_factor)

    print("\nTesting factory")
    factory_verify(a_factor)

    print("\nTesting battle")
    battle(f_factor, a_factor)


if __name__ == "__main__":
    main()
