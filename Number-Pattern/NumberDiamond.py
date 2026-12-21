# Day 30: Symmetric Number Diamond

n = int(input("Enter the no. of Rows: "))

# Upper half of the number diamond
for i in range(1, n + 1):
    for s in range(n - i):
        print(" ", end="")
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

# Lower half of the number diamond
for i in range(n - 1, 0, -1):
    for s in range(n - i):
        print(" ", end="")
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
    1 
   1 2 
  1 2 3 
 1 2 3 4 
1 2 3 4 5 
 1 2 3 4 
  1 2 3 
   1 2 
    1 
'''
