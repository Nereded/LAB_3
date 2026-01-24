def barrier_search(data_array, search_key, value_extractor):
    if not data_array:
        return -1, 0

    array_length = len(data_array)
    last_item = data_array[-1]
    data_array.append(last_item)

    current_index = 0
    step_count = 0
    current_value = value_extractor(data_array[current_index])

    while current_value != search_key:
        step_count += 1
        current_index += 1
        current_value = value_extractor(data_array[current_index])

    step_count += 1
    data_array.pop()

    if current_value == search_key:
        return current_index, step_count
    else:
        return -1, step_count