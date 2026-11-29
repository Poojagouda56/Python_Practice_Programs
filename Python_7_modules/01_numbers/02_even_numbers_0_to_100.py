"""
Question 2: Print all even numbers from 0 to 100.
"""
'''Using step value TC=>O(n)'''
for i in range(0, 101, 2):
    print(i, end=" ")
    
'''Using conditional statement TC=> even if it runs O(n/2) it is O(n) as Big O ignores constants'''
n=100
for i in range(0,n+1):
    if i%2==0:
        print(i,end=" ")