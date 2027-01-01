def primeOrNot(n):
    if n > 1:
        for i in range(2, int(n/2) + 1):
            if (n % i) == 0:
                print(f"{n} is not a prime number.")
                break
        else:
            print(f"{n} is a prime number.")
    else:
        print(f"{n} is not a prime number.")
def main():
    a = int(input("Enter number: "))
    primeOrNot(a)



if __name__ == "__main__":
    main()