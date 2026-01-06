import random
import time

print("ИГРА УГАДАЙ ЧИСЛО!!!")

print('Компьютер загадал число от 1 до 50...')
time.sleep(0.5)
print('У тебя есть 5 попыток чтобы угадать')
time.sleep(0.5)

secret = random.randint(1, 50)

attemtps = 0
max_attempts = 5


while True:
    guess = int(input('Угадай число: '))
    attemtps += 1
    left = max_attempts - attemtps


    if guess == secret:
        print(f'Молдец ты угадал число {secret}, за {attemtps} попыток')
        break

    elif guess > secret:
        print(f"Число слишком большое, попробуйте по меньше, Осталось {left} попыток")
    
    else:
        print(f'Число слишком маленькое, попробуйте по больше! Осталось {left} попыток')
    
    time.sleep(0.5)

    if attemtps == max_attempts:
        print(f'У тебя закончились попытки, загаданное число было {secret}')

        break

time.sleep(1)

print('Спасибо за Игру было интересно')
    



