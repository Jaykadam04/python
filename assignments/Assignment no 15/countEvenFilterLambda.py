# Count even numbers by filtering them and taking the resulting list length.
numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
even_count = len(list(filter(lambda number: number % 2 == 0, numbers)))
print("Count of even numbers:", even_count)
