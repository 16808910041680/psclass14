import random

def recursion_random (num, rand, rand1, rand2):
    rand = random.randint(rand1, rand2)

    if num == 0:        
        return
    recursion_random(num-1, rand, rand1, rand2)
    print (rand)

print ("Print how many strings: ")

num = int(input())

print ("Print from _ to _:")
rand1 = int(input())
rand2 = int(input())

print ("Your number(s) is/are:")
recursion_random(num, 0, rand1, rand2)

