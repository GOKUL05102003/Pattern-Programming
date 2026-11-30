n = int(input("Enter no. of Rows: "))
for i in range(n, 0, -1):
    print(" " * (n - i) + "* " * i)

'''
# Using nested loops:
n = int(input("Enter no. of Rows: "))
for i in range(n, 0, -1):
    for j in range(n - i):
        print(" ", end="")
    for k in range(i):
        print("* ", end="")
    print()
'''

'''
Output:
Enter no. of Rows: 5
* * * * * 
 * * * * 
  * * * 
   * * 
    * 
'''
