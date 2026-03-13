import pytest
from flashcard import Flashcard
from flashcard import Dictionary

def test_flashcard_creation():
    card = Flashcard("dog", "собака")
    assert card.word == "dog"
    assert card.translation == "собака"

def test_dictionary_initial_count():
    d = Dictionary()
    assert d.count() == 0

def test_add_card_increases_count():
    d = Dictionary()
    card = Flashcard("cat", "кот")
    d.add_card(card)
    assert d.count() == 1

def test_translate_found():
    d = Dictionary()
    d.add_card(Flashcard("dog", "собака"))
    assert d.translate("dog") == "собака"

def test_translate_not_found():
    d = Dictionary()
    d.add_card(Flashcard("dog", "собака"))
    assert d.translate("bad") is None

def test_get_random_card_from_empty_dict():
    d = Dictionary()
    assert d.get_random_card() is None