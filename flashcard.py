import random
import os 

"""
Приложение для запоминания иностранных слов с помощью карточек.
Хранит карточки в файле cards.txt, позволяет добавлять, искать,
тренироваться (случайный вопрос со случайной стороны).
Запуск без аргументов – консольный интерфейс.
"""

class Flashcard:
    """Представляет одну карточку: слово и его перевод."""
    def __init__(self, word: str, translation: str):
        self.word = word
        self.translation = translation

class Dictionary:
    """Хранилище карточек с возможностью добавления, перевода,
       случайного выбора и работы с файлом."""
    def __init__(self):
        self.cards = []

    def count(self):
        return len(self.cards)
    
    def add_card(self, card):
        self.cards.append(card)

    def translate(self, word):
        """Поиск перевода по английскому слову (прямой перевод)."""
        for card in self.cards:
            if card.word == word:
                return card.translation
        return None   # пока заглушка
    
    def get_random_card(self):
        if not self.cards:
            return None
        return random.choice(self.cards)
    
    def save_to_file(self, filename):
        """
        Сохраняет все карточки в текстовый файл.
        Формат: слово,перевод (каждая карточка на новой строке).
        """
        with open(filename, 'w', encoding='utf-8') as f:
            for card in self.cards:
                f.write(f"{card.word},{card.translation}\n")

    def load_from_file(self, filename):
        """
        Загружает карточки из файла (если файл существует).
        Если файла нет, словарь остаётся пустым.
        """
        self.cards = []
        if not os.path.exists(filename):
            return
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',', 1)
                if len(parts) == 2:
                    word, translation = parts
                    self.cards.append(Flashcard(word.strip(), translation.strip()))
    
    def find(self, text):
        """
        Двунаправленный поиск. Возвращает кортеж (английское, русское),
        если найдена карточка, где английское или русское совпадает с text
        (регистронезависимо). Если не найдено – None.
        """
        text_lower = text.lower()
        for card in self.cards:
            if card.word.lower() == text_lower or card.translation.lower() == text_lower:
                return (card.word, card.translation)
        return None
    
DATA_FILE = "cards.txt"

def main():
    dictionary = Dictionary()
    # Автозагрузка при старте
    if os.path.exists(DATA_FILE):
        dictionary.load_from_file(DATA_FILE)
        print(f"Загружено {dictionary.count()} карточек из {DATA_FILE}")
    else:
        print("Файл с карточками не найден, начато пустое хранилище.")

    print("=== Карточки слов (тренировка английского) ===")
    print("Команды: add, ask, count, train, exit")

    while True:
        cmd = input("\n> ").strip().lower()

        if cmd == "exit":
            dictionary.save_to_file(DATA_FILE)
            print(f"Сохранено {dictionary.count()} карточек в {DATA_FILE}")
            print("До свидания!")
            break

        elif cmd == "add":
            word = input("Слово (англ.): ").strip()
            translation = input("Перевод (рус.): ").strip()
            if word and translation:
                dictionary.add_card(Flashcard(word, translation))
                print(f"Карточка '{word} -> {translation}' добавлена.")
            else:
                print("Слово и перевод не могут быть пустыми.")

        elif cmd == "count":
            print(f"Всего карточек: {dictionary.count()}")

        elif cmd == "ask":
            text = input("Введите слово или перевод: ").strip()
            result = dictionary.find(text)
            if result is None:
                print(f"Слово '{text}' не найдено в словаре.")
            else:
                eng, rus = result
                if text.lower() == eng.lower():
                    print(f"Перевод: {rus}")
                else:
                    print(f"Английское слово: {eng}")

        elif cmd == "train":
            if dictionary.count() == 0:
                print("Словарь пуст. Сначала добавьте карточки.")
                continue

            card = dictionary.get_random_card()
            ask_english = random.choice([True, False])
            if ask_english:
                print(f"Как переводится слово '{card.word}'?")
                user_answer = input("Ваш перевод: ").strip()
                correct = card.translation
            else:
                print(f"Как будет по-английски '{card.translation}'?")
                user_answer = input("Ваш перевод: ").strip()
                correct = card.word

            if user_answer.lower() == correct.lower():
                print("✅ Правильно!")
            else:
                print(f"❌ Неправильно. Правильный ответ: {correct}")

        else:
            print("Неизвестная команда. Доступные: add, ask, count, train, exit")


if __name__ == "__main__":
    main()