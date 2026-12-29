def main():
    number = (input("Enter a Character: "))
    set1 = set("aeiouAEIOU")
    if number in set1:
        print(f"{number} is a vowel.")  
    else:
        print(f"{number} is a consonant.")

if __name__ == "__main__":
    main()
    