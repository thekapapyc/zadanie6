def three():
    data = input('Введите дату в формате дд.мм.гггг: ')

    data = data.split('.')
    if int(data[0])*int(data[1]) == int(data[2][2:4]):
        print('Ваша  дата рождения  особенная! ')
    else:
        print('У вас обычная дата рождения ')
three()