

import sys
def main():
    if(len(sys.argv)==1):
        print("Unable to proceed ")
        print("Use --h for getting help")
        print("Use --u for getting the usage of automation script ")
        return
    
    if(len(sys.argv)==2):
        if(sys.argv[1]=="--h" or sys.argv[1]=="--H"):
            print("For Division enter Two numbers separated by space ")
            print(f"Example : python {sys.argv[0]} 21 7")
        elif(sys.argv[1]=="--u"or sys.argv[1]=="--U"):

            print(f"Usage : python {sys.argv[0]} 21 7")
            print("First argument : any Integer")
            print("Second  argument : any Integer")


        else:
            print("Invalid Flag Use Either --u or --h")
        return

    
    if(len(sys.argv)!=3):
        print("Invalid no of Arguments")
        return 
    print("-"*44)
    print("------ Marvellous Automations System -------")
    print("-"*44)

    no1 = int(sys.argv[1])

    no2 = int(sys.argv[2])

    ans = no1/no2

    print("Division is : ",ans)
    print("-"*44)
    print("---------------- Thank You -----------------")
    print("-"*44)
    
if __name__=="__main__":
    main()