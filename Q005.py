# Q005: Write a program to read all lines of a file using the readlines() function.
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Apple\nBanana\nCherry\n")

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()
    print("Lines list:", lines)
