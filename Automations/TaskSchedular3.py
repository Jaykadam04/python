import schedule
import datetime
import time

def display():
    print("Jay Ganesh...")

def main():
    print("Inside task schedular : ",datetime.datetime.now())
    schedule.every(5).seconds.do(display)
    # wait for the scheduled task to run
    
    

if(__name__=="__main__"):
    main()
