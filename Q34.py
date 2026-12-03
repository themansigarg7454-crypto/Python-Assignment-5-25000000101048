# Q34. Count the occurrences of a particular word in a text file.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
word = "python"
count = 0
with open("sample.txt", "r") as file:
    for w in file.read().lower().split():
        if w.strip(".,!?@#") == word:
            count += 1
print("Occurrences of", word, ":", count)
