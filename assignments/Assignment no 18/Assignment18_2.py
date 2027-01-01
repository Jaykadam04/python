def main():
    a = int(input("Enter Number of elements : "))
    list1 = []

    for i in range(a):
        list1.append(int(input(f"Enter element {i+1}: ")))
    max1 = 0
    for i in list1:
        max1 = max(max1, i)
    print(f"The maximum number in the list is: {max1}")
if __name__ == "__main__":
    main()