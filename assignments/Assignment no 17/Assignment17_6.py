
def main():
    a = int(input("Enter number: "))
    for i in range(a):
        for j in range(a-i):
            print("*", end=" ")
        print()


if __name__ == "__main__":
    main()