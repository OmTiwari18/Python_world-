# WAp to check entered no. is even or odd 

num=int(input("Enter a number : ")) 
if(num%2==0):
    print("Even")
else:
    print("Odd")
print("end")


#WAP to find greatest of two number 

num1=int(input("First No. => "))
num2=int(input("Second No. => "))
num3=int(input("Third No. => "))
if(num1>num2 and num1>num3):
    print("Greatest No is : " , num1)
elif(num2>num1 and num2>num3):
    print("Greatest No is : " , num2)
else:
    print("Greatest NO is : " , num3)

print("END")


#WAP to check weather the no is muntiple of 7 or not 

num4=int(input("Enter a number : "))
if(num4%7==0):
    print("muntiple of seven")
else:
    print("Wrong input")

