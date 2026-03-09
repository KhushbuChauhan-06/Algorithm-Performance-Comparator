import random

def generate_random_array(size, min_value=1, max_value=1000):
    """
    Generate a random array of given size.
    """
    return [random.randint(min_value, max_value) for _ in range(size)]