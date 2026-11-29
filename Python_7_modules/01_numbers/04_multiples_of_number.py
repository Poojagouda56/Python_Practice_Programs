"""
Question 4: Print all multiples of a given number.
"""
'''TC=> O(N)'''
n=int(input("Enter a number:"))
stop_no=int(input("Enter stop number:"))
for i in range(n,stop_no+1,n):
    print(i, end=" ")
    
'''TC=>	O(N/n) iterations'''
n = int(input("Enter a number: "))
stop_no = int(input("Enter stop number: "))
for i in range(1, stop_no + 1):
    if i % n == 0:
        print(i, end=" ")