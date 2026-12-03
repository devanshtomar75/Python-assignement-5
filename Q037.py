# Q037: Write a program to read a file and display only those lines that start with a particular character.
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Apple\nBanana\nApricot\nCherry\n")

ch = input("Enter starting character: ")
with open(filename, "r", encoding="utf-8") as f:
    for line in f:
        if line.startswith(ch):
            print(line, end="")
