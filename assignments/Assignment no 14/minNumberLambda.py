min = lambda x,y: y if x > y else x

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print("minimum number is :", min(x,y))
