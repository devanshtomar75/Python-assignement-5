# Q029: Write a program to read a file from a specified file pointer position.
with open("pos_demo.txt", "w", encoding="utf-8") as f:
    f.write("Welcome to Python File Handling!")

pos = int(input("Enter starting position (index): "))
with open("pos_demo.txt", "r", encoding="utf-8") as f:
    f.seek(pos)
    print(f"Content from position {pos}:", f.read())
