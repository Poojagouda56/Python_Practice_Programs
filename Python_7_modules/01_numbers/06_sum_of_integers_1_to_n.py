"""
Question 6: Calculate the sum of integers from 1 to N.
"""
n = int(input("Enter the value of n: "))
total = 0
for i in range(1, n + 1):
    total += i
print(total)
 
'''or'''
n = int(input("Enter the value of n: "))
total = n * (n+1)/2
print(total)

 # type: ignore