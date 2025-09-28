# this is the projext of encrying the given value"encryption machine"
import random as re 
import string 

chars = string.punctuation + string.ascii_letters + string.digits
chars=list(chars)
key=chars.copy()
re.shuffle(key)
# print(f"list=",chars)
# print(f"key=",key)

# encrytion detailes 
text=input("Enter your encrypted sentance:")
cipher= ""

for letter in text:
    index=chars.index(letter)
    cipher += key[index]

print(f"your message:{text}")
print(f"your encrypted message:{cipher}")

# decryed msg 
cipher=input("Enter your decrypted sentance:")

for letter in text:
    index=key.index(letter)
    text += chars[index]
print(f"your encrypted message:{cipher}")
print(f"your message:{text}")
