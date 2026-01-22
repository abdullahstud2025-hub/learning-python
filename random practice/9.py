# def numbp(n):
#     for i in range(1,n+1):
#      print(i,end=" ")
     
# n = int(input("enter number: "))
# numbp(n)



# 0 1 1 2 3 5 8..
# fib(0) = 0
# fib(1) = 1
# fib(2) = 0+1
# fin(n) = fib(n-2) + fib(n-1)

def fibb(n):
    if n == 0 or n==1:
        return n
    else:
        return fibb(n-1)+ fibb(n-2)

n = int(input("enter number: "))
print(fibb(n))
for i in range(n):
    print(fibb(i),end=" ")




    
