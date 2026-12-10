rows = int(input("Enter the number of rows: "))

for row in range(rows):
    print("  " * (rows - row - 1), end="")
    value = 1
    for column in range(row + 1):
        print(value, end="   " if column < row else "")
        value = value * (row - column) // (column + 1)
    print()
