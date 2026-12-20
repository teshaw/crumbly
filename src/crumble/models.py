"""Data models for the stages of making a crumble."""

from dataclasses import dataclass
from enum import Enum


class FruitPreparation(str, Enum):
    """How the fruit has been prepared."""

    WASHED_AND_SLICED = "washed_and_sliced"


@dataclass(frozen=True, slots=True)
class RawIngredients:
    """Unprepared fruit and the quantities needed for the recipe."""

    apples: int
    blackberries_g: int
    fruit_sugar_g: int = 40

    def __post_init__(self) -> None:
        if self.apples <= 0:
            raise ValueError("The recipe needs at least one apple.")
        if self.blackberries_g < 0:
            raise ValueError("Blackberry quantity cannot be negative.")
        if self.fruit_sugar_g < 0:
            raise ValueError("Fruit sugar quantity cannot be negative.")

    @classmethod
    def standard(cls) -> "RawIngredients":
        """Return the example recipe quantities (approximately 6 servings)."""
        return cls(apples=4, blackberries_g=200, fruit_sugar_g=40)


@dataclass(frozen=True, slots=True)
class PreparedFruit:
    """Fruit after washing, coring and slicing."""

    apple_slices: int
    blackberries_g: int
    preparation: FruitPreparation


@dataclass(frozen=True, slots=True)
class PreparedFilling:
    """Prepared fruit with sugar added."""

    fruit: PreparedFruit
    sugar_g: int


@dataclass(frozen=True, slots=True)
class CrumbleTopping:
    """Crumble topping ingredients combined with butter."""

    flour_g: int
    butter_g: int
    sugar_g: int


@dataclass(frozen=True, slots=True)
class PreparedComponents:
    """The independently prepared filling and topping."""

    filling: PreparedFilling
    topping: CrumbleTopping


@dataclass(frozen=True, slots=True)
class AssembledCrumble:
    """Filling and topping arranged in a baking dish."""

    filling: PreparedFilling
    topping: CrumbleTopping
    dish: str = "medium ovenproof dish"


@dataclass(frozen=True, slots=True)
class BakedCrumble:
    """Crumble after baking."""

    assembled: AssembledCrumble
    temperature_c: int
    baking_time_minutes: int
    topping_is_golden: bool


@dataclass(frozen=True, slots=True)
class ServedCrumble:
    """A baked crumble ready to serve."""

    baked: BakedCrumble
    servings: int
    accompaniment: str = "custard"
