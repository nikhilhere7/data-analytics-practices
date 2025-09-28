import random
import string

print(help(random))

alpha=random.choice(string.ascii_letters)
print(alpha) # this is for alphabet

alpha=random.randint(2,100)
print(alpha) # this is for range

print(random.random()) # this is for random sequence of number

main=["nikhil","mahale","vanita","krishna","prakash"]
mains=random.choice(main)
print(mains) #use of data structure we can perfrom this random variable
random.shuffle(main)
print(main)  # thisis use to shuffle the DS

# lets try to make random guess number 
