# Q021: Write a program to demonstrate opening a file in read mode (r).
with open("read_demo.txt", "w", encoding="utf-8") as f:
    f.write("Opened in read mode ('r').\n")

with open("read_demo.txt", "r", encoding="utf-8") as f:
    print(f.read())
