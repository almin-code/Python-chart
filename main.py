import random

matrix = []

for i in range(3):
    row = []

    for number in range(3):
        random_number = random.randint(1, 100)
        row.append(random_number)

    matrix.append(row)

print(matrix)

# New standard

matrix_full = [ [random.randint(1, 100) for _ in range(3)] for _ in range(3) ]
print(matrix_full)