# print the following pattern
#     *
#    ***
#   *****
#  *******
# *********

n = int(input("Enter the no. of rows: "))

# for i in range(1,n+1):
    
#      print(" " * (n-i)+("*"*i))

# for i in range(1,n+1):
#     if i%2 != 0:
#       print(" "*i)
#     if i%2 == 0:
#      print("*"*i)
    
        







for i in range(1,n+1):
        print(" "*(n-i),end="")
        print("*"*(2*i-1)) #print odd no.