import time

def measure_time(function, arr):
    """
    Measure execution time of a sorting function.
    """
    start = time.perf_counter()
    function(arr.copy())
    end = time.perf_counter()

    return end - start