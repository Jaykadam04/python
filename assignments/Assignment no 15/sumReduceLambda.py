from functools import reduce

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
total = reduce(lambda first, second: first + second, numbers, 0)
print("Sum:", total)
