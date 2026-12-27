from functools import reduce
checkeven = lambda n:n%2==0

increment = lambda no:no+1

addition = lambda a,b:a+b
   

def main():
    data = [1,2,3,4,5,6]
    print("input data",data)

    Fdata = list(filter(checkeven,data))
    print("Data after filter : ",Fdata)
    
    Mdata = list(map(increment,Fdata))
    print("Data after Map : ",Mdata)

    Rdata = reduce(addition,Mdata)
    print("Reduced data : ",Rdata)



    

if __name__=="__main__":
    main()
