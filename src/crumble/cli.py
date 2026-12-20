"""Run the illustrated recipe from the command line."""
from crumble.pipeline import pipe
from crumble.recipe import add_topping, bake, fill_dish, ingredients, prepare_fruit, wash_fruit


def main() -> None:
    result = pipe(ingredients(), wash_fruit, prepare_fruit, fill_dish, add_topping, bake)
    print("Apple and blackberry crumble | serves 4")
    print(result.description)


if __name__ == "__main__":
    main()
