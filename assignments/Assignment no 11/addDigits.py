def main():
    number = int(input("Enter a number: "))
    res = 0
    for digit in str(number):
        res = res + int(digit)
    print(res)


if __name__ == "__main__":
    main()
    