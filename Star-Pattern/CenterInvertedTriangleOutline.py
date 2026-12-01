# Day 12: Hollow Inverted Centered Triangle Outline

n = int(input("Enter the no. of Rows: "))

for i in range(n, 0, -1):
    # Print leading spaces
    for j in range(1, n - i + 1):
        print(" ", end="")
    # Print stars on top row and edges, spaces inside
    for k in range(1, 2 * i):
        if k == 1 or k == 2 * i - 1 or i == n:
            print("*", end="")
        else:
            print(" ", end="")
    print()

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
*********
 *     *
  *   *
   * *
    *
'''
