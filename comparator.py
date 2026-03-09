from utils.timer import measure_time
from algorithms.bubble_sort import bubble_sort
from algorithms.merge_sort import merge_sort
from algorithms.quick_sort import quick_sort


def compare_algorithms(arr):

    results = {}

    results["Bubble Sort"] = measure_time(bubble_sort, arr)
    results["Merge Sort"] = measure_time(merge_sort, arr)
    results["Quick Sort"] = measure_time(quick_sort, arr)

    return results