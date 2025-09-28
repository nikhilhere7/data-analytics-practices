# we will learn abt various strings methods
name=input("enter your name:")
result=len(name) #so the len is for length of the string includes space between words 
result1=name.find("m") # this is use to find the specified string start with index 0 
result2=name.rfind("m") # this will search from behind also remember if the chracter is not in string then -1 will apear'
result3=name.upper() # this is use to upeercase the alphabets 
result4=name.isalnum()
result5=name.replace("nikhil","vanita")
print(result)
print(result1)
print(result2)
print(result3)
print(result4)
print(result5)

    # \n: new line
    # \t: Tab means(8 spaces)
    # \\: Back slash
    # \': Single quote (')
    # \": Double quote (")


# question 1 : password validator 
# password must be atleast 8 char 
# must contain atleast one uppercase letter 
# must contain at least one number 
# must not contain space 

password=input("Enter your password:")

if len(password) < 8:
    print("please let the character be atleast 8")
elif not any(ch.isupper() for ch in password):
    print("atleast one upper case")
elif not any(ch.isdigit() for ch in password):
    print("atleast one number")
elif not password.find(" ")== -1:
    print("no space in password")
else:
    print(f"this is your: \n{password}")

#question 2: number validator 
# must be exactly 10 digit 
# must not contain letter 
# must not start with 0 

number=input("enter your number pls:")
if  len(number)!=10:
    print("invalid,phone number are of 10 digit")
elif not number.isdigit():
    print("invalid phone number does not contain alphabet")
elif number.startswith("0"):
    print("number cant start with 0")
else:
    print(f"your number is:{number}")

# indexing: index is use in string to get the specific character
# {start:end:step}
# start
credit_number="1234-5678-9098"

print(credit_number[0])
print(credit_number[4])
print(credit_number[:8])
print(credit_number[1:6])
# end
print(credit_number[-1])
print(credit_number[-7])
# step
print(credit_number[::2])
print(credit_number[::4])
# to reverse the string 
print(credit_number[::-1])


