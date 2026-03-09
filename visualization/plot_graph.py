import matplotlib.pyplot as plt

def plot_results(results):

    algorithms = list(results.keys())
    times = list(results.values())

    plt.bar(algorithms, times)

    plt.title("Algorithm Performance Comparison")
    plt.xlabel("Algorithms")
    plt.ylabel("Execution Time (seconds)")

    plt.show()