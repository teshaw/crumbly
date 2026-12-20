"""Every function models one baking action as a typed state transition."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Ingredients:
    apples_g: int
    blackberries_g: int
    filling_sugar_g: int
    cinnamon_tsp: float
    flour_g: int
    butter_g: int
    topping_sugar_g: int


@dataclass(frozen=True)
class WashedFruit:
    items: Ingredients
    instructions: tuple[str, ...]


@dataclass(frozen=True)
class PreparedFruit:
    items: Ingredients
    instructions: tuple[str, ...]


@dataclass(frozen=True)
class FilledDish:
    items: Ingredients
    instructions: tuple[str, ...]


@dataclass(frozen=True)
class ToppedDish:
    items: Ingredients
    instructions: tuple[str, ...]


@dataclass(frozen=True)
class BakedCrumble:
    items: Ingredients
    instructions: tuple[str, ...]
    temperature_c_fan: int
    bake_minutes: tuple[int, int]

    @property
    def description(self) -> str:
        return "\n".join(f"{number}. {instruction}" for number, instruction in enumerate(self.instructions, 1))


def ingredients() -> Ingredients:
    return Ingredients(500, 200, 50, 1.0, 150, 90, 75)


def wash_fruit(items: Ingredients) -> WashedFruit:
    if items.apples_g <= 0 or items.blackberries_g <= 0:
        raise ValueError("Fruit quantities must be positive")
    return WashedFruit(items, ("Wash the apples and blackberries; drain the berries gently.",))


def prepare_fruit(state: WashedFruit) -> PreparedFruit:
    return PreparedFruit(state.items, state.instructions + (
        "Peel and core the apples, then chop them into bite-sized pieces.",
    ))


def fill_dish(state: PreparedFruit) -> FilledDish:
    items = state.items
    return FilledDish(items, state.instructions + (
        f"Heat the oven to 180 °C fan (200 °C conventional). Combine {items.apples_g} g apple, "
        f"{items.blackberries_g} g blackberries, {items.filling_sugar_g} g sugar "
        f"and {items.cinnamon_tsp:g} tsp cinnamon in a baking dish.",
    ))


def add_topping(state: FilledDish) -> ToppedDish:
    items = state.items
    return ToppedDish(items, state.instructions + (
        f"Rub {items.butter_g} g cold butter into {items.flour_g} g plain flour "
        f"until crumbly. Stir in {items.topping_sugar_g} g demerara sugar "
        "and scatter the topping evenly over the fruit.",
    ))


def bake(state: ToppedDish) -> BakedCrumble:
    return BakedCrumble(state.items, state.instructions + (
        "Bake for roughly 35–40 minutes until the topping is golden and the apples "
        "are tender. Let stand for 5 minutes before serving.",
    ), temperature_c_fan=180, bake_minutes=(35, 40))
