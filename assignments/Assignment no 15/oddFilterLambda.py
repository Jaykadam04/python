numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
odd_numbers = list(filter(lambda number: number % 2 != 0, numbers))
print("Odd numbers:", odd_numbers)
