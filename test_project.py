from project import every_other_line, remove_numbered_headings, remove_duplicate_capital_letters, keep_short_lines
import pytest
import builtins

@pytest.mark.parametrize("text, expected", [
    ("this line should be here!\nThis line shouldn't be here!\nThis line should definitely be here!\nThis line should definitely not be here!",
     "this line should be here!\nThis line should definitely be here!"),
    ("first line\nsecond line\n", "first line\n"),
    ("There's\nAn odd number\nof lines here!", "There's\nof lines here!")
])
def test_every_other_line(text: str, expected: str):
    assert every_other_line(text) == expected

@pytest.mark.parametrize("text, expected", [
    ("AAbra cadabra!", "Abra cadabra!"),
    ("AA medium of exchange\nAA store of value\nAA measure of value", "A medium of exchange\nA store of value\nA measure of value"),
    ("TTThree CCConsecutive capital letters!", "TThree CConsecutive capital letters!")
])
def test_remove_duplicate_capital_letters(text, expected):
    assert remove_duplicate_capital_letters(text) == expected

@pytest.mark.parametrize("text, expected", [
    ("1. remove this numbered heading", "remove this numbered heading"),
    ("1. Now we're trying\n2. two lines!", "Now we're trying\ntwo lines!"),
    ("1. Now we're trying\n2. multiple\n3.lines!", "Now we're trying\nmultiple\nlines!")
])
def test_remove_numbered_headings(text, expected):
    assert remove_numbered_headings(text) == expected

@pytest.mark.parametrize("text, expected, n", [
    ("1. Introduction"
    "\nThis section explains the basic concepts you need to understand before moving forward. It covers the foundational ideas and sets up the rest of the material."
    "\n2. Core Principles\nThere are several key principles that guide the entire process. Each one builds on the previous, so it helps to read them in order and take notes as you go."
    "\nThis paragraph goes into greater detail about the methodology, walking through each step carefully so that readers can follow along without getting lost in the technical jargon."
    "\n3. Summary\nIn short, the ideas presented here form a cohesive framework that you can apply to many different situations."
    "\nWhen applying these concepts in practice, it is often useful to start with a small example and gradually scale up as your confidence and understanding grow over time."
    "\nMany practitioners find that revisiting earlier sections after completing the material helps solidify the connections between ideas and reveals nuances they missed the first time.",
    "1. Introduction\n2. Core Principles\n3. Summary",
    "3")
])
def test_keep_short_lines(monkeypatch, text, expected, n):
    with monkeypatch.context() as m:
        m.setattr(target=builtins, name="input", value=lambda x: n)
        assert keep_short_lines(text) == expected
