import random

#список слів
words = [
    "борщ",
    "вареники",
    "галушки",
    "сирники",
    "пампухи",
    "узвар",
    "ковбаса",
    "сало",
    "мед",
    "огірки"
]

#випадковий вибір слова
word = random.choice(words)
guessed_letters = []
attempts = 6 #кількість спроб

print("Вітаю у грі 'Шибениця'!")
print("Тема гри - ЇЖА")
print("Відгадай по буквах. В тебе 6 спроб.\n")

#основні цикли гри
while attempts > 0:
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print(display_word.strip())

    if "_" not in display_word:
        print("\n Вітаю! Ти відгадав слов:", word)
        break

    guess = input("Введи літеру: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Введи лише одну літеру українського алфавіту!")
        continue

    if guess not in word:
        attempts -= 1
        print(f"Немає такої літери. Залишилось спроб: {attempts}")
    else:
        print("Є така літера.")

if attempts == 0:
    print("\n Ти програв! Загадане слово було:", word)