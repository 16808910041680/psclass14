def recursion (n,num):
    if n > num:
        return 
    
    recursion(n+1, num)
    print (n)

print ("Print from 1 to: ")
num = int(input())
recursion(1, num)

def tail_recursion (n, num):
    if n > num:
        return
    print(n)
    tail_recursion(n + 1, num)

print ("Print from 1 to: ")
num = int(input())
tail_recursion(1, num)

