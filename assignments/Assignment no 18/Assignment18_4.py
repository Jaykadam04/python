def main():
    a = int(input("Enter Number of elements : "))
    list1 = []
    
    for i in range(a):
        list1.append(int(input(f"Enter element {i+1}: ")))
        
    b = int(input("Enter the number to find frequency: "))
    freq = 0
    
    for i in list1:
        if i == b:
            freq += 1
            
    print(f"The frequency of {b} in the list is: {freq}")

if __name__ == "__main__":
    main()
