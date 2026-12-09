#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[])


def test_1():
    var_74 = calc_.gpa(scores={False, True})
    assert var_74 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_2():
    var_63 = calc_.scholarship(gpa_val=3, credits=True, has_violation=100)
    assert var_63 == 0
    var_70 = calc_.total_score(
        att=var_63, lab=var_63, quiz1=var_63, quiz2=var_63, exam=var_63
    )
    assert var_70 == 0


def test_3():
    var_48 = calc_.letter_grade(score=False)
    assert var_48 == "F"


def test_4():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=-1892.77,
            quiz1='\x0c".\x0cDjp\nh(vL&}',
            quiz2=b"&\x03\xacy\x06",
            exam=[],
        )


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(648.29,))


def test_6():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-577)


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"V\x83\xd5\xfa<\xa9B\x99o\xb0\xda\xc4\x1dR\xf2\xfb\xef")


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"_9\x85\x82<.\\\xb6K\x03\xb8")


def test_9():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-628,
            lab=b"bO\x06",
            quiz1={
                '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': 3849,
                "C": True,
            },
            quiz2=float,
            exam={},
        )


def test_10():
    with pytest.raises(ValueError):
        calc_.total_score(att=1043.04, lab=None, quiz1=-727, quiz2=-616.6, exam=True)


def test_11():
    var_63 = calc_.scholarship(gpa_val=3, credits=True, has_violation=100)
    assert var_63 == 0


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-1137.72,
            credits=[False, True, -2149.27],
            has_violation="9SV2;y/JS,P\t*Z\x0c",
        )


def test_13():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=1043.04, credits={"6&(W", "iaLPpBi/_", 3755}, has_violation=object
        )


def test_14():
    var_63 = calc_.scholarship(gpa_val=True, credits=1569, has_violation=())
    assert var_63 == 0


def test_15():
    var_70 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=661.02, quiz1=var_70, quiz2="#!c_U;3d/f*[C", exam=var_70
        )


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"M\xeft")


def test_17():
    var_58 = calc_.gpa(scores=(66,))
    assert var_58 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_59 = calc_.letter_grade(score=var_58)
    assert var_59 == "F"


def test_18():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-1254.88, has_violation=[])


def test_19():
    var_63 = calc_.scholarship(gpa_val=True, credits=1569, has_violation=())
    assert var_63 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_63, lab=var_63, quiz1=var_63, quiz2=var_63, exam=2654.5
        )


def test_20():
    var_63 = calc_.scholarship(gpa_val=True, credits=1569, has_violation=())
    assert var_63 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_63, lab=False, quiz1=136, quiz2=-3364.79, exam=-1531)


def test_21():
    var_63 = calc_.scholarship(gpa_val=True, credits=1569, has_violation=())
    assert var_63 == 0
    var_82 = hash
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_63, lab=var_63, quiz1=var_63, quiz2=-6264.57, exam=var_82
        )


def test_22():
    var_63 = calc_.scholarship(gpa_val=True, credits=1569, has_violation=())
    assert var_63 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_63, lab=var_63, quiz1=-266.46, quiz2=None, exam=0)


def test_23():
    var_63 = calc_.scholarship(gpa_val=2, credits=3.4, has_violation={})
    assert var_63 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=2, lab=var_63, quiz1=True, quiz2=var_63, exam=-1065.37)


def test_24():
    var_63 = calc_.scholarship(gpa_val=3, credits=True, has_violation=100)
    assert var_63 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_63, lab=var_63, quiz1=var_63, quiz2=1507, exam=object)


def test_25():
    var_63 = calc_.scholarship(gpa_val=3.0, credits=100, has_violation={})
    assert var_63 == 50


def test_26():
    var_63 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=None)
    assert var_63 == 50
