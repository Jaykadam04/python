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

    except ValueError:
        print("print Unable to divide with non integer ")
    else:
        print("Division is : ",ans)
    finally:
        print("Inside Filanny block")
if __name__=="__main__":
    main()