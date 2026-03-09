from analyzer.loop_parser import count_loops


def estimate_complexity(code):

    loops = count_loops(code)

    if loops == 0:
        complexity = "O(1)"

    elif loops == 1:
        complexity = "O(n)"

    elif loops == 2:
        complexity = "O(n^2)"

    elif loops == 3:
        complexity = "O(n^3)"

    else:
        complexity = "O(n^k)"

    return loops, complexity