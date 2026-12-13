def find_median(input_string):
    """Верните медиану целых чисел из строки, разделённых пробелами."""
    numbers = []
    for part in input_string.split():
        numbers.append(int(part))

    numbers.sort()

    count = len(numbers)

    if count % 2 == 1:
        middle_index = count // 2
        median = numbers[middle_index]
    else:
        left_index = count // 2 - 1
        right_index = count // 2
        median = (numbers[left_index] + numbers[right_index]) / 2

    if median == int(median):
        return int(median)
    else:
        return round(median, 1)
    
print(find_median('your_n'))