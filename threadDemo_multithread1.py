import threading
import time



def sumEven(no):
    res = 0
    for i in range(2,no,2):
        res = res + i

    print("Sum of even ele : ",res)

def sumOdd(no):
    sum = 0
    for i in range(1,no,2):
        sum = sum+i
    print("Sum of Odd ele : ",sum)


def main():
    start_time = time.perf_counter()

    sumEven(900000000)
    sumOdd(900000000)
    end_time = time.perf_counter()
    print(f"Time required : {end_time-start_time:.4f}")

if __name__=="__main__":
    main()
