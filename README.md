# Apple & blackberry crumble: a typed Python pipeline 🍎

A small, executable **teaching repository**. Each recipe step takes a typed state and returns a new typed state, just as an ETL pipeline transforms data from one known shape to another.

This app **describes** how to bake a crumble; it does not control kitchen equipment. The ingredient amounts below are a demonstration recipe for four portions, not a calibrated baking system.

## Quick start

Requires Python 3.11+.

```sh
python -m pip install -e '.[dev]'
python -m crumble.cli
python -m pytest
python -m mypy
```

If not installing the project, from the repo root run `PYTHONPATH=src python -m crumble.cli` (on Windows PowerShell: `$env:PYTHONPATH='src'; python -m crumble.cli`).

## Pipeline

`Ingredients → WashedFruit → PreparedFruit → FilledDish → ToppedDish → BakedCrumble`

```python
from crumble.pipeline import pipe
from crumble.recipe import (ingredients, wash_fruit, prepare_fruit,
                            fill_dish, add_topping, bake)

result = pipe(ingredients(), wash_fruit, prepare_fruit,
              fill_dish, add_topping, bake)
print(result.description)
```

**What this teaches:**

- `@dataclass(frozen=True)` expresses immutable, named states.
- The types at the boundaries describe required inputs and produced outputs.
- `pipe` uses `TypeVar` and `@overload` so a type checker can follow the state across up to six steps.
- The deliberately invalid program in `examples/type_error.py` is meant to fail static checking: it adds topping before preparing the dish.
- Runtime checks still matter: static types do not verify weights, oven temperature or actual doneness.

## Try the typing failure

```sh
python -m mypy examples/type_error.py
```

It should report an incompatible argument type. Contrast this with `python -m mypy`, which checks the valid project code and tests.

## Recipe represented

For **four portions**, the example uses 500 g peeled/chopped apples, 200 g blackberries, 50 g sugar and 1 tsp cinnamon for the filling; and 150 g plain flour, 90 g cold butter and 75 g demerara sugar for the crumb. Heat the oven to **180 °C fan** (200 °C conventional), arrange the fruit in a baking dish, scatter over rubbed-in crumble topping, and bake approximately **35–40 minutes** until the fruit is tender and the topping golden. Let stand briefly before serving. Cooking times are guidance, not a guarantee.

**Sources and inspiration:**
- [Good Food, Apple & blackberry crumble](https://www.bbcgoodfood.com/recipes/apple-blackberry-crumble)
- [Good Food, Quick crumble mix](https://www.bbcgoodfood.com/recipes/quick-crumble-mix)
- [Official Python typing documentation](https://typing.python.org/en/latest/)
- [mypy: Getting started](https://mypy.readthedocs.io/en/stable/getting_started.html)

The recipe wording and code are original teaching examples; the external recipes inform general cooking technique.

## Suggested exercises

1. Add `RestedCrumble` and a typed `rest` stage after `bake`.
2. Make topping ingredients a separate branch and combine it with filling.
3. Try swapping `prepare_fruit` and `wash_fruit`. What does mypy say?
4. Add unit tests for the instructions and ingredient constraints.
