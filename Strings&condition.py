                                        # STRING OPERATIONS

# str1 ="hello "
# str2 ="guys"
# Final_str = str1+str2
# print(Final_str)
# len1=len(Final_str)
# print(len1)


                                # INDEXING 

str1="mynameiskahn"
ch=str1[7]
print(ch)


                                #SLICING

ph=str1[4:9]
print(ph)
# suppose we have to print 'nameiskhan'
gh=str1[2:len(str1)]
nh=str1[2:13]
td=gh + "\n" + nh
print(td)



                                # STRING FUNCTIONS


str="i am a coder in of my life "
print(str.endswith("er"))   #used to check last letter of the string


print(str.capitalize())       #used to make 1st letter capital
                                    # """ str1 = str.capatilize() => print(str1)  => original string me chnages laa dega """


print(str.replace("o" , "e"))   #replace kr dega sare o ko => e se 
print(str.replace("coder" , "good_boy"))     # pure word ko bhi replace kr skta h 


print(str.find("a"))
print(str.find("coder"))   #kjone ka kaam krta h 


print(str.count("i"))    #count krega "i" ya "koi word" kitne br repeat hua h 
