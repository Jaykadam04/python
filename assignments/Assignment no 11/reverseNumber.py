def main():
    number = (input("Enter a number: "))
    res = ""
    for i in str(number):
        res =  str(i) + res
    print(res)


if __name__ == "__main__":
    main()
    