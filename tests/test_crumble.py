from __future__ import annotations

from dataclasses import replace

from crumble.models import BakedCrumble, Doneness, Recipe, Texture
from crumble.pipeline import Pipeline, step
from crumble.recipe import build_pipeline
from crumble.units import Celsius, Minutes


def test_default_recipe_is_golden() -> None:
    r = Recipe()
    assert build_pipeline(r).run(r).doneness is Doneness.GOLDEN


def test_too_hot_burns() -> None:
    r = replace(Recipe(), oven_temp=Celsius(230))
    assert build_pipeline(r).run(r).doneness is Doneness.BURNT


def test_too_short_is_pale() -> None:
    r = replace(Recipe(), bake_time=Minutes(15))
    assert build_pipeline(r).run(r).doneness is Doneness.PALE


def test_apples_lose_peel_weight() -> None:
    r = Recipe()
    result: BakedCrumble = build_pipeline(r).run(r)
    assert result.crumble.base.fruit.apple_slices < r.apples


def test_buttery_topping_is_clumpy() -> None:
    from crumble.units import Grams

    r = replace(Recipe(), butter=Grams(200))
    assert build_pipeline(r).run(r).crumble.topping.texture is Texture.CLUMPY


def test_trace_logs_each_step() -> None:
    lines: list[str] = []
    r = Recipe()
    build_pipeline(r).run_traced(r, log=lines.append)
    assert len(lines) == 3


def test_generic_pipeline_composes() -> None:
    @step("double")
    def double(x: int) -> int:
        return x * 2

    @step("to text")
    def to_text(x: int) -> str:
        return str(x)

    assert Pipeline.start(double).then(to_text).run(21) == "42"
