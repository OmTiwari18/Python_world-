# WAP to input user name and find its length

Name=str(input("Enter your name : "))
length=len(Name)
print("The inputed name is : " , Name)
print("The length of name is : " , length)


# WAP to input signal light colour from user and print instruction acc. to them

colour=str(input("Enter the colour of the light : "))
print("The colour of light is : " , colour)
if(colour=="red"):
    print("stop")
elif(colour=="yellow"):
    print("wait")
elif(colour=="green"):
    print("you are good to go")
elif(colour=="orange"):
    print("IDHAR BHI BJP SUPPORT KRNE AA GYA ...<3")
else:
    print("light id broken in your area")
print("END")


# WAP to write a program to take age in put from user and say weather it is ready to vote or not 

age=int(input("Enter your age : "))
print("Please check your inputed age once more",age)
if(age>=18):
    print(" You are ready to vote for BJP ")
elif(True):
    print(" You are not ready to vote , But still have hope BJP can do anything ")
else:
    print("Worng input age , but still YOU ARE READY TO VOTE BJP ")
print("BJP...!! BJP...!!")