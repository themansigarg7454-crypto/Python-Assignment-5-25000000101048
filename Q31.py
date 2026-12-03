# Q31. Count the number of vowels in a text file.

# Create a sample file so that this program can run on its own
with open("sample.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("File handling is useful.\n")
    file.write("Python was released in 1991!\n")
with open("sample.txt", "r") as file:
    content = file.read()
count = 0
for ch in content.lower():
    if ch in "aeiou":
        count += 1
print("Vowels:", count)
