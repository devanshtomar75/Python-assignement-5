# Q022: Write a program to demonstrate opening a file in write mode (w).
with open("write_demo.txt", "w", encoding="utf-8") as f:
    f.write("File opened in write mode ('w').\n")
print("Data written to write_demo.txt.")
