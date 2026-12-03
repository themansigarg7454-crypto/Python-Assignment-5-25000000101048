# Q19. Store the multiplication table of a given number in a text file.

number = int(input("Enter a number: "))
with open("table.txt", "w") as file:
    for i in range(1, 11):
        file.write(f"{number} x {i} = {number * i}\n")
print("Table saved in table.txt")
