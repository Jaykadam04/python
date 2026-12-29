from functools import reduce

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
if not numbers:
    raise ValueError("Enter at least one number.")
minimum = reduce(lambda first, second: first if first < second else second, numbers)
print("Minimum:", minimum)
