# Q027: Write a program to display the current file pointer position using tell().
with open("tell_demo.txt", "w+", encoding="utf-8") as f:
    f.write("Python Programming")
    print("Position after write:", f.tell())
    f.seek(0)
    print("Position after seek(0):", f.tell())
    f.read(6)
    print("Position after reading 6 chars:", f.tell())
