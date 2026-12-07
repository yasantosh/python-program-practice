from collections import deque
import math


def list_examples() -> None:
    fruits = ["orange", "apple", "pear", "banana", "kiwi", "apple"]
    print("Original fruits:", fruits)
    print("Apple count:", fruits.count("apple"))
    print("First pear index:", fruits.index("pear"))

    fruits.append("grape")
    fruits.sort()
    fruits.reverse()
    print("Sorted and reversed:", fruits)


def stack_example() -> None:
    stack = [3, 4, 5]
    stack.append(6)
    stack.append(7)
    print("Stack:", stack)
    print("Popped:", stack.pop())
    print("Remaining stack:", stack)


def queue_example() -> None:
    queue = deque(["Eric", "John", "Michael"])
    queue.append("Terry")
    print("First customer served:", queue.popleft())
    print("Queue:", list(queue))


def comprehension_examples() -> None:
    squares = [number**2 for number in range(10)]
    even_squares = [number**2 for number in range(10) if number % 2 == 0]
    matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
    transposed = [[row[column] for row in matrix] for column in range(4)]

    print("Squares:", squares)
    print("Even squares:", even_squares)
    print("Transposed matrix:", transposed)


def tuple_example() -> None:
    person = ("Ada", 36, "London")
    name, age, city = person
    one_item = ("Python",)

    print("Packed tuple:", person)
    print("Unpacked:", name, age, city)
    print("One-item tuple:", one_item)


def set_example() -> None:
    basket = {"apple", "orange", "apple", "pear", "orange", "banana"}
    citrus = {"orange", "lemon", "lime"}

    print("Unique fruit:", basket)
    print("Union:", basket | citrus)
    print("Intersection:", basket & citrus)
    print("Difference:", basket - citrus)
    print("Unique letters:", {letter for letter in "abracadabra" if letter not in "abc"})


def dictionary_example() -> None:
    extensions = {"python": ".py", "javascript": ".js", "rust": ".rs"}
    extensions["go"] = ".go"

    print("Python extension:", extensions.get("python"))
    print("Unknown extension:", extensions.get("unknown", "Not found"))
    print("Sorted languages:", sorted(extensions))

    for language, extension in extensions.items():
        print(f"{language}: {extension}")


def looping_example() -> None:
    tasks = ["write code", "run tests", "commit changes"]
    priorities = ["high", "medium", "low"]

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")

    for task, priority in zip(tasks, priorities):
        print(f"{task} priority: {priority}")

    values = [56.2, float("NaN"), 51.7, 55.3, float("NaN"), 47.8]
    valid_values = [value for value in values if not math.isnan(value)]
    print("Valid measurements:", valid_values)


def conditions_and_comparison_example() -> None:
    name = ""
    fallback_name = "Guest"
    display_name = name or fallback_name
    print("Display name:", display_name)

    print("List comparison:", [1, 2, 3] < [1, 2, 4])
    print("Tuple comparison:", (1, 2, ("aa", "ab")) < (1, 2, ("abc", "a"), 4))


def main() -> None:
    list_examples()
    stack_example()
    queue_example()
    comprehension_examples()
    tuple_example()
    set_example()
    dictionary_example()
    looping_example()
    conditions_and_comparison_example()


if __name__ == "__main__":
    main()
