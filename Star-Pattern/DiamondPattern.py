# Day 13: Solid Diamond Star Pattern

n = int(input("Enter the no. of Rows: "))

# Upper half of diamond
for i in range(1, n + 1):
    print(" " * (n - i) + "* " * i)

# Lower half of diamond
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "* " * i)

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
    * 
   * * 
  * * * 
 * * * * 
* * * * * 
 * * * * 
  * * * 
   * * 
    * 
'''
