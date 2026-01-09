def price_mileage(car_list, left_bound, right_bound):
    """
        Сортирует автомобили в указанном диапазоне цен по стоимости (по
        возрастанию), при равных ценах - по пробегу (по возрастанию).
        Использует алгоритм сортировки бинарными вставками.

        Параметры:
        car_list - список словарей с данными об автомобилях.
        left_bound - минимальная цена для фильтрации.
        right_bound - максимальная цена для фильтрации.

        Возвращает:
        list - отсортированный список автомобилей в заданном ценовом диапазоне.
        Пустой список, если автомобилей в этом диапазоне не найдено.
        """
    filtered_cars = [car for car in car_list if
                     left_bound <= car["цена"] <= right_bound]

    if not filtered_cars:
        return filtered_cars

    for i in range(1, len(filtered_cars)):
        current_element = filtered_cars[i]
        start_sorting, end_sorting = 0, i - 1

        while start_sorting <= end_sorting:
            mid = (start_sorting + end_sorting) // 2
            mid_element = filtered_cars[mid]

            if current_element["цена"] < mid_element["цена"]:
                end_sorting = mid - 1
            elif current_element["цена"] > mid_element["цена"]:
                start_sorting = mid + 1
            else:
                if current_element["пробег"] < mid_element["пробег"]:
                    end_sorting = mid - 1
                else:
                    start_sorting = mid + 1

        for j in range(i - 1, start_sorting - 1, -1):
            filtered_cars[j + 1] = filtered_cars[j]

        filtered_cars[start_sorting] = current_element

    return filtered_cars
