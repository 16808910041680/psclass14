def inc_and_dec(n, num):
    if n > num: 
        return 
    
    print(n)
    inc_and_dec(n + 1, num)
    print(n)

print ("Print from 1 to: ")
num = int(input())
inc_and_dec(1, num)
