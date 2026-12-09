# Day 20: Hollow Slanted Rhombus Pattern

n = int(input("Enter the no. of Rows: "))

for i in range(1, n + 1):
    for j in range(1, n - i + 1):
        print(" ", end="")
    for k in range(1, n + 1):
        if i == 1 or i == n or k == 1 or k == n:
            print("* ", end="")
        else:
            print("  ", end="")
    print()

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
    * * * * * 
   *       * 
  *       * 
 *       * 
* * * * * 
'''
