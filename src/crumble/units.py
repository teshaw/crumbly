"""Lesson 1: NewType gives plain ints distinct, checker-enforced meanings."""
from __future__ import annotations

from typing import NewType

Grams = NewType("Grams", int)
Millilitres = NewType("Millilitres", int)
Celsius = NewType("Celsius", int)
Minutes = NewType("Minutes", int)

# mypy rejects: bake_time = Celsius(180) + Minutes(40) passed where Minutes is
# expected -- the units cannot be mixed up by accident.
