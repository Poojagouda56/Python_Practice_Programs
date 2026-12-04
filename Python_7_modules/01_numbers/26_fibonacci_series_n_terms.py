"""
Question 26: Print the Fibonacci series up to N terms.
"""
n = int(input("Enter the number of terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
    
    
