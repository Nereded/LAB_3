def interpolation_search(arr, key, field_getter):
    steps = 0
    left = 0
    right = len(arr) - 1

    while left <= right:
        steps += 1

        if left == right:
            if field_getter(arr[left]) == key:
                return left, steps
            return -1, steps

        left_val = field_getter(arr[left])
        right_val = field_getter(arr[right])

        if left_val == right_val:
            if left_val == key:
                return left, steps
            return -1, steps

        pos = left + ((key - left_val) * (right - left)) // (right_val - left_val)

        if pos < left or pos > right:
            return -1, steps

        pos_val = field_getter(arr[pos])

        if pos_val == key:
            return pos, steps
        elif pos_val < key:
            left = pos + 1
        else:
            right = pos - 1

    return -1, steps