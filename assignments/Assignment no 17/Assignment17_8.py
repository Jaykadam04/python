def main():
    a = int(input("Enter number: "))
    for i in range(a):
        for j in range(i+1):
            print(j+1, end=" ")
        print()



if __name__ == "__main__":
    main()