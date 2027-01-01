
def main():
    a = int(input("Enter number: "))
    sumOfFactors = 0
    for i in range(1,a):
        if a % i == 0:
            sumOfFactors += i
    print(f"The sum of factors of {a} is: {sumOfFactors}") 



if __name__ == "__main__":
    main()