def main():
    num = int(input("Enter a number: "))
    bits = []

    while num > 0:
        bits.append(str(num % 2))
        num //= 2

    binary = "".join(reversed(bits))
    print(f"Binary representation of {num} is: {binary}")

if __name__ == "__main__":
    main()
    