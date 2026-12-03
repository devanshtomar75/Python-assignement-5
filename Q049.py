# Q049: Write a program to rename a text file and then display its contents.
import os

old_name = "before_rename.txt"
new_name = "after_rename.txt"

with open(old_name, "w", encoding="utf-8") as f:
    f.write("This file was renamed successfully!\n")

if os.path.exists(new_name):
    os.remove(new_name)

os.rename(old_name, new_name)
with open(new_name, "r", encoding="utf-8") as f:
    print(f"Contents of '{new_name}':")
    print(f.read())
