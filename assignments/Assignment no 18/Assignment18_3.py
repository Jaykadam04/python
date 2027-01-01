def main():
    a = int(input("Enter Number of elements : "))
    list1 = []

    for i in range(a):
        list1.append(int(input(f"Enter element {i+1}: ")))
    min1 = 1000000000
    for i in list1:
        min1 = min(min1, i)
    print(f"The minimum number in the list is: {min1}")
if __name__ == "__main__":
    main()