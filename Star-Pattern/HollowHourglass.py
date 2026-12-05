# Day 16: Hollow Hourglass Outline

n = int(input("Enter the no. of Rows: "))

# Upper inverted hollow half
for i in range(n, 0, -1):
    for j in range(1, n - i + 1):
        print(" ", end="")
    for k in range(1, 2 * i):
        if k == 1 or k == 2 * i - 1 or i == n:
            print("*", end="")
        else:
            print(" ", end="")
    print()

# Lower upright hollow half
for i in range(2, n + 1):
    for j in range(1, n - i + 1):
        print(" ", end="")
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
   * *
  *   *
 *     *
*********
'''
