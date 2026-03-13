import pytest
from flashcard import Flashcard
from flashcard import Dictionary
import tempfile
import os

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

def test_get_random_card_returns_card():
    d = Dictionary()
    card1 = Flashcard("dog", "собака")
    card2 = Flashcard("cat", "кот")
    d.add_card(card1)
    d.add_card(card2)
    random_card = d.get_random_card()
    assert random_card in (card1, card2)

def test_save_to_file_creates_file():
    d = Dictionary()
    d.add_card(Flashcard("dog", "собака"))
    with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as tmp:
        tmp.close()
        d.save_to_file(tmp.name)
        assert os.path.exists(tmp.name)
        with open(tmp.name, 'r', encoding='utf-8') as f:
            content = f.read().strip()
        os.unlink(tmp.name)
    assert content == "dog,собака"

def test_load_from_file_empty_file():
    d = Dictionary()
    with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as tmp:
        tmp.write("")
        tmp.close()
        d.load_from_file(tmp.name)
        os.unlink(tmp.name)
    assert d.count() == 0

def test_load_from_file_with_data():
    d = Dictionary()
    with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as tmp:
        tmp.write("dog,собака\ncat,кот\n")
        tmp.close()
        d.load_from_file(tmp.name)
        os.unlink(tmp.name)
    assert d.count() == 2
    assert d.translate("dog") == "собака"
    assert d.translate("cat") == "кот"

def test_save_and_load_cycle():
    d1 = Dictionary()
    d1.add_card(Flashcard("dog", "собака"))
    d1.add_card(Flashcard("cat", "кот"))
    with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as tmp:
        tmp.close()
        d1.save_to_file(tmp.name)
        d2 = Dictionary()
        d2.load_from_file(tmp.name)
        os.unlink(tmp.name)
    assert d2.count() == 2
    assert d2.translate("dog") == "собака"
    assert d2.translate("cat") == "кот"

def test_find_by_english():
    d = Dictionary()
    d.add_card(Flashcard("dog", "собака"))
    result = d.find("dog")
    assert result == ("dog", "собака")

def test_find_by_russian():
    d = Dictionary()
    d.add_card(Flashcard("dog", "собака"))
    result = d.find("собака")
    assert result == ("dog", "собака")

def test_find_case_insensitive():
    d = Dictionary()
    d.add_card(Flashcard("Dog", "Собака"))
    result = d.find("dog")
    assert result == ("Dog", "Собака")
    result = d.find("собака")
    assert result == ("Dog", "Собака")

def test_find_not_found():
    d = Dictionary()
    d.add_card(Flashcard("dog", "собака"))
    assert d.find("cat") is None