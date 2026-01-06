# int=23 # Обычный сандар
# float=23.50 # Болчок сандар
# complex=123456j # бул Комплекс
#bool = True/False #Логическое значение 
#str 




name = "Askat"
age = 18
city = 'Bishkek'

print(f'Привет Меня зовут {name}, mne {age} лет я живу в городе {city}' )


# san1 = 10
# san2 = 7

# result = san1 + san2

# print(san1 / san2)
# print(result)

# day1 = 3000
# day2 = 5000
# day3 = 7000
# day4 = 9000
# day5 = 11000
# day6 = 13000




# san = 12345
# bolchok = 123456.2345
# soz = "Askat 18"

# logic = True


# print(type(logic)) # чтобы узнать тип данных



# fruit = "яблоко красная"


# print(fruit.upper()) # сделать буквы на верхнем регистре 
# print(fruit.lower()) # сделать буквы в нижнем регистре
# print(fruit.title()) # сделать первую букву заглавным 
# print(fruit.replace("о", 'а')) # Поменять какую то символ 


# txt = "Python"

# print(txt[::-1])

# text = "Python — эң мыкты программалоо тили"

# print(text[0])

# print(text[-1])
# print(text[::-1])
# print(text[12:17])

# print(len(text))


# sentence = "Python үйрөнүү — бул кызыктуу!"

# print(sentence[0:6])
# print(sentence[1:-2])

# x = {"apple", "banana", "cherry"}
# y = {"google", "microsoft", "apple"}

# z = x.union(y)

# print(z)    

# frozenset

print('Вы попали в мир драконов какую кнопку выберите (красную/синюю)')
button = input('Выберите кнопку(красный/синий):')

if button == 'красный':
    print('ты выбрал силу невидимось')
    choice = input('хотите продолжить?(да/нет)')
    if choice == 'да':
        print("Игра продолжается")
        print('По дороге ты встретил маленького дракона')
        kill = input('будешь убивить? (убью/нет)')
        if kill == 'убью':
            print('К тебе прилетел его мама и ты умер')
        elif kill == 'нет':
            print('Дракон стал тебе другом он теперь будет тебе помагать')
        else:
            print('вы не правильно написали')
    elif choice == 'нет':
        print('ты вышел из игры')

elif button == 'синий':
    print("у тебя сила супер сила")
          
