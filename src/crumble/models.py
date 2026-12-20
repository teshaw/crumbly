"""Lesson 2: each stage of the recipe is its own immutable type.

Because every step consumes one type and returns another, the type checker
stops you baking before assembling, or assembling before preparing.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from crumble.units import Celsius, Grams, Millilitres, Minutes


class Texture(Enum):
    SANDY = "sandy"
    RUBBLY = "rubbly"
    CLUMPY = "clumpy"


class Doneness(Enum):
    PALE = "pale"
    GOLDEN = "golden"
    BURNT = "burnt"


@dataclass(frozen=True)
class Recipe:
    """The raw inputs. Serves 6 by default."""

    apples: Grams = Grams(700)
    blackberries: Grams = Grams(200)
    fruit_sugar: Grams = Grams(60)
    lemon_juice: Millilitres = Millilitres(15)
    flour: Grams = Grams(150)
    oats: Grams = Grams(50)
    topping_sugar: Grams = Grams(75)
    butter: Grams = Grams(115)
    oven_temp: Celsius = Celsius(180)
    bake_time: Minutes = Minutes(40)


@dataclass(frozen=True)
class PreparedFruit:
    apple_slices: Grams
    blackberries: Grams
    sugar: Grams
    lemon_juice: Millilitres


@dataclass(frozen=True)
class FruitBase:
    """Fruit tossed and spread in the baking dish."""

    fruit: PreparedFruit
    dish_name: str


@dataclass(frozen=True)
class Topping:
    weight: Grams
    texture: Texture


@dataclass(frozen=True)
class UnbakedCrumble:
    base: FruitBase
    topping: Topping
    oven_temp: Celsius
    bake_time: Minutes


@dataclass(frozen=True)
class BakedCrumble:
    crumble: UnbakedCrumble
    doneness: Doneness

    def describe(self) -> str:
        c = self.crumble
        return (
            f"{self.doneness.value} crumble: {c.base.fruit.apple_slices}g apple, "
            f"{c.base.fruit.blackberries}g blackberry, {c.topping.texture.value} "
            f"topping, {c.bake_time} min at {c.oven_temp}C"
        )
