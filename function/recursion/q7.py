# Write a recursive function fibonacci(n) that prints the first n Fibonacci
# numbers.

def fibonacci(n):
    '''
    print the first n fibbonacci numbers sing recursion.
    '''
    def fib(k):
        if k<= 1:
            return k
        else:
            return fib(k-1) + fib(k-2)
        
    for i in range(n):
        print(fib(i),end=" ")
        
fibonacci(10)
        