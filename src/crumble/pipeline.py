"""A statically typed pipeline with overloads for up to six transformations."""
from collections.abc import Callable
from typing import TypeVar, overload

A = TypeVar("A")
B = TypeVar("B")
C = TypeVar("C")
D = TypeVar("D")
E = TypeVar("E")
F = TypeVar("F")
G = TypeVar("G")


@overload
def pipe(value: A, first: Callable[[A], B]) -> B: ...


@overload
def pipe(value: A, first: Callable[[A], B], second: Callable[[B], C]) -> C: ...


@overload
def pipe(value: A, first: Callable[[A], B], second: Callable[[B], C], third: Callable[[C], D]) -> D: ...


@overload
def pipe(value: A, first: Callable[[A], B], second: Callable[[B], C], third: Callable[[C], D], fourth: Callable[[D], E]) -> E: ...


@overload
def pipe(value: A, first: Callable[[A], B], second: Callable[[B], C], third: Callable[[C], D], fourth: Callable[[D], E], fifth: Callable[[E], F]) -> F: ...


@overload
def pipe(value: A, first: Callable[[A], B], second: Callable[[B], C], third: Callable[[C], D], fourth: Callable[[D], E], fifth: Callable[[E], F], sixth: Callable[[F], G]) -> G: ...


def pipe(value: object, *steps: Callable[[object], object]) -> object:
    """Run each transformation in order; overloads validate adjacent types."""
    for step in steps:
        value = step(value)
    return value
