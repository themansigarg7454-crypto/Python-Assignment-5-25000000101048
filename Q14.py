# Q14. Accept text from the user and store it in a file.

text = input("Enter some text: ")
with open("user_text.txt", "w") as file:
    file.write(text + "\n")
print("Text saved in user_text.txt")
