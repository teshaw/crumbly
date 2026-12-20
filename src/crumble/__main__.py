from __future__ import annotations

from crumble.models import Recipe
from crumble.recipe import build_pipeline


def main() -> None:
    recipe = Recipe()
    result = build_pipeline(recipe).run_traced(recipe)
    print(result.describe())


if __name__ == "__main__":
    main()
