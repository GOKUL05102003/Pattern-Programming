# Day 15: Solid Hourglass Star Pattern

n = int(input("Enter the no. of Rows: "))

# Upper inverted half
for i in range(n, 0, -1):
    print(" " * (n - i) + "* " * i)

# Lower upright half
for i in range(2, n + 1):
    print(" " * (n - i) + "* " * i)

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
* * * * * 
 * * * * 
  * * * 
   * * 
    * 
   * * 
  * * * 
 * * * * 
* * * * * 
'''
