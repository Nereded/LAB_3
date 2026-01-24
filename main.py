from structures import Date, FIO
from sort import merge_sort
from search import barrier_search, interpolation_search


def read_file_lines(filename, max_lines):
    data_lines = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line_num, line in enumerate(file):
                if line_num >= max_lines:
                    break
                data_lines.append(line.strip())
    except FileNotFoundError:
        print(f"Ошибка: файл {filename} не найден")
    return data_lines


def parse_data_line(line_text):
    parts = line_text.split()
    date_part = parts[0]
    fio_part = ' '.join(parts[1:4])
    number_part = int(parts[4])
    return Date(date_part), FIO(fio_part), number_part


def sort_data_three_fields(data_list):
    def get_sort_value(item):
        date_obj, fio_obj, num_val = item
        return date_obj.to_number(), -hash(fio_obj), num_val

    return merge_sort(data_list, key=get_sort_value)


def search_barrier_single(data_list, search_number):
    result_idx, search_steps = barrier_search(data_list, search_number, lambda x: x[2])
    if result_idx != -1:
        print(f"Результат барьерного поиска: строка {result_idx + 1}")
    else:
        print("Барьерный поиск: строка не найдена")
    print(f"Шагов выполнено: {search_steps}")


def search_barrier_three(data_list, search_date, search_fio, search_number):
    steps_count = 0
    found_line = -1

    for line_idx, line_data in enumerate(data_list):
        steps_count += 1
        date_match = line_data[0].to_number() == search_date.to_number()
        fio_match = hash(line_data[1]) == hash(search_fio)
        num_match = line_data[2] == search_number

        if date_match and fio_match and num_match:
            found_line = line_idx
            break

    if found_line != -1:
        print(f"Результат барьерного поиска: строка {found_line + 1}")
    else:
        print("Барьерный поиск: строка не найдена")
    print(f"Шагов выполнено: {steps_count}")


def search_interpolation_single(data_list, search_number):
    sorted_list = merge_sort(data_list, key=lambda x: x[2])
    result_idx, search_steps = interpolation_search(sorted_list, search_number, lambda x: x[2])

    if result_idx != -1:
        original_idx = data_list.index(sorted_list[result_idx])
        print(f"Результат интерполяционного поиска: строка {original_idx + 1}")
    else:
        print("Интерполяционный поиск: строка не найдена")
    print(f"Шагов выполнено: {search_steps}")


def search_interpolation_three(data_list, search_date, search_fio, search_number):
    sorted_list = sort_data_three_fields(data_list)
    total_steps = 0

    date_idx, date_steps = interpolation_search(
        sorted_list, search_date.to_number(), lambda x: x[0].to_number()
    )
    total_steps += date_steps

    if date_idx == -1:
        print("Интерполяционный поиск: строка не найдена")
        print(f"Шагов выполнено: {total_steps}")
        return

    date_filtered = []
    idx = date_idx
    while idx >= 0 and sorted_list[idx][0].to_number() == search_date.to_number():
        date_filtered.append(sorted_list[idx])
        idx -= 1
    idx = date_idx + 1
    while idx < len(sorted_list) and sorted_list[idx][0].to_number() == search_date.to_number():
        date_filtered.append(sorted_list[idx])
        idx += 1

    sorted_by_fio = merge_sort(date_filtered, key=lambda x: -hash(x[1]))
    fio_idx, fio_steps = interpolation_search(
        sorted_by_fio, -hash(search_fio), lambda x: -hash(x[1])
    )
    total_steps += fio_steps

    if fio_idx == -1:
        print("Интерполяционный поиск: строка не найдена")
        print(f"Шагов выполнено: {total_steps}")
        return

    fio_filtered = []
    idx = fio_idx
    while idx >= 0 and hash(sorted_by_fio[idx][1]) == hash(search_fio):
        fio_filtered.append(sorted_by_fio[idx])
        idx -= 1
    idx = fio_idx + 1
    while idx < len(sorted_by_fio) and hash(sorted_by_fio[idx][1]) == hash(search_fio):
        fio_filtered.append(sorted_by_fio[idx])
        idx += 1

    sorted_by_num = merge_sort(fio_filtered, key=lambda x: x[2])
    num_idx, num_steps = interpolation_search(
        sorted_by_num, search_number, lambda x: x[2]
    )
    total_steps += num_steps

    if num_idx != -1:
        original_idx = data_list.index(sorted_by_num[num_idx])
        print(f"Результат интерполяционного поиска: строка {original_idx + 1}")
    else:
        print("Интерполяционный поиск: строка не найдена")
    print(f"Шагов выполнено: {total_steps}")


def main():
    lines_to_process = 10000
    input_file = "data.txt"

    search_num = None
    search_date_obj = None
    search_fio_obj = None
    search_num_val = None

    print("Введите параметры поиска:")
    print("1 - поиск по номеру заявки")
    print("3 - поиск по дате, ФИО и номеру заявки")

    try:
        field_input = int(input("Выберите количество полей (1 или 3): "))
        if field_input not in [1, 3]:
            print("Ошибка: можно выбрать только 1 или 3")
            return
        field_count = field_input
    except ValueError:
        print("Ошибка: введите число 1 или 3")
        return

    if field_count == 1:
        key_input = input("Введите номер заявки для поиска: ")
        try:
            search_num = int(key_input)
        except ValueError:
            print("Ошибка: номер должен быть целым числом")
            return
    else:
        key_input = input("Введите дату, ФИО и номер через пробел: ")
        key_parts = key_input.split()

        if len(key_parts) < 5:
            print("Ошибка: недостаточно данных. Формат: дата Фамилия Имя Отчество число")
            return

        try:
            search_date_obj = Date(key_parts[0])
            search_fio_obj = FIO(' '.join(key_parts[1:4]))
            search_num_val = int(key_parts[4])
        except (ValueError, IndexError) as e:
            print(f"Ошибка в формате данных: {e}")
            return

    print("Выберите метод поиска:")
    print("1 - барьерный поиск")
    print("2 - интерполяционный поиск")

    try:
        method_input = int(input("Введите номер метода: "))
        if method_input == 1:
            search_method = "barrier"
        elif method_input == 2:
            search_method = "interpolation"
        else:
            print("Ошибка: можно выбрать только 1 или 2")
            return
    except ValueError:
        print("Ошибка: введите число 1 или 2")
        return

    lines_data = read_file_lines(input_file, lines_to_process)

    if not lines_data:
        print("Нет данных для обработки")
        return

    parsed_data = []
    for line_text in lines_data:
        parsed_data.append(parse_data_line(line_text))

    print(f"\nОбработано строк: {len(parsed_data)}")
    print(f"Метод поиска: {search_method}")
    print(f"Количество полей: {field_count}")
    print("-" * 40)

    if search_method == "barrier":
        if field_count == 1:
            search_barrier_single(parsed_data, search_num)
        else:
            search_barrier_three(parsed_data, search_date_obj, search_fio_obj, search_num_val)
    else:
        if field_count == 1:
            search_interpolation_single(parsed_data, search_num)
        else:
            search_interpolation_three(parsed_data, search_date_obj, search_fio_obj, search_num_val)


if __name__ == "__main__":
    main()