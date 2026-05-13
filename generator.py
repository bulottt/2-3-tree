import json
import random


def generate_data():

    numbers = [
        random.randint(0, 1_000_000)
        for _ in range(10000)
    ]

    with open("tests.json", "w") as file:
        json.dump(numbers, file)

    print("tests.json создан")