# Q023: Write a program to demonstrate opening a file in append mode (a).
with open("append_demo.txt", "a", encoding="utf-8") as f:
    f.write("Appending a new line in append mode ('a').\n")
print("Data appended to append_demo.txt.")
