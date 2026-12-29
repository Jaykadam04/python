words = input("Enter strings separated by spaces: ").split()
long_words = list(filter(lambda word: len(word) > 5, words))
print("Strings longer than 5 characters:", long_words)
