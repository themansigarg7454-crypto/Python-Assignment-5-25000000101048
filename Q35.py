# Q35. Search for a specific word in a file and display whether it exists.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
word = input("Enter word to search: ").lower()
with open("sample.txt", "r") as file:
    words = [w.strip(".,!?@#") for w in file.read().lower().split()]
if word in words:
    print("Word exists in the file")
else:
    print("Word does not exist in the file")
