def is_ukrainian(word):
    uk_letters = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
    uk_letters += uk_letters.upper()  # додати великі
    return word[0] in uk_letters


def bubble_sort(words):
    n = len(words)
    for i in range(n - 1):
        for j in range(n - i - 1):
            w1, w2 = words[j], words[j + 1]

            if is_ukrainian(w1) and not is_ukrainian(w2):
                continue
            if not is_ukrainian(w1) and is_ukrainian(w2):
                words[j], words[j + 1] = words[j + 1], words[j]
                continue

            if w1.lower() > w2.lower():
                words[j], words[j + 1] = words[j + 1], words[j]

    return words

words = [
    "English",
    "інформація",
    "android",
    "Windows",
    "Добрий день",
    "матриця",
    "актова зала",
    "біоресурси",
    "єдиний",
    "Історія",
    "їжак",
    "Європа"
]

print("Заданий список:")
print(words)

sorted_words = bubble_sort(words)

print("\nВідсортований список:")
print(sorted_words)
