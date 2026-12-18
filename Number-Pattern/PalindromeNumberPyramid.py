# Day 27: Palindromic Number Pyramid

n = int(input("Enter the no. of Rows: "))

for i in range(1, n + 1):
    # Print leading spaces to center the palindrome
    for s in range(n - i):
        print("  ", end="")
    # Print ascending numbers from 1 to i
    for j in range(1, i + 1):
        print(j, end=" ")
    # Print descending numbers from i - 1 down to 1
    for j in range(i - 1, 0, -1):
        print(j, end=" ")
    print()

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
        1 
      1 2 1 
    1 2 3 2 1 
  1 2 3 4 3 2 1 
1 2 3 4 5 4 3 2 1 
'''
