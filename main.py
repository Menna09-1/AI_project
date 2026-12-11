from core import is_solvable, total_cost
from compare import compare, all_algorithms


def ask_number(message):
    text = input(message)
    while not text.isdigit() or int(text) == 0:
        print("Please enter a whole number bigger than 0")
        text = input(message)
    return int(text)


def show_solution(name, path, expanded):
    print("=== " + name + " ===")
    for item in path:
        print(item[1], "->", item[0])
    print("Steps:", len(path) - 1, "| Cost:", total_cost(path), "| Expanded:", expanded)


cap1 = ask_number("Size of jug 1: ")
cap2 = ask_number("Size of jug 2: ")
target = ask_number("Target amount: ")

if not is_solvable(cap1, cap2, target):
    print("No solution for these numbers!")
else:
    while True:
        print()
        print("1. BFS")
        print("2. DFS")
        print("3. IDS")
        print("4. UCS")
        print("5. Compare all algorithms")
        print("6. Compare on 5 ready examples")
        print("0. Exit")
        choice = input("Your choice: ")

        if choice == "0":
            break
        elif choice in ["1", "2", "3", "4"]:
            name, algorithm = all_algorithms[int(choice) - 1]
            path, expanded = algorithm(cap1, cap2, target)
            show_solution(name, path, expanded)
        elif choice == "5":
            compare(cap1, cap2, target)
        elif choice == "6":
            examples = [(4, 3, 2), (5, 3, 4), (7, 5, 3), (8, 5, 4), (13, 8, 7)]
            for example in examples:
                compare(example[0], example[1], example[2])
        else:
            print("Invalid choice")