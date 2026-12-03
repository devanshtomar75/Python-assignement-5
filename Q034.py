# Q034: Write a program to count the occurrences of a particular word in a text file.
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("python is easy. Python is powerful. I learn python.\n")

word = input("Enter word to count: ").lower()
with open(filename, "r", encoding="utf-8") as f:
    words = f.read().lower().split()
    count = sum(1 for w in words if w.strip(".,!?;:") == word)
print(f"Occurrences of '{word}':", count)
