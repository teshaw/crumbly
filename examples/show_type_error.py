"""Deliberately incorrect composition for a static type-checking demo.

Run:
    mypy examples/show_type_error.py
    pyright examples/show_type_error.py

The first stage outputs PreparedComponents, but serve expects BakedCrumble.
A static type checker should report the incompatible pipeline stages.
"""

from crumble.models import RawIngredients
from crumble.pipeline import pipe
from crumble.stages import prepare_components, serve

bad_recipe = pipe(prepare_components) | pipe(serve)  # intentional type error

# The value is included to show that the first stage's input is RawIngredients.
example_input = RawIngredients.standard()
