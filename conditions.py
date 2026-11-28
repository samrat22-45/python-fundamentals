# if, elif and else
marks = int(input("Enter your marks (0-100): "))

if marks < 0 or marks > 100:
    print("Please enter marks from 0 to 100.")
elif marks >= 75:
    print("Distinction")
elif marks >= 60:
    print("First class")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")
