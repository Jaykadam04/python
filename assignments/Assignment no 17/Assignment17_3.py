def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact
def main():
    a = int(input("Enter number: "))
    result = factorial(a)
    print(f"The factorial of {a} is: {result}")



if __name__ == "__main__":
    main()