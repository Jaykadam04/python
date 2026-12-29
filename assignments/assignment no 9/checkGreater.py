
def ChkGreater(num1,num2):
    if num1>num2:
        return num1
    else:
        return num2

def main():
    num1 = int(input("Enter first Number "))
    num2 = int(input("Enter second Number "))

    res = ChkGreater(num1,num2)
    print(res ," is greater")

if __name__=="__main__":
    main()
    10