import multiprocessing

import os

def sumEven():
    print("SumEven thread started with PID : ",os.getpid())
    print("PID of parent of SumEven id : ",os.getppid())


def sumOdd():
    print("SumOdd thread started with PID : ",os.getpid())
    print("PID of parent of SumOdd id : ",os.getppid())
    


def main():
    print("Main Main process started with PID : ",os.getpid())
    print("PID of parent process of main process is : ",os.getppid())

    t1 = multiprocessing.Process(target=sumEven)
    t2 = multiprocessing.Process(target=sumOdd)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print("Main Process Terminated")

if __name__=="__main__":
    main()
