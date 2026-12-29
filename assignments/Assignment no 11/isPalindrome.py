def isPalindrome(number):
    reversed_number = number[::-1]
    return number == reversed_number

def main():
    number = int(input("Enter a number: "))
    if isPalindrome(str(number)):
        print(f"{number} is a palindrome.")
    else:
        print(f"{number} is not a palindrome.")


if __name__ == "__main__":
    main()
    