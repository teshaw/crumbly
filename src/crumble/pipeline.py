"""A small, generic function-composition pipeline."""

from collections.abc import Callable
from typing import Generic, TypeVar

Input = TypeVar("Input")
Output = TypeVar("Output")
NextOutput = TypeVar("NextOutput")


class Pipe(Generic[Input, Output]):
    """Wrap a transformation so compatible transformations can be composed.

    Pipe[Input, Output] accepts an Input and produces an Output.
    The | operator composes it with Pipe[Output, NextOutput].
    """

    def __init__(self, function: Callable[[Input], Output]) -> None:
        self._function = function

    def __call__(self, value: Input) -> Output:
        """Execute this pipeline with an input value."""
        return self._function(value)

    def __or__(
        self,
        next_pipe: "Pipe[Output, NextOutput]",
    ) -> "Pipe[Input, NextOutput]":
        """Compose this stage with the next compatible stage."""
        return Pipe(lambda value: next_pipe(self._function(value)))


def pipe(function: Callable[[Input], Output]) -> Pipe[Input, Output]:
    """Convert a typed function into a composable Pipe."""
    return Pipe(function)
