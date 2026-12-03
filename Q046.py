# Q046: Write a program to display all filenames present in a specified directory.
import os

path = input("Enter directory path (press Enter for current directory): ").strip() or "."
if os.path.isdir(path):
    print(f"Files and folders in '{path}':")
    for item in os.listdir(path):
        print("-", item)
else:
    print("Invalid directory path.")
