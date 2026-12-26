checkeven = lambda n:n%2==0
    

increment = lambda no:no+1
   

def main():
    data = [1,2,3,4,5,6]
    print("input data",data)

    Fdata = list(filter(checkeven,data))
    print("Data after filter : ",Fdata)
    
    Mdata = list(map(increment,Fdata))
    print("Data after Map : ",Mdata)

    


    

if __name__=="__main__":
    main()
