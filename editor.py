def editor_menu(car_list):
    """
    Предоставляет меню для редактирования базы данных автомобилей.

    Параметры:
    car_list - список словарей с данными об автомобилях.

    Возвращает:
    None - функция изменяет переданный список напрямую.
    """
    while True:
        print('\n1. Удалить определенный автомобиль из списка.')
        print('2. Добавить новый автомобиль в список.')
        print('3. Отредактировать определенный параметр у автомобиля из '
              'списка.')
        print('4. Вернуться в главное меню.')
        try:
            edit_button = int(input('\nНажмите цифру, соответствующую ващему '
                                    'выбору:'))
        except ValueError:
            print('\nОшибка: нужно ввести число!')
            continue
        if edit_button < 1 or edit_button > 4:
            print('\nОшибка: внимательно перечитайте описание и попробуйте '
                  'ещё раз!')
            continue
        if edit_button == 1:
            if not car_list:
                print('База данных автомобилей пуста! Нечего удалять.')
                continue

            print('\nСокращенная база автомобилей:')
            for i, j in enumerate(car_list, start=1):
                print(f'\nМашина №{i}:')
                print(f'Марка машины: {j["марка"]}')
                print(f'Модель: {j["модель"]}')

            while True:
                try:
                    del_button = int(input('\nВведите номер автомобиля, '
                                           'который вы хотите удалить('
                                           '0 - если хотите вернуться на шаг '
                                           'назад):'))

                    if del_button > len(car_list) or del_button < 0:
                        print('Ошибка: автомобиля с таким номером не '
                              'существует!')
                        continue

                    if del_button == 0:
                        print('Возвращаемся на шаг назад...')
                        break

                    del car_list[del_button - 1]
                    print('Файл успешно удалён')
                    break

                except ValueError:
                    print('Введите число!')

        if edit_button == 2:
            while True:
                try:
                    car_brand = input('\nВведите марку машины("в/В" - чтобы '
                                      'вернуться на шаг назад):')
                    if car_brand in 'вВ':
                        print('Возвращаемся на шаг назад...')
                        break
                    car_model = input('\nВведите модель машины:')
                    year_manufacture = int(input('\nВведите год выпуска '
                                                 'машины:'))
                    body_type = input('\nВведите тип кузова машины:')
                    car_mileage = int(input('\nВведите пробег автомобиля('
                                            'в километрах):'))
                    car_price = int(input('\nВведите цену автомобиля('
                                          'в рублях):'))

                    new_car = {
                        'марка': car_brand,
                        'модель': car_model,
                        'год': year_manufacture,
                        'кузов': body_type,
                        'пробег': car_mileage,
                        'цена': car_price
                    }

                    car_list.append(new_car)
                    print('\nМашина успешно добавлена в автотеку.')
                    
                    while True:
                        print('\nХотите добавить еще одну машину?')
                        print('1. Да.')
                        print('2. Нет.')
                        try:
                            more_car = int(input('Выберите действие:'))
                            if more_car == 1:
                                break
                            elif more_car == 2:
                                return
                            else:
                                print('Ошибка: введите 1 или 2!')
                        except ValueError:
                            print('Ошибка: нужно ввести число!')

                except ValueError:
                    print('\nОшибка: нужно ввести только числа! Попробуйте '
                          'еще раз.')
                    continue

        if edit_button == 3:
            print('База данных автомобилей:')
            for i, j in enumerate(car_list, start=1):
                print(f'\nМашина №{i}:')
                print(f'Марка машины: {j["марка"]}')
                print(f'Модель: {j["модель"]}')
                print(f'Год выпуска: {j["год"]}')
                print(f'Тип кузова: {j["кузов"]}')
                print(f'Пробег автомобиля: {j["пробег"]}')
                print(f'Цена: {j["цена"]}')

            while True:
                try:
                    redact_button = int(input('\nВведите номер машины, '
                                              'содержание которой вы хотите '
                                              'отредактировать(0 - чтобы '
                                              'вернуться в меню редактора):'))
                    if redact_button > len(car_list) or redact_button < 0:
                        print('\nОшибка: автомобиля с таким номером не '
                              'существует!')
                        continue
                    if redact_button == 0:
                        print('\nВозвращаемся в меню редактора...')
                        break

                    while True:
                        button_two = input('\nВведите название параметра, '
                                           'который вы хотите отредактировать'
                                           '("в" - чтобы вернуться к выбору '
                                           'машины):').lower()
                        if button_two == 'в':
                            print('\nВозвращаемся к выбору машины...')
                            break

                        elif button_two in car_list[redact_button - 1]:
                            try:
                                if isinstance(car_list[redact_button - 1]
                                              [button_two], str):
                                    button_str = input('\nВведите значение '
                                                       'параметра:')
                                    car_list[redact_button - 1][button_two] = \
                                        button_str
                                    print('\nПараметр отредактирован.')
                                elif isinstance(car_list[redact_button - 1]
                                                [button_two], int):
                                    button_int = int(input('Введите значение '
                                                           'параметра:'))
                                    car_list[redact_button - 1][button_two] = \
                                        button_int
                                    print('\nПараметр отредактирован.')
                            except ValueError:
                                print('\nОшибка: для числовых параметров '
                                      'введите число!')
                        else:
                            print('\nЭтот параметр не предусмотрен нашей '
                                  'программой.')
                            continue

                except ValueError:
                    print('\nОшибка: нужно ввести число!')

        if edit_button == 4:
            print('\nВы вернулись в главное меню.')
            return

