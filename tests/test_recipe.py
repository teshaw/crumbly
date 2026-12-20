import pytest

from crumble.pipeline import pipe
from crumble.recipe import (
    BakedCrumble, Ingredients, add_topping, bake, fill_dish,
    ingredients, prepare_fruit, wash_fruit,
)


def test_complete_pipeline() -> None:
    result = pipe(ingredients(), wash_fruit, prepare_fruit, fill_dish, add_topping, bake)
    assert isinstance(result, BakedCrumble)
    assert len(result.instructions) == 5
    assert result.temperature_c_fan == 180
    assert result.bake_minutes == (35, 40)
    assert "blackberries" in result.description


def test_invalid_fruit_quantity() -> None:
    items = Ingredients(0, 200, 50, 1.0, 150, 90, 75)
    with pytest.raises(ValueError, match="positive"):
        wash_fruit(items)
