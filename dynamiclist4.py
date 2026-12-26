
def summation(values):
    sum = 0
    for i in values:
        sum += i

    print("Total sum is : ",sum)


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