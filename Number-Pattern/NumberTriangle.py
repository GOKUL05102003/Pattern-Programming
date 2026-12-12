# Day 21: Increasing Number Left Triangle

n = int(input("Enter the no. of Rows: "))

for i in range(1, n + 1):
    # Print numbers from 1 up to the current row number
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
1 
1 2 
1 2 3 
1 2 3 4 
1 2 3 4 5 
'''
