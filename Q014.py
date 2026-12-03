# Q014: Write a program to accept text from the user and store it in a file.
text = input("Enter text to save in file: ")
with open("user_input.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print("Text saved to user_input.txt.")
