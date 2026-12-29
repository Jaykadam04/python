largest = lambda x,y: x if x>y and x>z else y if y>z else z

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
z = int(input("Enter third number: "))
print("Output:", largest(x,y,z))
