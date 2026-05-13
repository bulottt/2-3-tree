import json
import random
import time

from tree import TwoThreeTree


def run_benchmark():

    with open("tests.json", "r") as file:
        numbers = json.load(file)

    tree = TwoThreeTree()

    insert_times = []
    insert_operations = []

    for number in numbers:

        tree.reset_operations()

        start = time.perf_counter()

        tree.insert(number)

        end = time.perf_counter()

        insert_times.append(end - start)
        insert_operations.append(tree.operations)

    print("\n========== ВСТАВКА ==========")

    print(
        "Среднее время:",
        sum(insert_times) / len(insert_times)
    )

    print(
        "Среднее количество операций:",
        sum(insert_operations) / len(insert_operations)
    )

    search_values = random.sample(numbers, 100)

    search_times = []
    search_operations = []

    for value in search_values:

        tree.reset_operations()

        start = time.perf_counter()

        tree.search(value)

        end = time.perf_counter()

        search_times.append(end - start)
        search_operations.append(tree.operations)

    print("\n========== ПОИСК ==========")

    print(
        "Среднее время:",
        sum(search_times) / len(search_times)
    )

    print(
        "Среднее количество операций:",
        sum(search_operations) / len(search_operations)
    )

    remove_values = random.sample(numbers, 1000)

    remove_times = []
    remove_operations = []

    for value in remove_values:

        tree.reset_operations()

        start = time.perf_counter()

        tree.delete(value)

        end = time.perf_counter()

        remove_times.append(end - start)
        remove_operations.append(tree.operations)

    print("\n========== УДАЛЕНИЕ ==========")

    print(
        "Среднее время:",
        sum(remove_times) / len(remove_times)
    )

    print(
        "Среднее количество операций:",
        sum(remove_operations) / len(remove_operations)
    )

    results = {

        "insert_times": insert_times,
        "insert_operations": insert_operations,

        "search_times": search_times,
        "search_operations": search_operations,

        "remove_times": remove_times,
        "remove_operations": remove_operations,

        "insert_average_time":
            sum(insert_times) / len(insert_times),

        "insert_average_operations":
            sum(insert_operations) / len(insert_operations),

        "search_average_time":
            sum(search_times) / len(search_times),

        "search_average_operations":
            sum(search_operations) / len(search_operations),

        "remove_average_time":
            sum(remove_times) / len(remove_times),

        "remove_average_operations":
            sum(remove_operations) / len(remove_operations)
    }

    with open("results.json", "w") as file:
        json.dump(results, file, indent=4)

    print("\nРезультаты сохранены в results.json")