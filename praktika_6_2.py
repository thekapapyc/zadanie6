def two():
    try :
        a = int(input('Введите число: '))

        b = 100 / a
    except ZeroDivisionError:
        print('Введен ноль!')
    except ValueError:
        print('Введено не число!')
    else :
        print('Результат деления 100 на введенное число:' , b )
two()