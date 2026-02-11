def multiple_of3or5(number):
    result = 0
    m = 3
    while m < number:
        result += m
        m += 3
    m = 5
    while m < number:
        result += m
        m += 5

    return result


print(multiple_of3or5(49))
