import random
rand_list = [random.randint(1,20) for current_number_count in range(10)]

list_comprehension_below_10 = [number for number in rand_list if number < 10]

def below_10(number):
    return number < 10

list_comprehension_below_10_using_filter = list(filter(below_10, rand_list))
