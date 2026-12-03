# Q050: Write a program to create a text file, write data into it, read its contents, close it and finally delete it.
import os

filename = "lifecycle_demo.txt"

# 1. Create and write data
f = open(filename, "w", encoding="utf-8")
f.write("Hello! This file will be read, closed, and deleted.\n")
f.close()

# 2. Read contents and close
f = open(filename, "r", encoding="utf-8")
print("File Contents:", f.read())
f.close()
print("File closed:", f.closed)

# 3. Delete file
if os.path.exists(filename):
    os.remove(filename)
    print(f"'{filename}' has been deleted.")
