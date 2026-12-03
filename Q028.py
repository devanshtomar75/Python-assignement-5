# Q028: Write a program to change the file pointer position using seek().
with open("seek_demo.txt", "w+", encoding="utf-8") as f:
    f.write("0123456789ABCDEF")
    f.seek(10)
    print("Reading from index 10:", f.read())
