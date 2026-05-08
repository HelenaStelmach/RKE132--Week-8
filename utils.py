import random
def calculate_hit(character, weapon):
    return random.randint(0, len(weapon))
def clean_my_list(some_list):

    clean_list = []

    for element in some_list:
        clean_element = element.strip()
        clean_list.append(clean_element)

    return clean_list