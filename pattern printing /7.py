'''print the following pattern 
1
2 3
4 5 6
7 8 9 10'''
num = int(input("Enter no. of rows: "))
n =1
for i in range(1,num+1):
    for j in range(i):
        print(n,end="")
        n += 1
    print()
    
