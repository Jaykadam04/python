from functools import reduce

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
product = reduce(lambda first, second: first * second, numbers, 1)
print("Product:", product)
