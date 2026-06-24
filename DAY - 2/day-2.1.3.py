name = input("Enter Your Name : ")
age = input("Enter Your Age : ")
height = input("Enter Your Height : ")
weight = input("Enter Your Weight")
vote = input("are you eligble to vote? (true/flase) ")

print(type(name))
print(type(age))
print(type(height))
print(type(weight))
print(type(vote))


print("print after type casting")

age = int(age)
print(type(age))

height = float(height)
print(type(height))

vote = bool(vote)
print(type(vote))



