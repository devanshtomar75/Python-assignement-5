# Q044: Write a program to delete an existing file using the os module.
import os

filename = "temp_delete.txt"
with open(filename, "w", encoding="utf-8") as f:
    f.write("Temporary file.\n")

if os.path.exists(filename):
    os.remove(filename)
    print(f"Deleted '{filename}'.")
