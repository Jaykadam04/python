def addition(no1,no2):
    result= no1+no2
    return result

def substraction(no1,no2):
    result= no1-no2
    return result

def main():
    value1 = int(input("Enter first value "))
    value2 =int(input("Enter second value "))
    res = addition(value1,value2)
    print("Addition is : ",res )
    res = substraction(value1,value2)
    print("Substraction is : ",res )



if __name__ == "__main__":
    main()