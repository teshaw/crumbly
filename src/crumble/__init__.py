"""Typed recipe pipeline for an apple and blackberry crumble."""

from crumble.models import (
    AssembledCrumble, BakedCrumble, CrumbleTopping, PreparedComponents,
    PreparedFilling, PreparedFruit, RawIngredients, ServedCrumble,
)
from crumble.pipeline import Pipe, pipe
from crumble.stages import assemble, bake, prepare_components, serve

__all__ = [
    "AssembledCrumble", "BakedCrumble", "CrumbleTopping", "Pipe",
    "PreparedComponents", "PreparedFilling", "PreparedFruit",
    "RawIngredients", "ServedCrumble", "assemble", "bake", "pipe",
    "prepare_components", "serve",
]
