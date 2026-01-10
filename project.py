from cars import list_cars
from editor import editor_menu
from sorting1 import year_price
from sorting2 import body_year_price
from sorting3 import price_mileage


def save_to_txt(sorted_cars, filename, report_description=""):
    """
    Сохраняет отсортированный список автомобилей в текстовый файл.

    Параметры:
    sorted_cars - отсортированный список словарей с данными об автомобилях.
    filename - имя файла для сохранения.
    report_description - необязательное описание отчета, добавляется в
    начало файла.

    Возвращает:
    bool - True если файл успешно сохранен, False при ошибке.
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            if report_description:
                file.write(f'{report_description}\n\n')
            for i, car in enumerate(sorted_cars, start=1):
                file.write(f'Машина №{i}:\n')
                file.write(f'Марка машины: {car["марка"]}\n')
                file.write(f'Модель: {car["модель"]}\n')
                file.write(f'Год выпуска: {car["год"]}\n')
                file.write(f'Тип кузова: {car["кузов"]}\n')
                file.write(f'Пробег автомобиля: {car["пробег"]}\n')
                file.write(f'Цена: {car["цена"]}\n\n')
        print(f'Отчет успешно сохранен в файл "{filename}"')
        return True
    except Exception as e:
        print(f'Ошибка при сохранении файла: {e}')
        return False


while True:
    try:
        print('\nЗдравствуйте, это программа "Автодилер". Мы поможем вам '
              'отсортировать автомобили.')
        print('1. Создать отчеты.')
        print('2. Режим редактора автотеки.')
        print('3. Просмотреть автотеку.')
        print('4. Выход из программы')
        main_button = int(input('\nВыберите действие:'))
        if main_button < 1 or main_button > 4:
            print('\nОшибка: введите числа от 1 до 4!')
            continue

        if main_button == 1:
            while True:
                print('\n1. Отчёт, сортирующий автомобили по году '
                      'выпуска + цене.')
                print('2. Отчёт, сортирующий автомобили, выбранной вами '
                      'марки, по типу кузова + году выпуска + цене.')
                print('3. Отчёт, сортирующий автомобили, в указанном вами '
                      'диапазоне, по цене + пробегу.')
                print('4. Вернуться в главное меню')
                try:
                    sort_button = int(input('\nВыберите действие:'))
                except ValueError:
                    print('\nОшибка: нужно ввести числа!')
                    continue
                    
                if sort_button < 1 or sort_button > 4:
                    print('\nОшибка: введите числа из указанного диапазона!')
                    continue
                    
                if sort_button == 1:
                    print('\nОтчёт, сортирующий автомобили по году выпуска('
                          'по убыванию) + цене(по возрастанию):')
                    sorted_cars = year_price(list_cars.copy())
                    print('\nОтсортированная автотека выглядит так:')
                    for i, car in enumerate(sorted_cars, start=1):
                        print(f'\nМашина №{i}:')
                        print(f'Марка машины: {car["марка"]}')
                        print(f'Модель: {car["модель"]}')
                        print(f'Год выпуска: {car["год"]}')
                        print(f'Тип кузова: {car["кузов"]}')
                        print(f'Пробег автомобиля: {car["пробег"]}')
                        print(f'Цена: {car["цена"]}')

                    while True:
                        try:
                            print('\nХотите сохранить этот отчет в файл?')
                            print('1. Да.')
                            print('2. Нет.')
                            save_choice = int(input('Выберите действие:'))
                            if save_choice == 1:
                                filename = input('Введите имя файла '
                                                '(например: отчет1.txt): ')
                                if not filename.endswith('.txt'):
                                    filename += '.txt'
                                description = ('Отчёт, сортирующий автомобили '
                                              'по году выпуска(по убыванию) + '
                                              'цене(по возрастанию)')
                                save_to_txt(sorted_cars, filename, description)
                                break
                            elif save_choice == 2:
                                break
                            else:
                                print('Ошибка: введите 1 или 2!')
                        except ValueError:
                            print('Ошибка: нужно ввести число!')
                    continue

                if sort_button == 2:
                    while True:
                        choice_button = input('\nВведите марку, которая вас '
                                              'интересует("в" - чтобы '
                                              'вернуться на шаг назад):')
                        choice_button = choice_button.lower()

                        if choice_button == 'в':
                            print('\nВозвращаемся на шаг назад...')
                            break

                        sorted_cars = body_year_price(list_cars.copy(),
                                                      choice_button)

                        if not sorted_cars:
                            while True:
                                try:
                                    print(f'\nМашин марки "'
                                          f'{choice_button.capitalize()}" '
                                          f'не найдено.')
                                    print('Хотите выбрать другую марку?')
                                    print('1. Да.')
                                    print('2. Нет.')
                                    retry = int(input('Выберите действие:'))
                                    if retry == 1:
                                        break
                                    elif retry == 2:
                                        break
                                    else:
                                        print('Ошибка: введите 1 или 2!')
                                except ValueError:
                                    print('Ошибка: нужно ввести число!')
                            if retry == 2:
                                break
                            continue

                        print(f'\nОтчёт, сортирующий автомобили марки '
                              f'{choice_button.capitalize()} по типу кузова('
                              f'по возрастанию) + году выпуска(по убыванию) + '
                              f'цене(по возрастанию):')
                        print('\nОтсортированная автотека выглядит так:')
                        for i, car in enumerate(sorted_cars, start=1):
                            print(f'\nМашина №{i}:')
                            print(f'Марка машины: {car["марка"]}')
                            print(f'Модель: {car["модель"]}')
                            print(f'Год выпуска: {car["год"]}')
                            print(f'Тип кузова: {car["кузов"]}')
                            print(f'Пробег автомобиля: {car["пробег"]}')
                            print(f'Цена: {car["цена"]}')

                        while True:
                            try:
                                print('\nХотите сохранить этот отчет в файл?')
                                print('1. Да.')
                                print('2. Нет.')
                                save_choice = int(input('Выберите действие:'))
                                if save_choice == 1:
                                    filename = input('Введите имя файла '
                                                    '(например: '
                                                    'отчет_марка.txt): ')
                                    if not filename.endswith('.txt'):
                                        filename += '.txt'
                                    description = (f'Отчёт, сортирующий '
                                                  f'автомобили марки '
                                                  f'{choice_button.capitalize()}'
                                                  f' по типу кузова(по '
                                                  f'возрастанию) + году '
                                                  f'выпуска(по убыванию) + '
                                                  f'цене(по возрастанию)')
                                    save_to_txt(sorted_cars, filename, 
                                               description)
                                    break
                                elif save_choice == 2:
                                    break
                                else:
                                    print('Ошибка: введите 1 или 2!')
                            except ValueError:
                                print('Ошибка: нужно ввести число!')

                        while True:
                            try:
                                print('\nХотите выбрать другую марку для '
                                      'отчета?')
                                print('1. Да.')
                                print('2. Нет.')
                                another = int(input('Выберите действие:'))
                                if another == 1:
                                    break
                                elif another == 2:
                                    break
                                else:
                                    print('Ошибка: введите 1 или 2!')
                            except ValueError:
                                print('Ошибка: нужно ввести число!')
                        if another == 2:
                            break

                if sort_button == 3:
                    while True:
                        try:
                            print('\nВведите диапазон цен для поиска '
                                  'автомобилей.')
                            left_bound = int(input('\nВведите левую границу '
                                                   'диапазона (минимальная '
                                                   'цена):'))
                                
                            while True:
                                try:
                                    right_bound = int(input('Введите правую '
                                                           'границу диапазона '
                                                           '(максимальная '
                                                           'цена):'))
                                    break
                                except ValueError:
                                    print('Ошибка: нужно ввести число! '
                                          'Попробуйте ввести правую границу '
                                          'еще раз.')

                            if left_bound < 0 or right_bound < 0:
                                print('\nОшибка: цена не может быть '
                                      'отрицательной!')
                                continue

                            if left_bound > right_bound:
                                print('\nОшибка: левая граница не может быть '
                                      'больше правой!')
                                continue

                            sorted_cars = price_mileage(list_cars.copy(),
                                                        left_bound,
                                                        right_bound)

                            if not sorted_cars:
                                while True:
                                    try:
                                        print(f'\nВ диапазоне от {left_bound} '
                                              f'до {right_bound} рублей '
                                              f'автомобилей не найдено.')
                                        print('\nХотите ввести другой '
                                              'диапазон?')
                                        print('1. Да.')
                                        print('2. Нет.')
                                        retry = int(input('Выберите '
                                                         'действие:'))
                                        if retry == 1:
                                            break
                                        elif retry == 2:
                                            break
                                        else:
                                            print('Ошибка: введите 1 или 2!')
                                    except ValueError:
                                        print('Ошибка: нужно ввести число!')
                                if retry == 2:
                                    break
                                continue

                            print(f'\nОтчёт, сортирующий автомобили в '
                                  f'диапазоне от {left_bound} до {right_bound}'
                                  f' рублей')
                            print('по цене(по возрастанию) + пробегу('
                                  'по возрастанию):')
                            print('\nОтсортированная автотека выглядит так:')
                            for i, car in enumerate(sorted_cars, start=1):
                                print(f'\nМашина №{i}:')
                                print(f'Марка машины: {car["марка"]}')
                                print(f'Модель: {car["модель"]}')
                                print(f'Год выпуска: {car["год"]}')
                                print(f'Тип кузова: {car["кузов"]}')
                                print(f'Пробег автомобиля: {car["пробег"]}')
                                print(f'Цена: {car["цена"]}')

                            while True:
                                try:
                                    print('\nХотите сохранить этот отчет в '
                                          'файл?')
                                    print('1. Да.')
                                    print('2. Нет.')
                                    save_choice = int(input('Выберите '
                                                           'действие:'))
                                    if save_choice == 1:
                                        filename = input('Введите имя файла '
                                                        '(например: '
                                                        'отчет_диапазон.txt): ')
                                        if not filename.endswith('.txt'):
                                            filename += '.txt'
                                        description = (f'Отчёт, сортирующий '
                                                      f'автомобили в '
                                                      f'диапазоне от '
                                                      f'{left_bound} до '
                                                      f'{right_bound} рублей '
                                                      f'по цене(по возрастанию)'
                                                      f' + пробегу(по '
                                                      f'возрастанию)')
                                        save_to_txt(sorted_cars, filename, 
                                                   description)
                                        break
                                    elif save_choice == 2:
                                        break
                                    else:
                                        print('Ошибка: введите 1 или 2!')
                                except ValueError:
                                    print('Ошибка: нужно ввести число!')

                            while True:
                                try:
                                    print('\nХотите ввести другой диапазон?')
                                    print('1. Да.')
                                    print('2. Нет.')
                                    another = int(input('Выберите действие:'))
                                    if another == 1:
                                        break
                                    elif another == 2:
                                        break
                                    else:
                                        print('Ошибка: введите 1 или 2!')
                                except ValueError:
                                    print('Ошибка: нужно ввести число!')
                            if another == 2:
                                break

                        except ValueError:
                            print('\nОшибка: нужно ввести число! Попробуйте '
                                  'еще раз.')

                if sort_button == 4:
                    print('\nВозвращаемся в главное меню...')
                    break

        if main_button == 2:
            editor_menu(list_cars)

        if main_button == 3:
            print('База данных автомобилей:')
            for i, j in enumerate(list_cars, start=1):
                print(f'\nМашина №{i}:')
                print(f'Марка машины: {j["марка"]}')
                print(f'Модель: {j["модель"]}')
                print(f'Год выпуска: {j["год"]}')
                print(f'Тип кузова: {j["кузов"]}')
                print(f'Пробег автомобиля: {j["пробег"]}')
                print(f'Цена: {j["цена"]}')

        if main_button == 4:
            print('Выход из программы...')
            break

    except ValueError:
        print('\nОшибка: нужно ввести числа! Попробуйте ещё раз.')


