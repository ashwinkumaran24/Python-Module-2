# 🔺 Looping(Patterns)-Pascal's Triangle Generator in Python

This project demonstrates a simple Python program to generate **Pascal’s Triangle**, where the number of rows is provided by the user.

---

## 🎯 Aim

To write a Python program that generates **Pascal's Triangle** using numbers. The number of rows is accepted from the user.

---

## 🧠 Algorithm

1. Start the program.
2. Input the number of rows from the user.
3. Loop from 0 to the number of rows.
4. For each row:
   - Print appropriate spaces to shape the triangle.
   - Compute values using the formula:  
     \[
     C(n, k) = \frac{n!}{k!(n-k)!}
     \]
5. Print all rows of Pascal’s Triangle.
6. End the program.

---

## 🧪 Program

```python
rows = int(input("Enter the number of rows: "))

for row in range(rows):
    print("  " * (rows - row - 1), end="")
    value = 1
    for column in range(row + 1):
        print(value, end="   " if column < row else "")
        value = value * (row - column) // (column + 1)
    print()
```

## Sample Output


![Question 4 Program Output](assets/Question-4-Output.png)

## Result



The program was executed successfully and the expected output was obtained.
