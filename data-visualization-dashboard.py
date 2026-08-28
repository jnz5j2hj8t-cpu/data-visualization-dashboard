import math
import matplotlib.pyplot as plt

names = []
scores = []

def load_csv(names, scores):

    try:
        file_name = input("Enter CSV file name: ")

        with open(file_name, "r") as file:
            loaded_names = []
            loaded_scores = []

            next(file, None)
            for line in file:
                line = line.strip()

                if not line:
                    continue

                try:
                    parts = line.split(",")
                    score = float(parts[1])

                    loaded_names.append(parts[0])
                    loaded_scores.append(score)


                except (ValueError, IndexError):
                    print(f"Skipped invalid row: {line}")

            names.clear()
            scores.clear()
            names.extend(loaded_names)
            scores.extend(loaded_scores)

        print(f"{len(names)} rows were loaded successfully.")

    except FileNotFoundError:
        print("Please enter a valid file name.")


def show_data(names, scores):
    print()
    print("=== Current Data ===")
    print()

    if not names:
        print("No data has been loaded yet.")
        return

    for i in range(len(names)):
        print(f"{i + 1}. {names[i]}: {scores[i]:.2f}")

    print()
    print(f"Number of values: {len(names)}")


def calculate_statistics(scores):
    if not scores:
        return None

    total = sum(scores)
    sorted_scores = sorted(scores)
    mean = total / len(scores)

    middle = len(scores) // 2
    if len(scores) % 2 == 0:
        number_1 = sorted_scores[middle - 1]
        number_2 = sorted_scores[middle]
        median = (number_1 + number_2) / 2

    else:
        median = sorted_scores[middle]

    sum_gap = 0
    for score in scores:
        gap = score - mean
        sum_gap += gap * gap

    variance = sum_gap / len(scores) 

    standard_deviation = math.sqrt(variance)

    statistics = {
        'count' : len(scores),
        'total' : total,
        'mean' : mean,
        'median' : median,  
        'minimum' : min(scores),
        'maximum' : max(scores),
        'range' : max(scores) - min(scores),
        'variance' : variance,
        'standard_deviation' : standard_deviation
    }
    return statistics


def show_statistics(scores):
    statistics = calculate_statistics(scores)

    if statistics is None:
        print("No data has been loaded yet.")
        return

    print()
    print("=== Statistics Results ===")
    print()
    print(f"Count: {statistics['count']}")
    print(f"Sum: {statistics['total']:.2f}")
    print(f"Mean: {statistics['mean']:.2f}")
    print(f"Median: {statistics['median']:.2f}")
    print(f"Minimum: {statistics['minimum']:.2f}")
    print(f"Maximum: {statistics['maximum']:.2f}")
    print(f"Range: {statistics['range']:.2f}")
    print(f"Variance: {statistics['variance']:.2f}")
    print(f"Standard Deviation: {statistics['standard_deviation']:.2f}")
    print()

def show_bar_chart(names, scores):
    if not names:
        print("No data has been loaded yet.")
        return

    plt.figure()
    plt.bar(names, scores)
    plt.title("Student Scores")
    plt.xlabel("Name")
    plt.ylabel("Score")
    plt.tight_layout()
    plt.show()
    plt.close()


def show_histogram(scores):
    if not scores:
        print("No data has been loaded yet.")
        return

    plt.figure()
    plt.hist(scores, bins=10)
    plt.title("Score Distribution")
    plt.xlabel("Score")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()
    plt.close()


def show_line_graph(names, scores):
    if not names:
        print("No data has been loaded yet.")
        return

    plt.figure()
    plt.plot(names, scores, marker="o")
    plt.title("Student Score Trend")
    plt.xlabel("Name")
    plt.ylabel("Score")
    plt.tight_layout()
    plt.show()
    plt.close()


def save_chart(names, scores):
    if not names:
            print("No Data has been loaded yet.")
            return
        
    print("=== Save Chart ===")
    print()
    print("1. Bar Chart")
    print("2. Histogram")
    print("3. Line Chart")
    print()

    try:
        choice = int(input("Choose chart: "))

        if choice == 1:
            plt.figure()
            plt.bar(names, scores)
            plt.title("Student Scores")
            plt.xlabel("Name")
            plt.ylabel("Score")
            plt.tight_layout()
            file_name = input("Enter file name: ")

            if not file_name:
                print("Please enter a file name.")
                return

            if not file_name.endswith(".png"):
                file_name += ".png"
            
            plt.savefig(file_name)
            plt.close()

        elif choice == 2:
            plt.figure()
            plt.hist(scores, bins=10)
            plt.title("Score Distribution")
            plt.xlabel("Score")
            plt.ylabel("Frequency")
            plt.tight_layout()
            file_name = input("Enter file name: ")

            if not file_name:
                print("Please enter a file name.")
                return

            if not file_name.endswith(".png"):
                file_name += ".png"
            
            plt.savefig(file_name)
            plt.close()
            
        elif choice == 3:
            plt.figure()
            plt.plot(names, scores, marker="o")
            plt.title("Student Score Trend")
            plt.xlabel("Name")
            plt.ylabel("Score")
            plt.tight_layout()
            file_name = input("Enter a file name: ")

            if not file_name:
                print("Please enter a file name.")
                return

            if not file_name.endswith(".png"):
                file_name += ".png"
            
            plt.savefig(file_name)
            plt.close()

        else:
            print("Invalid choice.")
            return

        print("Chart was saved successfully.")

    except ValueError:
        print("Please enter a valid number.")


def clear_data(names, scores):
    if not names:
        print("No data has been loaded yet.")
        return

    make_sure = input("Are you sure you want to clear all data? (y/n): ").strip().lower()
    if make_sure == "y":
        names.clear()
        scores.clear()
        print("All data cleared successfully.")

    elif make_sure == "n":
        print("Clear operation cancelled.")

    else:
        print("Invalid choice.")


choice = 0

while choice != 9:
    print()
    print("===== Data Visualization Dashboard =====")
    print()
    print("1. Load CSV file")
    print("2. Show data")
    print("3. Show statistics")
    print("4. Show bar chart")
    print("5. Show histogram")
    print("6. Show line graph")
    print("7. Save chart")
    print("8. Clear data")
    print("9. Exit")
    print()

    try:
        choice = int(input("Choice: "))

        if choice == 1:
            load_csv(names, scores)

        elif choice == 2:
            show_data(names, scores)

        elif choice == 3:
            show_statistics(scores)

        elif choice == 4:
            show_bar_chart(names, scores)

        elif choice == 5:
            show_histogram(scores)

        elif choice == 6:
            show_line_graph(names, scores)

        elif choice == 7:
            save_chart(names, scores)

        elif choice == 8:
            clear_data(names, scores)

        elif choice == 9:
            print("Goodbye!")

        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter a valid number.")