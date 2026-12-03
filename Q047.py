# Q047: Write a program to check whether a specified path represents a file or directory.
import os

path = input("Enter a path: ").strip()
if os.path.isfile(path):
    print(f"'{path}' is a File.")
elif os.path.isdir(path):
    print(f"'{path}' is a Directory.")
else:
    print(f"'{path}' does not exist.")
