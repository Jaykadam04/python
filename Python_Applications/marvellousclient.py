
from marvelloustools import *
checkeven = lambda no:no%2==0

increment = lambda no:no+1

addition = lambda a,b:a+b


def main():
    data = [1,2,3,4,5,6,7,8,9]
    print("Input data : ",data)

    fdata = list(filterX(checkeven,data))
    print("Data after filter : ",fdata)

    mdata = list(mapX(increment,fdata))
    print("data after map : ",mdata)

    rdata = reduceX(addition,mdata)
    print("data after reduce : ",rdata)

if __name__=="__main__":
    main()