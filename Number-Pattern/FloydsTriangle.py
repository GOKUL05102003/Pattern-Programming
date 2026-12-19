# Day 28: Floyd's Triangle

n = int(input("Enter the no. of Rows: "))

num = 1
for i in range(1, n + 1):
    # Print consecutive numbers across each row
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()

'''
Visual Output (n = 5):
Enter the no. of Rows: 5
1 
2 3 
4 5 6 
7 8 9 10 
11 12 13 14 15 
'''
