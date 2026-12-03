# Q035: Write a program to search for a specific word in a file and display whether it exists.
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Welcome to Python programming.\n")

target = input("Enter word to search: ")
with open(filename, "r", encoding="utf-8") as f:
    content = f.read()

if target in content:
    print(f"'{target}' exists in {filename}.")
else:
    print(f"'{target}' does NOT exist in {filename}.")
