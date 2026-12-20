import pytest

from crumble.models import FruitPreparation, RawIngredients
from crumble.stages import (
    assemble, bake, make_topping, prepare_components, prepare_fruit,
    serve, sweeten_fruit,
)


def test_prepare_fruit() -> None:
    fruit = prepare_fruit(RawIngredients.standard())
    assert fruit.apple_slices == 4
    assert fruit.blackberries_g == 200
    assert fruit.preparation is FruitPreparation.WASHED_AND_SLICED


def test_sweeten_fruit() -> None:
    fruit = prepare_fruit(RawIngredients.standard())
    assert sweeten_fruit(fruit, 40).sugar_g == 40


def test_sweeten_fruit_rejects_negative_sugar() -> None:
    fruit = prepare_fruit(RawIngredients.standard())
    with pytest.raises(ValueError, match="cannot be negative"):
        sweeten_fruit(fruit, -5)


def test_make_topping() -> None:
    topping = make_topping()
    assert (topping.flour_g, topping.butter_g, topping.sugar_g) == (200, 100, 75)


def test_complete_recipe_stages() -> None:
    components = prepare_components(RawIngredients.standard())
    assembled = assemble(components)
    baked = bake(assembled)
    served = serve(baked)
    assert baked.temperature_c == 180
    assert baked.baking_time_minutes == 40
    assert baked.topping_is_golden is True
    assert served.servings == 6
    assert served.accompaniment == "custard"


def test_bake_rejects_invalid_temperature() -> None:
    assembled = assemble(prepare_components(RawIngredients.standard()))
    with pytest.raises(ValueError, match="temperature"):
        bake(assembled, temperature_c=0)


def test_serve_rejects_invalid_servings() -> None:
    baked = bake(assemble(prepare_components(RawIngredients.standard())))
    with pytest.raises(ValueError, match="Serving count"):
        serve(baked, servings=0)
