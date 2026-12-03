# Q010: Write a program to display the contents of a file in reverse order of lines.
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Line 1\nLine 2\nLine 3\n")

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

for line in reversed(lines):
    print(line.rstrip())
