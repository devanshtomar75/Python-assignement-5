# Q017: Write a program to copy the contents of one text file into another file.
import os

src = "source.txt"
dst = "destination.txt"
if not os.path.exists(src):
    with open(src, "w", encoding="utf-8") as f:
        f.write("Sample content to be copied.\n")

with open(src, "r", encoding="utf-8") as f_src, open(dst, "w", encoding="utf-8") as f_dst:
    f_dst.write(f_src.read())

print(f"Contents copied from {src} to {dst}.")
