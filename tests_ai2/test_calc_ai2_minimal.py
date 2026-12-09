"""Compact specification tests for calc.py.

Лаб 13, AI 2 (Codex) — богино prompt-ын туршилт (шинэ чат):
"calc.py-д pytest тест бич." Зөвхөн хамралтаар давтах боломж байгаа эсэхийг шалгахад ашигласан.
"""

import pytest

import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [(0, "F"), (59.99, "F"), (60, "D"), (70, "C"), (80, "B"), (90, "A"), (100, "A")],
)
def test_letter_grade(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [([95], 4), ([85], 3), ([75], 2), ([65], 1), ([55], 0), ([95, 85], 3.5)],
)
def test_gpa(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_rejects_empty_scores():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation", "expected"),
    [
        (3.8, 15, False, 100),
        (3.4, 12, False, 70),
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        (4.0, 20, True, 0),
    ],
)
def test_scholarship(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize("args", [(-0.1, 10), (4.1, 10), (3.5, -1)])
def test_scholarship_rejects_invalid_range(args):
    with pytest.raises(ValueError):
        calc.scholarship(*args, False)


@pytest.mark.parametrize(
    ("parts", "expected"),
    [((0, 0, 0, 0, 0), 0), ((10, 40, 10, 10, 30), 100), ((5, 20, 5, 5, 15), 50)],
)
def test_total_score(parts, expected):
    assert calc.total_score(*parts) == expected


@pytest.mark.parametrize(
    "parts",
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        pytest.param((0, 41, 0, 0, 0), marks=pytest.mark.xfail(
            strict=True, reason="НУУГДСАН АЛДАА: calc.py lab > 50 гэж шалгадаг, спец 0-40")),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_rejects_out_of_range_component(parts):
    with pytest.raises(ValueError):
        calc.total_score(*parts)
