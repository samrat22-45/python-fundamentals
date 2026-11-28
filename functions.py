# Defining and calling functions
def calculate_sum(first, second):
    return first + second

def greet(name="Student"):
    print("Welcome,", name)

result = calculate_sum(10, 20)
print("Sum:", result)
greet()
greet("Aarav")
