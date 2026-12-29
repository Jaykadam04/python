numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
squares = list(map(lambda number: number ** 2, numbers))
print("Squares:", squares)
