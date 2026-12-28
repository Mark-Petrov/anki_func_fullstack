import random
import sys
import time
from typing import Dict, Tuple

STOP_WORD = "СТОП"


def is_stop_word(text: str) -> bool:
    """Проверить, что введена команда завершения СТОП."""
    return text.strip().upper() == STOP_WORD


def load_words(filename: str = "words.txt") -> Dict[str, str]:
    """Загрузить пары «слово, перевод» из текстового файла.

    Строки без запятой и строки с лишними запятыми пропускаются.
    Если файл не найден, программа завершается с кодом 1.
    """
    words: Dict[str, str] = {}
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for raw_line in file:
                line = raw_line.strip()
                parts = line.split(",")
                if len(parts) != 2:
                    continue
                word = parts[0].strip()
                translation = parts[1].strip()
                words[word] = translation
    except FileNotFoundError:
        print(f"Ошибка: файл {filename} не найден.")
        sys.exit(1)
    return words


def print_statistics(score: int, total_time: float) -> None:
    """Вывести итоговый счёт, общее и среднее время игры."""
    if score > 0:
        average_time = round(total_time / score, 2)
        average_text = f"{average_time:.2f} сек."
    else:
        average_text = "—"
    print(f"Ваш итоговый счет: {score}")
    print(
        f"Время игры: {total_time:.2f} секунд "
        f"(среднее время: {average_text})"
    )


def ask_and_check(word: str, correct: str) -> Tuple[bool, bool, float]:
    """Спросить перевод слова и вернуть флаг выхода, верность и время."""
    print(f"Ваше слово: {word}")
    start_time = time.time()
    answer = input("Ваш перевод: ")
    end_time = time.time()
    if is_stop_word(answer):
        return True, False, 0.0
    answer_time = end_time - start_time
    is_correct = answer.strip().lower() == correct.strip().lower()
    return False, is_correct, answer_time


def start_game(words: Dict[str, str]) -> None:
    """Запустить тренировку перевода случайных слов из словаря."""
    if not words:
        print("Словарь пуст. Добавьте слова, чтобы начать игру.")
        return
    print("Чтобы закончить, введите СТОП")
    score = 0
    total_time = 0.0
    word_list = list(words.keys())
    while True:
        word = random.choice(word_list)
        is_stop, is_correct, answer_time = ask_and_check(word, words[word])
        if is_stop:
            break
        total_time += answer_time
        if is_correct:
            score += 1
            print(f"Верно! Время на ответ: {answer_time:.2f} секунд")
        else:
            print(
                "Неправильно, правильный ответ: "
                f"{words[word]} "
                f"(Время на ответ: {answer_time:.2f} секунд)"
            )
    print("Спасибо за игру!")
    print_statistics(score, total_time)


def train_until_mistake(words: Dict[str, str]) -> None:
    """Запустить режим игры до первой ошибки или команды СТОП."""
    print(
        "Режим: Игра до первой ошибки! "
        "Чтобы выйти вручную, введите СТОП"
    )
    if not words:
        print("Словарь пуст. Добавьте слова, чтобы начать игру.")
        print_statistics(0, 0.0)
        return
    score = 0
    total_time = 0.0
    word_list = list(words.keys())
    while True:
        word = random.choice(word_list)
        is_stop, is_correct, answer_time = ask_and_check(word, words[word])
        if is_stop:
            print("Выход из режима по запросу пользователя.")
            break
        total_time += answer_time
        if is_correct:
            score += 1
            print(
                f"Верно! Всего очков: {score} "
                f"(ответ за {answer_time:.2f} секунд)"
            )
        else:
            print(
                "Ошибка! Неверно. Правильный ответ: "
                f"{words[word]}"
            )
            break
    print_statistics(score, total_time)


def add_words(words: Dict[str, str]) -> None:
    """Добавить новые пары «слово — перевод» в словарь."""
    print("Чтобы закончить, введите СТОП")
    while True:
        word = input("Введите слово: ")
        if is_stop_word(word):
            break
        translation = input("Введите перевод: ")
        if is_stop_word(translation):
            break
        words[word.strip()] = translation.strip()


def show_all_words(words: Dict[str, str]) -> None:
    """Вывести все пары словаря одной строкой."""
    pairs = [f"{word} - {translation}" for word, translation in words.items()]
    print("; ".join(pairs))


def save_words(
    words: Dict[str, str],
    filename: str = "words.txt",
) -> None:
    """Сохранить словарь в текстовый файл в формате «слово, перевод»."""
    with open(filename, "w", encoding="utf-8") as file:
        for word, translation in words.items():
            file.write(f"{word}, {translation}\n")
    print(f"Было сохранено {len(words)} слов в файл {filename}")


def main() -> None:
    """Загрузить словарь и запустить главное меню программы."""
    words = load_words()
    print(f"Было загружено {len(words)} слов из файла words.txt")
    while True:
        menu = """Меню:
        1. Начать игру
        2. Добавить слова
        3. Тренировка до первой ошибки
        4. Вывод всех слов
        5. Выход
        """
        print(menu)
        menu_choice = input("Пункт меню: ").strip()
        if menu_choice == "1":
            start_game(words)
        elif menu_choice == "2":
            add_words(words)
        elif menu_choice == "3":
            train_until_mistake(words)
        elif menu_choice == "4":
            show_all_words(words)
        elif menu_choice == "5":
            save_words(words)
            sys.exit()
        else:
            print("Неизвестный пункт меню")


if __name__ == "__main__":
    main()
