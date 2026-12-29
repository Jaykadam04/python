def main():
    number = int(input("Enter a number: "))
    if number < 0:
        print("Negative numbers do not have digits.")
        return
    res = []
    for i in range(1, number + 1):
        if number % i == 0:
            res.append(i)
    print("Factors of", number, "are:", res)

if __name__ == "__main__":
    main()
    