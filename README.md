# crumble-pipeline

A small Python repo that teaches **static typing** and **pipeline processing**
by baking an apple and blackberry crumble.

## Run it

```bash
pip install -e ".[dev]"
python -m crumble     # prints each step, then the baked result
mypy                  # strict type check
pytest
```

## What each file teaches

| File | Idea |
|---|---|
| `units.py` | `NewType`: `Grams`, `Celsius`, `Minutes` can't be mixed up |
| `models.py` | Frozen dataclasses and enums; one type per recipe stage |
| `pipeline.py` | `Generic[In, Out]` pipelines; `then()` only accepts a step whose input matches the previous output |
| `steps.py` | Pure typed functions turned into named `Step`s with a decorator |
| `recipe.py` | Fruit and topping branches run in parallel (`fan_out`), then join, then bake |

## The recipe as a type flow

```
Recipe ─┬─ prepare_fruit ─ fill_dish ──── FruitBase ─┐
        └─ make_topping ──────────────── Topping ────┴─ assemble ─ UnbakedCrumble ─ bake ─ BakedCrumble
```

See `tests/typing_errors.py.txt` for mistakes mypy will refuse, such as baking
before assembling or passing minutes where degrees are expected.

## Ideas to extend

- Add a `Protocol` for steps that can fail, returning `Result[T, Error]`
- Add `ParamSpec` to the `@step` decorator
- Swap fruit with a `Literal` or `TypedDict` config loaded from TOML
