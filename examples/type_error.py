"""INTENTIONALLY INCORRECT: run `python -m mypy examples/type_error.py`."""
from crumble.pipeline import pipe
from crumble.recipe import add_topping, ingredients, wash_fruit

# add_topping expects FilledDish, not WashedFruit.
wrong = pipe(ingredients(), wash_fruit, add_topping)
