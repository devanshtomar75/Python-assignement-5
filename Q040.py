# Q040: Write a program to merge the contents of two text files into a third file.
with open("file1.txt", "w", encoding="utf-8") as f:
    f.write("Content from File 1.\n")
with open("file2.txt", "w", encoding="utf-8") as f:
    f.write("Content from File 2.\n")

with open("file1.txt", "r", encoding="utf-8") as f1, \
     open("file2.txt", "r", encoding="utf-8") as f2, \
     open("merged.txt", "w", encoding="utf-8") as f3:
    f3.write(f1.read() + f2.read())

print("Merged file1.txt and file2.txt into merged.txt.")
