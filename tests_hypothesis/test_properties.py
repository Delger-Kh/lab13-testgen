"""Лаб 13, Хэсэг B — calc.py-гийн шинж чанарт суурилсан тестүүд (Hypothesis).

Шинж чанар бүрийн төрлийг [ТӨРӨЛ] гэж тэмдэглэв.
"""
from hypothesis import given, assume, example, strategies as st
import pytest

import calc

GRADE_ORDER = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}

valid_score = st.floats(min_value=0, max_value=100, allow_nan=False)


# 1. [ГАРАЛТЫН ОЛОНЛОГ] Хүчинтэй оноо бүр 5 үсгийн аль нэгийг өгнө.
@given(score=valid_score)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. [АЛДААНЫ ГЭРЭЭ] 0-100 гадуурх оноо ValueError өгнө.
@given(score=st.one_of(
    st.floats(max_value=-0.001, allow_nan=False, allow_infinity=False),
    st.floats(min_value=100.001, allow_nan=False, allow_infinity=False),
))
def test_letter_grade_rejects_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 3. [МОНОТОН] Оноо өсөхөд үнэлгээ буурахгүй.
@given(a=valid_score, b=valid_score)
def test_letter_grade_monotonic(a, b):
    lo, hi = min(a, b), max(a, b)
    assert GRADE_ORDER[calc.letter_grade(lo)] <= GRADE_ORDER[calc.letter_grade(hi)]


# 4. [МУЖ/ИНВАРИАНТ] Голч үргэлж 0-4 хооронд.
@given(scores=st.lists(valid_score, min_size=1, max_size=20))
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 5. [МЕТАМОРФ] Дүнгийн дарааллыг солиход голч өөрчлөгдөхгүй.
@given(scores=st.lists(valid_score, min_size=1, max_size=20), data=st.data())
def test_gpa_order_does_not_matter(scores, data):
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(shuffled) == pytest.approx(calc.gpa(scores))


# 6. [МЕТАМОРФ] Жагсаалтыг давхарлахад голч өөрчлөгдөхгүй.
@given(scores=st.lists(valid_score, min_size=1, max_size=20))
def test_gpa_doubling_list_keeps_average(scores):
    assert calc.gpa(scores + scores) == pytest.approx(calc.gpa(scores))


# 7. [ГАРАЛТЫН ОЛОНЛОГ] Тэтгэлэг зөвхөн 0, 50, 70, 100 байна.
@given(
    g=st.floats(min_value=0, max_value=4, allow_nan=False),
    credits=st.integers(min_value=0, max_value=40),
    violation=st.booleans(),
)
def test_scholarship_in_valid_set(g, credits, violation):
    assert calc.scholarship(g, credits, violation) in {0, 50, 70, 100}


# 8. [ИНВАРИАНТ] Зөрчилтэй бол үргэлж 0.
@given(
    g=st.floats(min_value=0, max_value=4, allow_nan=False),
    credits=st.integers(min_value=0, max_value=40),
)
def test_scholarship_zero_with_violation(g, credits):
    assert calc.scholarship(g, credits, True) == 0


# 9. [МОНОТОН] Голч өсөхөд тэтгэлэг буурахгүй.
@given(
    g1=st.floats(min_value=0, max_value=4, allow_nan=False),
    g2=st.floats(min_value=0, max_value=4, allow_nan=False),
    credits=st.integers(min_value=0, max_value=40),
)
def test_scholarship_monotonic_in_gpa(g1, g2, credits):
    lo, hi = min(g1, g2), max(g1, g2)
    assert calc.scholarship(lo, credits, False) <= calc.scholarship(hi, credits, False)


# 10. [АЛДААНЫ ГЭРЭЭ] gpa 0-4 гадуур эсвэл credits < 0 бол ValueError.
@given(
    g=st.floats(min_value=-10, max_value=10, allow_nan=False),
    credits=st.integers(min_value=-20, max_value=40),
)
def test_scholarship_rejects_invalid(g, credits):
    assume(g < 0 or g > 4 or credits < 0)
    with pytest.raises(ValueError):
        calc.scholarship(g, credits, False)


# 11. [АЛДААНЫ ГЭРЭЭ] Хоосон жагсаалтын голч ValueError өгнө.
def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# 12. [МУЖ] Бүх хэсэг спецификацийн муждаа байвал нийлбэр 0-100 хооронд.
@given(
    att=st.integers(min_value=0, max_value=10),
    lab=st.integers(min_value=0, max_value=40),
    quiz1=st.integers(min_value=0, max_value=10),
    quiz2=st.integers(min_value=0, max_value=10),
    exam=st.integers(min_value=0, max_value=30),
)
def test_total_score_in_range(att, lab, quiz1, quiz2, exam):
    assert 0 <= calc.total_score(att, lab, quiz1, quiz2, exam) <= 100


# 13. [АЛДААНЫ ГЭРЭЭ] total_score — ирц/сорил/шалгалтын нэг хэсгийг спецификациас
#     ӨРГӨН мужаар (-5..60) үүсгэж, бусдыг 0 байлгана. Муж дотор бол 0-100,
#     гадуур бол ValueError.
FIELDS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}


@given(field=st.sampled_from(["att", "quiz1", "quiz2", "exam"]),
       value=st.integers(min_value=-5, max_value=60))
def test_total_score_field_contract(field, value):
    args = {name: 0 for name in FIELDS}
    args[field] = value
    if 0 <= value <= FIELDS[field]:
        assert 0 <= calc.total_score(**args) <= 100
    else:
        with pytest.raises(ValueError):
            calc.total_score(**args)


# 14. [АЛДААНЫ ГЭРЭЭ] total_score — лабыг спецификациас ӨРГӨН мужаар (-5..60)
#     үүсгэнэ. 0..40 бол 0-100, гадуур бол ValueError.
#     @example(-1) нь сөрөг утгын замыг санамсаргүй байдлаас үл хамааран үргэлж шалгана.
@example(lab=-1)
@given(lab=st.integers(min_value=-5, max_value=60))
def test_total_score_lab_contract(lab):
    if 0 <= lab <= 40:
        assert 0 <= calc.total_score(0, lab, 0, 0, 0) <= 100
    else:
        with pytest.raises(ValueError):
            calc.total_score(0, lab, 0, 0, 0)
