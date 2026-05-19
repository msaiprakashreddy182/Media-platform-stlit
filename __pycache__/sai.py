grade = int(input("Enter your grade (0-100): "))

if grade >= 90 and grade <= 100:
    print("Distinction")
elif grade >= 75 and grade <= 89:
    print("Credit")
elif grade >= 50 and grade <= 74:
    print("Pass")
elif grade >= 0 and grade < 50:
    print("Fail")
