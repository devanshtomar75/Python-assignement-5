# Q033: Write a program to count the number of digits and special characters in a text file.
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python 3.12! @2026 #Coding\n")

with open(filename, "r", encoding="utf-8") as f:
    text = f.read()
digits = sum(1 for ch in text if ch.isdigit())
special = sum(1 for ch in text if not ch.isalnum() and not ch.isspace())
print(f"Digits: {digits}, Special characters: {special}")
