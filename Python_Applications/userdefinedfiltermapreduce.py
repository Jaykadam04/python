
def checkeven(no):
    return no%2==0

def increment(no):
    return no+1

def addition(a,b):
    return a+b

def filterX(task,elements):
    result = []
    for no in elements:
        ret = task(no)
        if(ret==True):
            result.append(no)

    return result

def mapX(task, elements):
    result = []
    for no in elements:
        res = task(no)
        result.append(res)

    return result

def reduceX(task,elements):
    result = 0
    for no in elements:
        result = task(result,no)

    return result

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