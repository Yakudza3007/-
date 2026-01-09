def year_price(car_list):
    """
        Сортирует список автомобилей по году выпуска (по убыванию)
        и при равных годах - по цене (по возрастанию). Использует алгоритм
        сортировки бинарными вставками.

        Параметры:
        car_list - список словарей с данными об автомобилях.

        Возвращает:
        list - отсортированный список автомобилей.
        """
    for i in range(1, len(car_list)):
        current_element = car_list[i]
        start_sorting, end_sorting = 0, i - 1

        while start_sorting <= end_sorting:
            mid = (start_sorting + end_sorting) // 2
            mid_element = car_list[mid]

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
            car_list[j + 1] = car_list[j]

        car_list[start_sorting] = current_element

    return car_list
