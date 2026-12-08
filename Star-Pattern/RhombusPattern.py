# Day 19: Solid Slanted Rhombus Pattern

n = int(input("Enter the no. of Rows: "))

# Print leading spaces followed by n stars per row
for i in range(1, n + 1):
    print(" " * (n - i) + "* " * n)

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
    * * * * * 
   * * * * * 
  * * * * * 
 * * * * * 
* * * * * 
'''
