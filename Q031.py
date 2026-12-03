# Q031: Write a program to count the number of vowels in a text file.
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming is Fun!\n")

with open(filename, "r", encoding="utf-8") as f:
    text = f.read()
vowels = sum(1 for ch in text.lower() if ch in "aeiou")
print("Number of vowels:", vowels)
