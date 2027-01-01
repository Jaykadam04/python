def main():
    a = int(input("Enter number: "))
    sum = 0

    while a>0:
        sum = sum + a%10
        a = a//10

    print(f"The count of digits is: {sum}")



if __name__ == "__main__":
    main()