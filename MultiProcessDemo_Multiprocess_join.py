import multiprocessing
import time



def sumEven(no):
    print("SumEven thread started")
    res = 0
    for i in range(2,no,2):
        res = res + i

    print("Sum of even ele : ",res)
    print("SumEven thread Terminated")

def sumOdd(no):
    print("Sumodd thread started")
    sum = 0
    for i in range(1,no,2):
        sum = sum+i
    print("Sum of Odd ele : ",sum)
    print("SumOdd thread Terminated")


def main():
    print("Main Thread started ")
    start_time = time.perf_counter()

    t1 = multiprocessing.Process(target=sumEven,args=(90000000,))
    t2 = multiprocessing.Process(target=sumOdd,args=(90000000,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    end_time = time.perf_counter()
    print(f"Time required : {end_time-start_time:.4f}")
    print("Main Thread Terminated")

if __name__=="__main__":
    main()
