"""Run the complete apple and blackberry crumble pipeline."""

from crumble.models import RawIngredients
from crumble.pipeline import pipe
from crumble.stages import assemble, bake, prepare_components, serve


def main() -> None:
    recipe = (
        pipe(prepare_components)
        | pipe(assemble)
        | pipe(bake)
        | pipe(serve)
    )
    result = recipe(RawIngredients.standard())

    print("Apple and blackberry crumble is ready!")
    print(f"Servings: {result.servings}")
    print(f"Oven: {result.baked.temperature_c}°C")
    print(f"Baking time: {result.baked.baking_time_minutes} minutes")
    print(f"Accompaniment: {result.accompaniment}")


if __name__ == "__main__":
    main()
