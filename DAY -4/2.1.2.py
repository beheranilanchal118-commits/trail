age = int(input("Enter the age: "))

if 0 <= age < 12:
    print("child")
elif 12 <= age < 18:
    print("Teen")
elif 18 <= age   < 60:
    print("ADULT")
else:
    print("SENIOR")
