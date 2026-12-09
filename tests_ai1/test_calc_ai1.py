"""AI 1 (Claude) — calc.py-гийн pytest тестүүд, 1-р давталт.

Prompt: "Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд,
алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий."
"""
import pytest

import calc


# ---------- letter_grade ----------
@pytest.mark.parametrize("score, expected", [
    (100, "A"), (90, "A"),
    (89.99, "B"), (80, "B"),
    (79.99, "C"), (70, "C"),
    (69.99, "D"), (60, "D"),
    (59.99, "F"), (0, "F"),
])
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------- gpa ----------
@pytest.mark.parametrize("scores, expected", [
    ([95], 4.0),
    ([95, 85], 3.5),
    ([95, 85, 75, 65, 55], 2.0),
    ([0, 0, 0], 0.0),
])
def test_gpa_values(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_gpa_invalid_score_raises():
    with pytest.raises(ValueError):
        calc.gpa([95, 120])


# ---------- scholarship ----------
@pytest.mark.parametrize("g, credits, violation, expected", [
    (4.0, 15, False, 100),
    (3.8, 15, False, 100),
    (3.8, 14, False, 70),
    (3.79, 15, False, 70),
    (3.4, 12, False, 70),
    (3.4, 11, False, 50),
    (3.39, 12, False, 50),
    (3.0, 0, False, 50),
    (2.99, 20, False, 0),
    (4.0, 20, True, 0),
])
def test_scholarship_tiers(g, credits, violation, expected):
    assert calc.scholarship(g, credits, violation) == expected


@pytest.mark.parametrize("g, credits", [(-0.1, 10), (4.1, 10), (3.5, -1)])
def test_scholarship_invalid(g, credits):
    with pytest.raises(ValueError):
        calc.scholarship(g, credits, False)


# ---------- total_score ----------
@pytest.mark.parametrize("args, expected", [
    ((0, 0, 0, 0, 0), 0),
    ((10, 40, 10, 10, 30), 100),
    ((5, 20, 5, 5, 15), 50),
])
def test_total_score_valid(args, expected):
    assert calc.total_score(*args) == expected


@pytest.mark.parametrize("args", [
    (-1, 0, 0, 0, 0), (11, 0, 0, 0, 0),
    (0, -1, 0, 0, 0),
    pytest.param((0, 41, 0, 0, 0), marks=pytest.mark.xfail(
        strict=True, reason="НУУГДСАН АЛДАА: calc.py lab > 50 гэж шалгадаг, спец 0-40")),
    (0, 0, -1, 0, 0), (0, 0, 11, 0, 0),
    (0, 0, 0, -1, 0), (0, 0, 0, 11, 0),
    (0, 0, 0, 0, -1), (0, 0, 0, 0, 31),
])
def test_total_score_out_of_range(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


# ХАССАН (hallucination): test_total_score_rejects_none — None оролтод ValueError
# хүлээсэн, гэтэл спецификаци None-ийн тухай юу ч заагаагүй; бодит код TypeError шиднэ.
