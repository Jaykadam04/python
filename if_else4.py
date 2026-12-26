age = int(input("Enter your age : "))

if(age>=0 and age<=10):
    print("You have free entry ")
elif(age >=11 and age<=40):
    print(1000)
elif(age>=41 and age<=65):
    print(700)
else:
    print(500)