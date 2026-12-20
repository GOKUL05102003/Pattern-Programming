# Day 29: Pascal's Triangle

n = int(input("Enter the no. of Rows: "))

for i in range(n):
    # Print leading spaces to center the triangle
    for s in range(n - i - 1):
        print(" ", end="")
    # Compute binomial values for each row
    num = 1
    for j in range(i + 1):
        print(num, end=" ")
        num = num * (i - j) // (j + 1)
    print()

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
    1 
   1 1 
  1 2 1 
 1 3 3 1 
1 4 6 4 1 
'''
