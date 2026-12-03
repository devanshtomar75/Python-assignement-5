# Q024: Write a program to demonstrate opening a file in read and write mode (r+).
filename = "rplus_demo.txt"
with open(filename, "w", encoding="utf-8") as f:
    f.write("Hello World!\n")

with open(filename, "r+", encoding="utf-8") as f:
    print("Before write:", f.read())
    f.write("Appended using r+ mode.\n")
