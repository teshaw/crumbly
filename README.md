# typed-recipes

A runnable Python project demonstrating **static typing**, **functional composition**, and **pipeline processing** through the process of making an apple and blackberry crumble.

## What it demonstrates

- Typed data models using `dataclass` and `Enum`
- Immutable recipe-stage data using frozen dataclasses
- Generic pipeline composition with `Pipe[Input, Output]`
- Function composition using the `|` operator
- Separate preparation branches for filling and topping
- Runtime validation and meaningful exceptions
- Unit tests with `pytest`
- Static analysis with `mypy` and `pyright`
- GitHub Actions CI for tests, type checks and linting

## Requirements

Python 3.11 or newer.

## Quick start

```bash
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

python -m pip install -e ".[dev]"
python examples/basic_recipe.py
```

Run quality checks:

```bash
pytest
mypy src
pyright
ruff check .
```

## The recipe as a pipeline

```text
Raw ingredients
      |
      v
Prepare fruit --> Sweeten filling --\
                                     +--> Assemble --> Bake --> Serve
Make crumble topping ---------------/
```

The fruit filling and crumble topping are prepared independently, then combined during assembly.

## A small example

```python
from crumble.models import RawIngredients
from crumble.pipeline import pipe
from crumble.stages import prepare_components, assemble, bake, serve

recipe = (
    pipe(prepare_components)
    | pipe(assemble)
    | pipe(bake)
    | pipe(serve)
)

result = recipe(RawIngredients.standard())
print(result)
```

Each `Pipe` carries two type parameters: its input type and output type. For example, `Pipe[AssembledCrumble, BakedCrumble]` describes a stage that accepts an assembled crumble and produces a baked crumble.

The `|` operator composes compatible stages. A type checker can identify a mismatch when one stage's output type is not accepted by the next stage.

> Python annotations are not runtime enforcement. Use a static type checker to detect type mismatches before execution, and use tests and validation for runtime behaviour.

## Repository layout

```text
typed-recipes/
├── .github/workflows/ci.yml
├── examples/
│   ├── basic_recipe.py
│   └── show_type_error.py
├── src/crumble/
│   ├── __init__.py
│   ├── models.py
│   ├── pipeline.py
│   └── stages.py
├── tests/
│   ├── test_models.py
│   ├── test_pipeline.py
│   └── test_stages.py
├── .gitignore
├── pyproject.toml
└── README.md
```

## Learning path

1. Start with `models.py`: see how ingredients and intermediate states are represented.
2. Read `stages.py`: each function is a small, typed transformation.
3. Read `pipeline.py`: see how generic types describe compatible stages.
4. Run `examples/basic_recipe.py`: follow the recipe from raw ingredients to serving.
5. Run the tests: see how individual transformations and the complete recipe are verified.
6. Try `examples/show_type_error.py`: run `mypy` or `pyright` against it to see a deliberate type mismatch.

## Try extending it

- Add cinnamon as an optional filling ingredient.
- Add a `Cooling` stage before serving.
- Scale quantities for a chosen number of servings.
- Add a `Protocol` and compare it with the current `Pipe` class.
- Add timing and logging around each pipeline stage.
- Add another recipe that reuses the pipeline abstraction.

Ingredient quantities are represented in grams, while fruit counts are integers. This keeps the example focused on typing and pipeline composition rather than introducing a unit-of-measurement library.
