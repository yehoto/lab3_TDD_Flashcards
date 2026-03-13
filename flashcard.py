import random
import os 

class Flashcard:
    def __init__(self, word: str, translation: str):
        self.word = word
        self.translation = translation

class Dictionary:
    def __init__(self):
        self.cards = []

    def count(self):
        return len(self.cards)
    
    def add_card(self, card):
        self.cards.append(card)

    def translate(self, word):
        for card in self.cards:
            if card.word == word:
                return card.translation
        return None   # пока заглушка
    
    def get_random_card(self):
        if not self.cards:
            return None
        return random.choice(self.cards)
    
    def save_to_file(self, filename):
        with open(filename, 'w', encoding='utf-8') as f:
            for card in self.cards:
                f.write(f"{card.word},{card.translation}\n")