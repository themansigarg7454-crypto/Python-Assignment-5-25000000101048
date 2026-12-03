# Q20. Store the first 100 natural numbers in a text file.

with open("numbers.txt", "w") as file:
    for i in range(1, 101):
        file.write(str(i) + "\n")
print("Numbers saved in numbers.txt")
