"""The individual recipe steps.  Each is a pure, typed function."""
from __future__ import annotations

from crumble.models import (
    BakedCrumble,
    Doneness,
    FruitBase,
    PreparedFruit,
    Recipe,
    Texture,
    Topping,
    UnbakedCrumble,
)
from crumble.pipeline import Step, step
from crumble.units import Grams

PEEL_AND_CORE_YIELD = 0.85  # roughly 15% of an apple's weight is peel and core


# --- fruit branch: Recipe -> PreparedFruit -> FruitBase -----------------------

@step("peel, core and slice apples; rinse blackberries")
def prepare_fruit(r: Recipe) -> PreparedFruit:
    return PreparedFruit(
        apple_slices=Grams(int(r.apples * PEEL_AND_CORE_YIELD)),
        blackberries=r.blackberries,
        sugar=r.fruit_sugar,
        lemon_juice=r.lemon_juice,
    )


@step("toss fruit with sugar and lemon, spread in dish")
def fill_dish(fruit: PreparedFruit) -> FruitBase:
    return FruitBase(fruit=fruit, dish_name="23cm baking dish")


# --- topping branch: Recipe -> Topping ----------------------------------------

@step("rub butter into flour, oats and sugar")
def make_topping(r: Recipe) -> Topping:
    weight = Grams(r.flour + r.oats + r.topping_sugar + r.butter)
    # Cold, cubed butter gives a rubbly texture; too much butter turns clumpy.
    texture = Texture.CLUMPY if r.butter > r.flour else Texture.RUBBLY
    return Topping(weight=weight, texture=texture)


# --- joined stages -------------------------------------------------------------

def assemble(r: Recipe) -> Step[tuple[FruitBase, Topping], UnbakedCrumble]:
    @step("scatter topping over fruit; set oven")
    def _assemble(parts: tuple[FruitBase, Topping]) -> UnbakedCrumble:
        base, topping = parts
        return UnbakedCrumble(
            base=base, topping=topping, oven_temp=r.oven_temp, bake_time=r.bake_time
        )

    return _assemble


@step("bake until golden and bubbling")
def bake(c: UnbakedCrumble) -> BakedCrumble:
    if c.oven_temp > 210 or c.bake_time > 60:
        doneness = Doneness.BURNT
    elif c.oven_temp < 160 or c.bake_time < 30:
        doneness = Doneness.PALE
    else:
        doneness = Doneness.GOLDEN
    return BakedCrumble(crumble=c, doneness=doneness)
