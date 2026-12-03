# Q045: Write a program to create a new directory using the os module.
import os

dir_name = "new_directory"
os.makedirs(dir_name, exist_ok=True)
print(f"Directory '{dir_name}' created successfully.")
