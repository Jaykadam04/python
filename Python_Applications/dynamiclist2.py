def summation(values):
    print("Values from summation function : ",values)
    pass


def main():
    data = []
    size = int(input("Enter Number of Elements : "))
    print("Please Enter the elements")

    for i in range(size):
        no= int(input())
        data.append(no)
    summation(data)

if __name__=="__main__":
    main()