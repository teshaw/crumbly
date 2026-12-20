"""Lesson 3: a generic, composable pipeline.

``Pipeline[In, Out]`` chains ``Step[A, B]`` objects.  ``then`` only accepts a
step whose input type matches the pipeline's current output type, so a
mis-ordered pipeline is a *type error*, not a runtime surprise.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Generic, TypeVar

In = TypeVar("In")
Out = TypeVar("Out")
Mid = TypeVar("Mid")
Next = TypeVar("Next")
A = TypeVar("A")
B = TypeVar("B")


@dataclass(frozen=True)
class Step(Generic[A, B]):
    """A named, typed transformation from A to B."""

    name: str
    fn: Callable[[A], B]

    def __call__(self, value: A) -> B:
        return self.fn(value)


def step(name: str) -> Callable[[Callable[[A], B]], Step[A, B]]:
    """Decorator: turn a plain function into a named ``Step``."""

    def wrap(fn: Callable[[A], B]) -> Step[A, B]:
        return Step(name, fn)

    return wrap


@dataclass(frozen=True)
class Pipeline(Generic[In, Out]):
    steps: tuple[Step[object, object], ...] = ()
    _run: Callable[[In], Out] | None = None

    @staticmethod
    def start(first: Step[A, B]) -> Pipeline[A, B]:
        return Pipeline(steps=(first,), _run=first.fn)  # type: ignore[arg-type]

    def then(self, nxt: Step[Out, Next]) -> Pipeline[In, Next]:
        prev = self._run
        assert prev is not None
        return Pipeline(
            steps=(*self.steps, nxt),  # type: ignore[arg-type]
            _run=lambda x: nxt.fn(prev(x)),
        )

    def run(self, value: In) -> Out:
        assert self._run is not None
        return self._run(value)

    def run_traced(self, value: In, log: Callable[[str], None] = print) -> Out:
        """Run step by step, logging each step name and its output type."""
        current: object = value
        for i, s in enumerate(self.steps, 1):
            current = s.fn(current)
            log(f"{i:>2}. {s.name} -> {type(current).__name__}")
        return current  # type: ignore[return-value]


def fan_out(
    left: Pipeline[In, A], right: Pipeline[In, B]
) -> Pipeline[In, tuple[A, B]]:
    """Run two pipelines on the same input (fruit and topping) and pair results."""
    both: Step[In, tuple[A, B]] = Step(
        f"({' | '.join(s.name for s in left.steps)}) + "
        f"({' | '.join(s.name for s in right.steps)})",
        lambda x: (left.run(x), right.run(x)),
    )
    return Pipeline.start(both)
