print('Список задач которые я решил')
print('На данный момент их уже 7: 1-ая - стерлась, буду решать заново', '\n',
        '7-ая - пока не готова вообще, не могу понять логику начала', '\n', '9-ая - нашел косяк пока собирал все в виде меню, буду доделывать', sep = '')
task_lists = input('Выбирайте из списка которую хотите проверить (1 - 10, кроме 7): ')
if task_lists.isdigit() and task_lists == '1':
    print('В процессе')
elif task_lists.isdigit() and task_lists == '2':
    sida_a = input('Введи первую сторону твоего будущего треугольника: ')
    side_b = input('Введи вторую сторону твоего будущего треугольника: ')
    side_c = input('Введи третью сторону твоего будущего треугольника: ')
    if sida_a.isdigit() and side_b.isdigit() and side_c.isdigit():
        side_b = int(side_b)
        side_c = int(side_c)
        sida_a = int(sida_a)
        if sida_a + side_b <= side_c or sida_a + side_c <= side_b or side_c + side_b <= sida_a:
            print('Такая фигура в виде треугольника невозможна')
        elif sida_a <= 0 or side_c <= 0 or side_b <= 0:
            print('Такая фигура в виде треугольника невозможна')
        else:
            if sida_a == side_b and side_c == side_b:
                print('По этим длинам сторон у тебя получится равносторониий треугольник')
            elif sida_a != side_b and side_c != side_b:
                print('По этим длинам сторон у тебя получится разносторонний треугольник')
            else:
                print('По этим длинам сторон у тебя получится равнобедренный треугольник')
    else:
        print('Что-то пошло не так')
elif task_lists.isdigit() and task_lists == '3':
    user_year = input('Введите год, чтобы мы проверили високосный ли год: ')
    if user_year.isdigit():
        user_year = int(user_year)
        if user_year % 400 == 0:
            print('Високосный год')
        elif user_year % 100 == 0:
            print('Невисокосный год')
        elif user_year % 4 == 0:
            print('Високосный год')
        else:
            print('Невисокосный год')
    else:
        print('Произошла ошибка. Введите год еще раз')
elif task_lists.isdigit() and task_lists == '4':
    print('Определяем сможет ли пройти конь из заданной вами точки в ту что вы захотите')
    x1 = input('Введите координату, где находится ваш конь по оси х: ')
    y1 = input('Введите координату, где находится ваш конь по оси у: ')
    x2 = input('Введите проверочную координату по оси х: ')
    y2 = input('Введите проверочную координату по оси у: ')

    if x2.isdigit() and x1.isdigit() and y2.isdigit() and y1.isdigit():
        y1, x1, x2, y2 = int(y1), int(x1), int(x2), int(y2)
        if not (1 <= y2 <= 8 and 1 <= y1 <= 8 and 1 <= x2 <= 8 and 1 <= x1 <= 8):
            print('Координаты на шахматной доске идут от 0 до 8 включительно. Попробуйте ввести еще раз')
        else:
            end_x = abs(x1 - x2)
            end_y = abs(y1 - y2)
            if end_x == 1 and end_y == 2 or end_x == 2 and end_y == 1:
                print('Может')
            else:
                print('Не может')
    else:
        print('Что-то пошло не так')
elif task_lists.isdigit() and task_lists == '5':
    print('Давай попробуем узнать являются ли клетки на шахматной доске одинакового цвета')
    print('Напомню шахматная доска размером 8х8')
    print('Вводи значения от 1 до 8 включительно')
    x1 = input('Введи локацию первой клетки по оси х: ')
    y1 = input('Введи локацию первой клетки по оси у: ')
    x2 = input('Введи локацию второй клетки по оси х: ')
    y2 = input('Введи локацию второй клетки по оси у: ')

    if x1.isdigit() and y1.isdigit() and x2.isdigit() and y2.isdigit():
        x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
        if 1 <= x1 <= 8 and 1 <= y1 <= 8 and 1 <= x2 <= 8 and 1 <= y2 <= 8:
            if (x1 + y1) % 2 == (x2 + y2) % 2:
                print('Данные клетки одного цвета')
            else:
                print('Клетки разных цветов. Анлак(')
        else:
            print('Неверно выбрана локация клетки. Размер карты 8х8, возможны варианты 1-8')
    else:
        print('Цифры дружище! Попробуй еще раз')
elif task_lists.isdigit() and task_lists == '6':
    print('Давай определим в какой четверти координатной плоскости находится твоя точка')
    x = input('Вводи значение по оси х: ')
    y = input('Вводи значение по оси у: ')
    if (x.isdigit()) or (x.count('-') == 1 and x.split('-')[1].isdigit()) and (
            y.isdigit()) or (y.count('-') == 1 and y.split('-')[1].isdigit()):
        x = int(x)
        y = int(y)
        if x == 0 and y == 0:
            print('Точка в начале координат')
        elif x == 0:
            print('Точка находится на оси Y')
        elif y == 0:
            print('Точка находится на оси X')
        elif x > 0 and y > 0:
            print('Первая четверть плоскости')
        elif x < 0 and y > 0:
            print('Вторая четверть плоскости')
        elif x < 0 and y < 0:
            print('Третья четверть плоскости')
        else:
            print('Четвертая четверть плоскости')
    else:
        print('Программа принимает только положительные или отрицательные цифры')
elif task_lists.isdigit() and task_lists == '7':
    print('Не готова :(((')
elif task_lists.isdigit() and task_lists == '8':
    print('Задача на перевод римских цифр в арабские')
    print('Сорян, я новичок поэтому только от 1 до 39(I - XXXIX)')
    century = input('Введи свое римское число, помни про ограничения: ').strip().upper()
    number = 0
    if century.count('IV') == 1:
        number += 4
        century = century.replace('IV', '')
    if century.count('IX') == 1:
        number += 9
        century = century.replace('IX', '')
    if century.count('V') == 1:
        number += 5
        century = century.replace('V', '')
    if century.count('X') <= 3:
        number = number + (10 * century.count('X'))
        century = century.replace('X', '')
    if century.count('I') <= 3:
        number = number + (1 * century.count('I'))
        century = century.replace('I', '')
    print(number)
elif task_lists.isdigit() and task_lists == '9':
    # cholesterol_level = input('Enter a cholesterol level: ')
    # blood_sugar_level = input('Enter a blood sugar level: ')
    # bmi_level = input('Enter a bmi level: ')
    # blood_pressure_up = input('Enter a blood pressure up: ')
    # blood_pressure_down = input('Enter blood pressure down: ')
    # age_user = input('Enter a age user: ')
    # smoking_status = input('Enter a smoking status: ')
    # amount_illnes = 0
    # if cholesterol_level.isdigit() and bmi_level.isdigit() and blood_pressure_up.isdigit():
    #     cholesterol_level = float(cholesterol_level)
    #     bmi_level = float(bmi_level)
    #     blood_sugar_level = float(blood_sugar_level)
    # # cholesterol = cholesterol_level.split('.')
    # # sugar = blood_sugar_level.split('.')
    # # bmi = bmi_level.split('.')
    # elif (cholesterol_level.count('.') == 1 and (cholesterol[0].isdigit() and cholesterol[1].isdigit())) and (blood_sugar_level.count('.') == 1 and (sugar[0].isdigit() and sugar[1].isdigit())) and (bmi_level.count('.') == 1 and (bmi_level[0].isdigit() and bmi_level[1].isdigit())):
    #
    #     if blood_pressure_up.isdigit() and blood_pressure_down.isdigit() and age_user.isdigit():
    #         cholesterol_level = float(cholesterol_level)
    #         bmi_level = float(bmi_level)
    #         blood_pressure_up = int(blood_pressure_up)
    #         blood_pressure_down = int(blood_pressure_down)
    #         age_user = int(age_user)
    #
    #         blood_sugar_level = float(blood_sugar_level)
    #         if 40 < bmi_level < 16:
    #             print('Your health condition is especially critical')
    #         elif cholesterol_level > 5.2:
    #             amount_illnes += 1
    #         elif blood_sugar_level > 5.5:
    #             amount_illnes += 1
    #         elif 24.9 < blood_sugar_level < 18.5:
    #             amount_illnes += 1
    #         elif 130 < blood_pressure_up < 110:
    #             amount_illnes += 1
    #         elif 85 < blood_pressure_down < 70:
    #             amount_illnes += 1
    #         if amount_illnes >= 4 and smoking_status == 'Y' and age_user > 60:
    #             print('Your health condition is critical')
    #         elif amount_illnes >= 3 or cholesterol_level > 6.5 or blood_sugar_level > 7.0 or bmi_level > 30.0 or (
    #                 blood_pressure_up > 140 and blood_pressure_down > 90):
    #             print('Your health condition is dangerous')
    #         elif (amount_illnes == 1 or amount_illnes == 2) or age_user > 45:
    #             print('Your health condition is normal')
    #         else:
    #             print('Your health condition is great!')
    print('Почти готова')
elif task_lists.isdigit() and task_lists == '10':
    print("Калькулятор быстрого умножения (Есть и обычное :D)")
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

        elif multipier == '15' and 10 <= int(number_user) <= 200:
            print(
                'Берем множимое и делим его на 2, после этого складываем с исходным множимым значением, в конце добавляем 0, если множимое число четное, 5 если нечетное',
                '\n', 'Давай проверим на твоем запросе', sep='')
            if int(number_user) % 2 == 0:
                composition = int(int(number_user) / 2)
                print('Делим на 2, получаем: ', composition)
                composition += int(number_user)
                print('Складываем разделенное и изначальное числа, получаем: ', composition)
                print('Приписываем 0 и получим ответ: ', str(composition) + '0')
            elif int(number_user) % 2 != 0:
                composition = int(number_user) // 2
                print('Делим на 2, получаем: ', composition)
                composition += int(number_user)
                print('Складываем разделенное и изначальное числа, получаем: ', composition)
                print('Приписываем 5 и получим ответ: ', str(composition) + '5')

        elif number_user == '15' and 10 <= int(multipier) <= 200:
            print(
                'Берем множимое и делим его на 2, после этого складываем с исходным множимым значением, в конце добавляем 0, если множимое число четное, 5 если нечетное',
                '\n', 'Давай проверим на твоем запросе')
            if int(multipier) % 2 == 0:
                composition = int(int(multipier) / 2)
                print('Делим на 2, получаем: ', composition)
                composition += int(multipier)
                print('Складываем разделенное и изначальное числа, получаем: ', composition)
                print('Приписываем 0 и получим ответ: ', str(composition) + '0')
            elif int(number_user) % 2 != 0:
                composition = int(number_user) // 2
                print('Делим на 2, получаем: ', composition)
                composition += int(number_user)
                print('Складываем разделенное и изначальное числа, получаем: ', composition)
                print('Приписываем 5 и получим ответ: ', str(composition) + '5')
        elif (int(multipier) == int(number_user)) and (len(multipier) == 2 and len(number_user) == 2):
            composition = (int(multipier[0]) + 1) * int(multipier[0])
            print('Ага, 2 двузначных числа заканчивающихся на 5')
            print('Давай разбираться: умножаем цифру десятков на цифру большую на 1')
            print('Получаем: ',multipier[0], '*', int(multipier[0]) + 1, '=', composition)
            print('Затем приписываем 25')
            print('Вот твой ответ:', str(composition) + '25')

        elif (len(multipier) == 2 and len(number_user) == 2) and (int(multipier[0]) == int(number_user[0])) and (int(multipier[1]) + int(number_user[1]) == 10):
            composition = (int(multipier[0]) + 1) * int(multipier[0])
            print('Ускоренное умножение чисел с одинаковой цифрой десятков и где сумма единиц 10')
            print('В начале умножаем цифру десятков на цифру увеличенную на 1')
            print('В твоем случае это: ', multipier[0], '*', int(multipier[0]) + 1, '=', composition)
            print('К полученному значению приписываем результат умножения единиц в обоих числах')
            print(composition, '←', str(int(multipier[1]) * int(number_user[1])))
            print('Получаем: ', str(composition) + str(int(multipier[1]) * int(number_user[1])))

        elif (multipier == number_user) and (len(multipier) == 3 and len(number_user) == 3) and (
                    multipier[1] == '0' and number_user[1] == '0'):
            print('Здесь подходит способ сокращенного умножения трехзначных чисел на само себя, где десяток равен 0')
            print('Все проходит в 3 этапа:', "\n", 'Первый: перемножаем цифры сотен', "\n",
                      'Второй: произведение цифры сотен с цифрой единиц умноженных на 2', "\n",
                      'Третий: произведение единиц', "\n", 'Готово: соединяем')
            print('Разберем твои значения')
            result_one = int(multipier[0]) * int(number_user[0])
            result_two = int(multipier[0]) * int(number_user[2]) * 2
            result_three = int(multipier[2]) * int(number_user[2])
            print('Первое:', multipier[0], '*', number_user[0], '=', result_one)
            print('Второе:', multipier[0], '*', number_user[2], ' * 2', '=', result_two)
            if len(str(result_two)) == 3:
                print('Если получилось трехзначный результат, отберем эту единицу из второго этапа и прибавим к первому')
                result_one += 1
                result_two -= 100
            print('Третье:', multipier[2], '*', number_user[2], '=', result_three)
            print('Соединяем и получаем: ', str(result_one) + str(result_two) + str(result_three))
        else:
            print('Тут скукота, держи:', int(multipier) * int(number_user))
    else:
        print('Хэлоу дюд, это не число, не балуйся')
else:
    print('Ну пока хватит, больше нет либо введите число')