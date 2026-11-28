# for loop and while loop
print("Multiplication table")
number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)

print("While loop: counting from 1 to 5")
count = 1
while count <= 5:
    print(count)
    count += 1
