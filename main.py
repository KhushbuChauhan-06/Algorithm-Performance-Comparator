from utils.generator import generate_random_array
from comparator import compare_algorithms
from visualization.plot_graph import plot_results
from analyzer.complexity_detector import estimate_complexity
import csv


def run_complexity_analysis():

    print("\nPaste your code (press Enter twice to finish):")

    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    code = "\n".join(lines)

    loops, complexity = estimate_complexity(code)

    print("\nCode Analysis Result")
    print("---------------------")
    print("Loops detected:", loops)
    print("Estimated Time Complexity:", complexity)


def run_performance_comparison():

    size = int(input("\nEnter array size: "))

    arr = generate_random_array(size)

    results = compare_algorithms(arr)

    print("\nExecution Time Results:")

    for algo, time in results.items():
        print(f"{algo}: {time:.6f} seconds")

    with open("results/performance_results.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Algorithm", "Time"])

        for algo, time in results.items():
            writer.writerow([algo, time])

    plot_results(results)


def main():

    print("\nCode Performance Analyzer")
    print("-------------------------")
    print("1 → Analyze Code Complexity")
    print("2 → Compare Algorithm Performance")

    choice = input("\nChoose option: ")

    if choice == "1":
        run_complexity_analysis()

    elif choice == "2":
        run_performance_comparison()

    else:
        print("Invalid option")


if __name__ == "__main__":
    main()