# parallel processing
import threading
def add(a,b):
    ans = a+b
    print("Addition is : ",ans)

def sub(a,b):
    ans = a-b
    print("Substarction is : ",ans)

def main():
    print("main Thread started ")
    t1 = threading.Thread(target=add,args=(10,11,))
    t2 = threading.Thread(target=sub,args= (11,10,))

    t1.start()
    t2.start()
    print("Main thread Terminated")


if __name__=="__main__":
    main()