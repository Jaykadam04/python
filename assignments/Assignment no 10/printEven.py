

def main():
    num = int(input("Enter Number "))
    res = ""
    for i in range(2,num+1,2):
        res =res + str(i) + " "

    print(res)

if __name__=="__main__":
    main()
    