# Q019: Write a program to store the multiplication table of a given number in a text file.
num = int(input("Enter a number: "))
with open("multiplication_table.txt", "w", encoding="utf-8") as f:
    for i in range(1, 11):
        f.write(f"{num} x {i} = {num * i}\n")
print("Multiplication table saved to multiplication_table.txt.")
