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