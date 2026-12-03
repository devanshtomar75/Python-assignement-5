# Q048: Write a program to demonstrate the use of os.path.exists() and os.path.getsize().
import os

filename = "size_demo.txt"
with open(filename, "w", encoding="utf-8") as f:
    f.write("Demonstrating os.path.exists() and os.path.getsize().")

if os.path.exists(filename):
    print(f"'{filename}' exists.")
    print(f"Size of '{filename}': {os.path.getsize(filename)} bytes")
