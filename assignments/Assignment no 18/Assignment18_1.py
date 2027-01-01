def main():
    a = int(input("Enter Number of elements : "))
    list1 = []

    for i in range(a):
        list1.append(int(input(f"Enter element {i+1}: ")))
    sum = 0
    for i in list1:
        sum = sum + i
    print(f"The sum of elements in the list is: {sum}")
if __name__ == "__main__":
    main()