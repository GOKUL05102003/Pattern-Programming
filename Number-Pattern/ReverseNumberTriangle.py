# Day 24: Reverse Countdown Number Triangle

n = int(input("Enter the no. of Rows: "))

for i in range(n, 0, -1):
    # Print countdown numbers from i down to 1
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
5 4 3 2 1 
4 3 2 1 
3 2 1 
2 1 
1 
'''
