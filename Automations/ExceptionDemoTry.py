def main():
    ans = 0
    try:
        print("Enter first Number : ")
        no1 = int(input())

        print("Enter Second Number : ")
        no2 = int(input())

        ans = no1/no2

    except ZeroDivisionError:
        print("Unable to divide by zero")
    print("Division is : ",ans)
    
if __name__=="__main__":
    main()