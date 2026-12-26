
def addition(no1,no2):
    result = None
    result = no1+no2
    return result

def main():
    ans = addition(no1 = 10,no2 = 11)
    print(ans)
    
    ans = addition(10.2,11.5)
    print(ans)

    ans = addition("Jay ","Ganesh")
    print(ans)


    pass
if (__name__ == "__main__"):
    main()