"""Wire the steps into one end-to-end pipeline."""
from __future__ import annotations

from crumble.models import BakedCrumble, Recipe
from crumble.pipeline import Pipeline, fan_out
from crumble.steps import assemble, bake, fill_dish, make_topping, prepare_fruit


def build_pipeline(recipe: Recipe) -> Pipeline[Recipe, BakedCrumble]:
    fruit = Pipeline.start(prepare_fruit).then(fill_dish)
    topping = Pipeline.start(make_topping)
    return fan_out(fruit, topping).then(assemble(recipe)).then(bake)
