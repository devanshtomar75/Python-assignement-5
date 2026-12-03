# Q015: Write a program to append additional text to an existing file.
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("This is an appended line.\n")
print("Additional text appended to notes.txt.")
