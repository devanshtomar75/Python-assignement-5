# Q038: Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.
import os

src = "input_lower.txt"
dst = "output_upper.txt"
if not os.path.exists(src):
    with open(src, "w", encoding="utf-8") as f:
        f.write("hello python world!\n")

with open(src, "r", encoding="utf-8") as f_in, open(dst, "w", encoding="utf-8") as f_out:
    f_out.write(f_in.read().upper())

print(f"Converted content written to {dst}.")
