def body_year_price(car_list, brand):
    """
        Сортирует автомобили определенной марки по типу кузова (по
        возрастанию), при равных кузовах - по году выпуска (по убыванию), при
        равных годах - по цене (по возрастанию). Использует алгоритм сортировки
        бинарными вставками.

        Параметры:
        car_list - список словарей с данными об автомобилях.
        brand - марка автомобилей для сортировки.

        Возвращает:
        list - отсортированный список автомобилей указанной марки. Пустой
        список, если автомобилей этой марки не найдено.
        """
    filtered_cars = [car for car in car_list if
                     car["марка"].lower() == brand.lower()]

    if not filtered_cars:
        return filtered_cars

    for i in range(1, len(filtered_cars)):
        current_element = filtered_cars[i]
        start_sorting, end_sorting = 0, i - 1

        while start_sorting <= end_sorting:
            mid = (start_sorting + end_sorting) // 2
            mid_element = filtered_cars[mid]

            if current_element["кузов"] < mid_element["кузов"]:
                end_sorting = mid - 1
            elif current_element["кузов"] > mid_element["кузов"]:
                start_sorting = mid + 1
            else:
                if current_element["год"] > mid_element["год"]:
                    end_sorting = mid - 1
                elif current_element["год"] < mid_element["год"]:
                    start_sorting = mid + 1
                else:
                    if current_element["цена"] < mid_element["цена"]:
                        end_sorting = mid - 1
                    else:
                        start_sorting = mid + 1

        for j in range(i - 1, start_sorting - 1, -1):
            filtered_cars[j + 1] = filtered_cars[j]

        filtered_cars[start_sorting] = current_element

    return filtered_cars
