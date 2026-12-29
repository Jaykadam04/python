def main():
    number = int(input("Enter a number: "))
    if(number>=75):
        print("Distinction")
    elif(number>=60):
        print("First Class")
    elif(number>=50):
        print("Second Class")
    else:
        print("Fail")

if __name__ == "__main__":
    main()
    