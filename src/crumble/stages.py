"""Typed transformations representing the steps in the recipe."""

from crumble.models import (
    AssembledCrumble, BakedCrumble, CrumbleTopping, FruitPreparation,
    PreparedComponents, PreparedFilling, PreparedFruit, RawIngredients,
    ServedCrumble,
)


def prepare_fruit(ingredients: RawIngredients) -> PreparedFruit:
    """Wash the blackberries; core and slice the apples."""
    return PreparedFruit(
        apple_slices=ingredients.apples,
        blackberries_g=ingredients.blackberries_g,
        preparation=FruitPreparation.WASHED_AND_SLICED,
    )


def sweeten_fruit(fruit: PreparedFruit, sugar_g: int) -> PreparedFilling:
    """Mix the prepared fruit with sugar."""
    if sugar_g < 0:
        raise ValueError("Filling sugar quantity cannot be negative.")
    return PreparedFilling(fruit=fruit, sugar_g=sugar_g)


def make_topping() -> CrumbleTopping:
    """Rub butter into flour, then stir through the sugar."""
    return CrumbleTopping(flour_g=200, butter_g=100, sugar_g=75)


def prepare_components(ingredients: RawIngredients) -> PreparedComponents:
    """Prepare the fruit filling and crumble topping in separate branches."""
    fruit = prepare_fruit(ingredients)
    filling = sweeten_fruit(fruit, ingredients.fruit_sugar_g)
    topping = make_topping()
    return PreparedComponents(filling=filling, topping=topping)


def assemble(components: PreparedComponents) -> AssembledCrumble:
    """Spoon the filling into a dish and cover with crumble topping."""
    return AssembledCrumble(
        filling=components.filling,
        topping=components.topping,
    )


def bake(
    crumble: AssembledCrumble,
    temperature_c: int = 180,
    baking_time_minutes: int = 40,
) -> BakedCrumble:
    """Bake until the fruit bubbles and the topping is golden."""
    if temperature_c <= 0:
        raise ValueError("Oven temperature must be above zero.")
    if baking_time_minutes <= 0:
        raise ValueError("Baking time must be above zero.")
    return BakedCrumble(
        assembled=crumble,
        temperature_c=temperature_c,
        baking_time_minutes=baking_time_minutes,
        topping_is_golden=True,
    )


def serve(crumble: BakedCrumble, servings: int = 6) -> ServedCrumble:
    """Portion the crumble and serve, traditionally with custard."""
    if servings <= 0:
        raise ValueError("Serving count must be above zero.")
    return ServedCrumble(baked=crumble, servings=servings)
