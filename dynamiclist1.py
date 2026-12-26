
def main():
    data = []
    size = int(input("Enter Number of Elements : "))
    print("Please Enter the elements")

    for i in range(size):
        no= int(input())
        data.append(no)

    print("User entered data : ",data)


if __name__=="__main__":
    main()