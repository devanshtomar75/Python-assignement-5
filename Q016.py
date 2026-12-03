# Q016: Write a program to demonstrate the difference between write mode and append mode.
filename = "mode_demo.txt"

with open(filename, "w", encoding="utf-8") as f:
    f.write("Written in write mode (overwrites existing content).\n")

with open(filename, "a", encoding="utf-8") as f:
    f.write("Added in append mode (preserves existing content).\n")

with open(filename, "r", encoding="utf-8") as f:
    print(f.read())
