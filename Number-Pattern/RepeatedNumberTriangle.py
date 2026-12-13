# Day 22: Repeated Row Number Triangle

n = int(input("Enter the no. of Rows: "))

for i in range(1, n + 1):
    # Print the current row number i times
    for j in range(i):
        print(i, end=" ")
    print()

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
1 
2 2 
3 3 3 
4 4 4 4 
5 5 5 5 5 
'''
