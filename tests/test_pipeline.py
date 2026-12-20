from crumble.pipeline import pipe


def double(value: int) -> int:
    return value * 2


def stringify(value: int) -> str:
    return f"quantity: {value}"


def test_pipe_executes_function() -> None:
    assert pipe(double)(3) == 6


def test_pipe_composes_functions() -> None:
    recipe = pipe(double) | pipe(stringify)
    assert recipe(4) == "quantity: 8"
