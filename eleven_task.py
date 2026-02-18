print("Калькулятор быстрого умножения (Есть и обычное :D")
number_user = input('Введи множимое: ')
multipier = input('Теперь множитель: ')
composition = 0

if number_user.isdigit() and multipier.isdigit():
    if multipier == '11' and len(number_user) == 2:
        print('Учись: берем ', number_user[0], 'и', number_user[1], 'и складываем их')
        composition = int(number_user[0]) + int(number_user[1])
        print('И вставляем полученный результат между первой и второй цифрами множимого. Если результат больше 10,'
              'то единица идет к первой цифре')
        if composition < 10:
            print('Получаем:', number_user[0] + str(composition) + number_user[1])
        else:
            print('Получаем: ', str(int(number_user[0]) + 1) + str(composition)[1] + number_user[1])
    elif number_user == '11' and len(multipier) == 2:
        print('Учись: берем ', multipier[0], 'и', multipier[1], 'и складываем их')
        composition = int(multipier[0]) + int(multipier[1])
        print('И вставляем полученный результат между первой и второй цифрами множимого. Если результат больше 10,'
              'то единица идет к первой цифре')
        if composition < 10:
            print('Получаем:', multipier[0] + str(composition) + multipier[1])
        else:
            print('Получаем: ', str(int(multipier[0]) + 1) + str(composition)[1] + multipier[1])
    if multipier == '11' and len(multipier) == 2:
else:
    print('Хэлоу дюд, это не число, не балуйся')