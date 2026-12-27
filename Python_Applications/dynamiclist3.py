
def main():
    data = []
    size = int(input("Enter Number of Elements : "))
    print("Please Enter the elements")

    for i in range(size):
        no= int(input())
        data.append(no)
    sum = 0
    for i in data:
        sum += i

    print("Total sum is : ",sum)
    

if __name__=="__main__":
    main()