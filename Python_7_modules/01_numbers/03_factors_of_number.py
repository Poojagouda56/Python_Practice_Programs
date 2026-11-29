"""
Question 3: Print all the factors of a given number.
"""

'''TC=>O(n)'''
n=int(input("Enter a number: "))
for i in range(1,n+1):
    if n%i==0:
        print(i, end=" ")
        
        
'''TC=>O(sqrt(n))'''
n = int(input("Enter a number: "))
for i in range(1, int(n**0.5) + 1):
    if n % i == 0:
        print(i, end=" ")
        if i != n // i:
            print(n // i, end=" ")