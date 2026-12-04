"""
Question 28: Find the sum of digits of a given number.
"""

n = int(input("Enter the number: "))
ans=0
while n!=0:
    r=n%10
    n=n//10
    ans=ans+r
print(f"The sum of digits of the given number is: {ans}")