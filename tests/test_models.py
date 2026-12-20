import pytest

from crumble.models import RawIngredients


def test_standard_ingredients() -> None:
    ingredients = RawIngredients.standard()
    assert ingredients.apples == 4
    assert ingredients.blackberries_g == 200
    assert ingredients.fruit_sugar_g == 40


def test_rejects_zero_apples() -> None:
    with pytest.raises(ValueError, match="at least one apple"):
        RawIngredients(apples=0, blackberries_g=200)


def test_rejects_negative_blackberries() -> None:
    with pytest.raises(ValueError, match="cannot be negative"):
        RawIngredients(apples=4, blackberries_g=-1)
