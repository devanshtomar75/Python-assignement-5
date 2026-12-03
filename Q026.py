# Q026: Write a program to demonstrate opening a file in append and read mode (a+).
with open("aplus_demo.txt", "a+", encoding="utf-8") as f:
    f.write("Appended using a+ mode.\n")
    f.seek(0)
    print("Full content:\n" + f.read())
