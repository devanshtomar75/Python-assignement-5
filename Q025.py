# Q025: Write a program to demonstrate opening a file in write and read mode (w+).
with open("wplus_demo.txt", "w+", encoding="utf-8") as f:
    f.write("Written using w+ mode.\n")
    f.seek(0)
    print("Read back:", f.read())
