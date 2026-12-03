# Q008: Write a program to count the total number of words in a text file.
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python is a high-level programming language.\n")

with open(filename, "r", encoding="utf-8") as f:
    words = f.read().split()
    print("Total words:", len(words))
