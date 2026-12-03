# Q002: Write a program to read the entire contents of a file using the read() function.
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Line 1: Python\nLine 2: File Handling\n")

f = open(filename, "r", encoding="utf-8")
content = f.read()
print(content)
f.close()
