import Arithematic as ar
def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: ")) 
    print(f"Addition of {a} and {b} is: {ar.add(a,b)}")
    print(f"Subtraction of {a} and {b} is: {ar.sub(a,b)}")
    print(f"Multiplication of {a} and {b} is: {ar.mul(a,b)}")
    print(f"Division of {a} and {b} is: {ar.div(a,b)}")



if __name__ == "__main__":
    main()