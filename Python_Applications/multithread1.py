# single thread serial processing

def add(a,b):
    ans = a+b
    print("Addition is : ",ans)

def sub(a,b):
    ans = a-b
    print("Substarction is : ",ans)

def main():
    print("main Thread started ")
    add(11,10)
    sub(11,10)

    print("Main thread Terminated")


if __name__=="__main__":
    main()