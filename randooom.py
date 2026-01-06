import random
import time

characters = ["naruto", "eren", "luffy", "tanjiro", "goku", 'gon', 'itachi', 
              'minato', 'hiruzen', 'killua', 'asta', 'nano', 'yami']

while True:
    secret = random.choice(characters)
    attempts = 5

    print("\nИГРА: УГАДАЙ ПЕРСОНАЖА!")
    print("У тебя есть 5 попыток.")
    time.sleep(0.5)

    while attempts > 0:
        guess = input("\nВведи имя персонажа: ").lower()

        if guess == secret:
            print(f" Правильно! Это {secret.title()}!")
            break
        else:
            attempts -= 1
            print(f"Неправильно! Осталось попыток: {attempts}")

            hint = ""
            for letter in guess:
                if letter in secret:
                    hint += letter
            if hint:
                print(f"Подсказка — есть такие буквы: {hint}")
            else:
                print("Подсказка — ни одной буквы не совпало!")

        if attempts == 0:
            print(f"\n Ты проиграл! Правильный ответ: {secret.title()}")

    again = input("\nХочешь играть ещё раз? (да/нет): ").lower()
    if again != "да":
        print("Спасибо за игру! До встречи!")
        break
