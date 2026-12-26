import random

matrix = []

for i in range(3):
    row = []

    for number in range(3):
        random_number = random.randint(1, 100)
        row.append(random_number)

    matrix.append(row)

print(matrix)