import pytest
from flashcard import Flashcard

def test_flashcard_creation():
    card = Flashcard("dog", "собака")
    assert card.word == "dog"
    assert card.translation == "собака"