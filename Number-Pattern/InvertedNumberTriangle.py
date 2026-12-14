# Day 23: Inverted Number Triangle

n = int(input("Enter the no. of Rows: "))

for i in range(n, 0, -1):
    # Print numbers from 1 up to i in decreasing row lengths
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
1 2 3 4 5 
1 2 3 4 
1 2 3 
1 2 
1 
'''
