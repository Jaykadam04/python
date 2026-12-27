import time
import multiprocessing
import os 
def sumCube(no):
    print("PID IS :",os.getppid())
    sum = 0
    for i in range(1,no+1):
        sum = sum + (i**3)
    return sum

def main():
    print("Pid Of main process : ",os.getppid())6
    start_time = time.perf_counter()
    data = [10000000,20000000,30000000,40000000,50000000]
    result = []

    pobj = multiprocessing.Pool()
    result = pobj.map(sumCube,data)
    pobj.close()

    pobj.join()
    print(result)
    end_time = time.perf_counter()

    print(f"time required : {end_time-start_time:.4f}")


if __name__=="__main__":
    main()


