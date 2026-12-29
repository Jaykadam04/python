

def main():
    num = int(input("Enter Number "))
    res = ""
    for i in range(1,11):
        res = res + str(i*num) + " "
    print(res)

if __name__=="__main__":
    main()
    