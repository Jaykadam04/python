def main():
    num1 = int(input("Enter a first number: "))
    num2 = int(input("Enter a second number: "))
    print(f"Addition of {num1} and {num2} is ",num1+num2)
    print(f"Subtraction of {num1} and {num2} is ",num1-num2)
    print(f"Multiplication of {num1} and {num2} is ",num1*num2)
    if num2 != 0:
        print(f"Division of {num1} and {num2} is ",num1/num2)


if __name__ == "__main__":
    main()
    