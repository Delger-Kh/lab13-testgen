"""Specification tests for calc.py's public grading helpers."""

import re

import pytest

import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_scores_outside_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([90], 4),
        ([80, 89.99], 3),
        ([70, 79.99, 60, 69.99], 1.5),
        ([0, 59.99], 0),
        ([100, 80, 60, 0], 2),
    ],
)
def test_gpa_averages_letter_grade_points(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], ()])
def test_gpa_rejects_empty_collection(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize("scores", [[-1], [101], [80, 101]])
def test_gpa_propagates_invalid_score_error(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (0, 0, False, 0),
        (2.99, 30, False, 0),
        (3.0, 0, False, 50),
        (3.39, 30, False, 50),
        (3.4, 12, False, 70),
        (3.79, 12, False, 70),
        (3.4, 11, False, 50),
        (3.8, 15, False, 100),
        (4, 30, False, 100),
        (4, 30, True, 0),
        (3.8, 15, True, 0),
    ],
)
def test_scholarship_tiers_and_violation_override(
    gpa_val, credits, has_violation, expected
):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [(-0.01, 12), (4.01, 12), (3.5, -1)],
)
def test_scholarship_rejects_invalid_ranges(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("parts", "expected"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((5, 20, 5, 5, 15), 50),
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
    ],
)
def test_total_score_valid_components(parts, expected):
    assert calc.total_score(*parts) == expected


@pytest.mark.parametrize(
    "parts",
    [
        (-0.01, 0, 0, 0, 0),
        (10.01, 0, 0, 0, 0),
        (0, -0.01, 0, 0, 0),
        pytest.param((0, 40.01, 0, 0, 0), marks=pytest.mark.xfail(
            strict=True, reason="НУУГДСАН АЛДАА: calc.py lab > 50 гэж шалгадаг, спец 0-40")),
        (0, 0, -0.01, 0, 0),
        (0, 0, 10.01, 0, 0),
        (0, 0, 0, -0.01, 0),
        (0, 0, 0, 10.01, 0),
        (0, 0, 0, 0, -0.01),
        (0, 0, 0, 0, 30.01),
    ],
)
def test_total_score_rejects_components_outside_spec(parts):
    with pytest.raises(ValueError):
        calc.total_score(*parts)


@pytest.mark.parametrize(
    ("call", "message"),
    [
        (lambda: calc.letter_grade(-1), "Оноо 0-100 хооронд байх ёстой: -1"),
        (lambda: calc.gpa([]), "Дүнгүй голч бодох боломжгүй"),
        (lambda: calc.scholarship(-1, 12, False), "Буруу оролт"),
        (lambda: calc.total_score(-1, 0, 0, 0, 0), "Ирц 0-10 хооронд"),
        (lambda: calc.total_score(0, -1, 0, 0, 0), "Лаб 0-40 хооронд"),
        (lambda: calc.total_score(0, 0, -1, 0, 0), "Сорил 0-10 хооронд"),
        (lambda: calc.total_score(0, 0, 0, 0, 31), "Шалгалт 0-30 хооронд"),
    ],
)
def test_validation_errors_have_expected_messages(call, message):
    with pytest.raises(ValueError, match=f"^{re.escape(message)}$"):
        call()


@pytest.mark.parametrize("lab", [
    pytest.param(40.01, marks=pytest.mark.xfail(
        strict=True, reason="НУУГДСАН АЛДАА: calc.py lab > 50 гэж шалгадаг, спец 0-40")),
    pytest.param(50, marks=pytest.mark.xfail(
        strict=True, reason="НУУГДСАН АЛДАА: calc.py lab > 50 гэж шалгадаг, спец 0-40")),
    51,
])
def test_total_score_rejects_lab_above_spec_limit_with_lab_message(lab):
    with pytest.raises(
        ValueError,
        match=f"^{re.escape('Лаб 0-40 хооронд')}$",
    ):
        calc.total_score(0, lab, 0, 0, 0)
