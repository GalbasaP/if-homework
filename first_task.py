sida_a = input('')
side_b = input('')
side_c = input('')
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
            print('Равны')
        elif sida_a == side_b and side_c != side_b:
            print('Равнобедренный')
        else:
            print('Разносторонний')
else:
    print('Something went wrong')