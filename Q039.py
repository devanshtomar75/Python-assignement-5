# Q039: Write a program to read a file and write its contents into another file in reverse character order.
import os

src = "input_rev.txt"
dst = "output_rev.txt"
if not os.path.exists(src):
    with open(src, "w", encoding="utf-8") as f:
        f.write("Python Programming")

with open(src, "r", encoding="utf-8") as f_in, open(dst, "w", encoding="utf-8") as f_out:
    f_out.write(f_in.read()[::-1])

print(f"Reversed content written to {dst}.")
