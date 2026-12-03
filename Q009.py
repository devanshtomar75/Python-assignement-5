# Q009: Write a program to display only those lines of a file that contain a particular word.
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python is awesome.\nJava is also popular.\nI love Python.\n")

word = input("Enter the word to search for: ")
with open(filename, "r", encoding="utf-8") as f:
    for line in f:
        if word in line:
            print(line, end="")
