def recursion (n, num):
    n = 0
    print ("Enter a number.")
    num = int(input())
    
    if n < num:
        print (n)
        print ("Sorry, doesn't apply.")
        recursion (n, num)
    else:
        print ("You got it! It was negative numbers only.")


recursion (0, 0)